# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

Consider a primitive equality $a^r+c^s=B^p$ with $B=2^k\ell$, where $k\ge1$ and $\ell$ is an odd prime. The outside bases may be signed. Assume $r,s,p>3$ are distinct primes, $r<s$, and $\gcd(rs,acB)=1$. For $p$ above a computable cutoff $P(r,s)$, the equality would give an unramified extension of a number field determined by $r,s,\ell$. **All primes of that field above the prime divisors of $ac$ must split completely in the same extension.** [Class-group quotient and splitting condition](JointFactorSelmer.md#an-exclusion-using-the-primes-of-either-outside-base)

This gives a computable squarefree integer $M$ depending on $r,s,\ell$. If $M\mid ac$, there is no such equality for $p>P(r,s)$, for any $k\ge1$. On an infinite progression of $\ell$ with $k=1$, even the stronger condition $M\mid a$ permits a primitive solution at every prime separately and over the reals. The note gives an algorithm for $M$. A numerical value has yet to be computed. [Exclusion and local solutions](JointFactorSelmer.md#local-solutions-at-every-place)

**Next checkpoint.** An arbitrary pair $a,c$ can omit a prime of $M$. Can the required class-group quotient be ruled out for an infinite family of moving primes without prescribing divisors of $ac$? Can the equality force one of its own outside prime divisors to obstruct splitting? The smaller $p$, the infinitely many outside exponent pairs and general middle bases remain open. [Test over a smaller field](JointFactorSelmer.md#testing-a-single-character-over-a-smaller-field)

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: When the even base has one odd prime factor occurring once, a large middle exponent forces every prime over the outside base divisors to split in a common unramified extension. This excludes prescribed divisibilities. For arbitrary outside bases the required class-group quotient remains open. The fallback needs an upper height bound. Two earlier transfers are retired. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Odd prime occurs once in the even base<br/>Outside prime divisors must split<br/>in one unramified extension"]
    F -.-> O["Open for arbitrary outside bases<br/>Rule out the required quotient<br/>using primes the equality supplies"]
    B -->|Fallback| H["Height and radical bounds"]
    H -.-> U["Open<br/>Prove a sufficient upper bound for height"]
    B -->|Retired transfer| J["Rational twists at the calibrated j<br/>Base primes persist in the conductor"]
    B -->|Retired transfer| S["Fixed (3,5,p) covers<br/>Automatic transfer preserves the signature"]
```

<a name="results"></a>

## Route status

| Route | Status and evidence |
| --- | --- |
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

Lean checks the algebra used for factor ratios, the parameter at infinity and local division. The geometric and class-group arguments are written proofs. PARI checks the earlier conductor and finite-field calculations. [Verification details and commands](Results.md#reproduce) · [Results catalogue](Results.md)
