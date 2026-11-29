# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

Write a primitive equality as $a^r+b^p+c^s=0$, where $r,s,p>3$ are distinct primes, $r<s$, and $rs$ is coprime to the three nonzero bases. The current question allows the even base to have an arbitrarily large odd prime factor. Suppose $|b|=2^k\ell^m$ for an odd prime $\ell$ and positive $k,m$. If $r$ divides both $k$ and $m$, then **$p$ and all three bases have computable bounds depending only on $r,s$**. [Runge height bound](MovingPrimeRunge.md#a-height-bound-independent-of-the-moving-prime)

The divisibility condition makes $b^p$ an $r$-th power, so it can be factored together with $a^r$ over a cyclotomic field. This leaves a finite search for each fixed pair $r,s$. Those searches have not been carried out, and there are infinitely many pairs.

**Next checkpoint.** Take $|b|=2^k\ell$ with $\ell$ varying and arbitrary outside bases $a,c$ under the hypotheses above. For large $p$, factoring the equation in both orders forces two field extensions. Both extensions, even with the required coprime products, can already occur for data that fail the equation. Can one use the individual factors that must come from the same $a,c$ to bound $p$ independently of $\ell$? [Construction and remaining condition](MovingPrimeRunge.md#the-obstruction-when-the-radical-field-varies)

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: A Runge height bound covers an even base supported at 2 and one varying odd prime when the base is an r-th power, with r the smaller outside exponent. When the odd prime occurs once, large middle exponents force two field extensions that can also occur without an equality. The open step concerns the individual factors from the same outside bases. The fallback needs an upper height bound. Two earlier transfers are retired. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Even base with one varying odd prime<br/>Finite search per exponent pair<br/>when the base is an r-th power"]
    F -.-> O["Open when the odd prime occurs once<br/>Both factorizations must come<br/>from the same outside bases"]
    B -->|Fallback| H["Height and radical bounds"]
    H -.-> U["Open<br/>Prove a sufficient upper bound for height"]
    B -->|Retired transfer| J["Rational twists at the calibrated j<br/>Base primes persist in the conductor"]
    B -->|Retired transfer| S["Fixed (3,5,p) covers<br/>Automatic transfer preserves the signature"]
```

<a name="results"></a>

## Route status

| Route | Status and evidence |
| --- | --- |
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

Lean checks the inequality used to count places in the Runge argument and the identities for the balanced family of outside bases. The number-field and height arguments are written proofs. PARI checks the earlier local conductor and finite-field calculations. [Verification details and commands](Results.md#reproduce) · [Results catalogue](Results.md)
