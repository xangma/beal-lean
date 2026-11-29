# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current Frey argument](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

The active route asks which modular forms could arise from a primitive equality as all three exponents vary. For one infinite family of triples of distinct primes greater than three, under two coprimality conditions on the bases, an equality would give an absolutely irreducible Frey representation over a totally real cyclotomic field $K$. No classical modular form over $\mathbb Q$ can supply that representation by base change, even after a character twist. [Theorem and exact hypotheses](FreyConductorCoverage.md#a-global-exclusion-of-forms-coming-from-the-rationals)

Reordering the three powers gives three local conductor tests. All three can give exponent two on simultaneous local solutions, even when every base is a unit at every exponent prime. Reordering alone therefore cannot force conductor exponent three. Two earlier sufficient tests each exclude one boundary specialization with complex multiplication (CM). [Simultaneous local solutions](FreyConductorCoverage.md#exactly-three-tests-across-the-signed-permutations) · [Boundary tests](Results.md#conductor-tests-for-varying-exponents)

**Next checkpoint.** Can the exact equality rule out CM forms over $K$ beyond the two boundary cases? What further condition does it impose on the remaining Hilbert modular forms over $K$? A full proof must also cover other exponent progressions, repeated exponents and triples containing 3 or 4.

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: The active Frey approach excludes modular forms coming from the rationals for one infinite family of exponent triples under two conditions on the bases. Forms over the cyclotomic field and other inputs remain open. The fallback needs an upper height bound. Two earlier transfers are retired. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Hypergeometric Frey representation<br/>Rational base change excluded<br/>for one family"]
    F -.-> O["Open<br/>Eliminate forms over K<br/>Cover other inputs"]
    B -->|Fallback| H["Height and radical bounds"]
    H -.-> U["Open<br/>Prove a sufficient upper bound for height"]
    B -->|Retired transfer| J["Rational twists at the calibrated j<br/>Base primes persist in the conductor"]
    B -->|Retired transfer| S["Fixed (3,5,p) covers<br/>Automatic transfer preserves the signature"]
```

<a name="results"></a>

## Route status

| Route | Status and evidence |
| --- | --- |
| Height and radical | **Fallback.** Every counterexample has $H=C^u\ge2^{80}$ and $R^{105}<H^{71}$ for $R=\operatorname{rad}(ABC)$. An upper bound $H\le2^{16}R^{7/6}$ on the remaining candidates would put them inside the verified search range. This bound is unproved. [Height argument](FullConjecture.md#a-height-estimate-that-would-suffice) · [Limit of the derivative estimate](PowerWronskian.md) |
| Cubic descent, balanced powers and prime factors | **Reusable results.** These exclude specified candidates or families. The cubic splitting test, for example, is automatic for rational nontorsion points at every odd base prime when all three bases are squarefree and all exponents are prime to three. [Size and congruence tests](Results.md#base-sizes-and-balanced-powers) · [Cubic descent](Results.md#cubic-descent) · [Prime factors and ideal classes](Results.md#prime-factors-and-ideal-classes) |
| Direct elliptic transfer | **Retired construction.** For the calibrated $j=1728a^q/C^p$ and squarefree left bases, every prime of $ac$ outside $6p$ persists in the conductor under every rational twist. Removing these primes by extension forces them into the field discriminant. [Twist and field calculations](AdaptedFrey.md#all-rational-twists-of-the-adapted-elliptic-curve) |
| The $(3,5,p)$ programme | **Archived special cases.** The restricted $p=11,19$ branches have exclusions. The $p=31$ work gives necessary conditions. Automatic transfer of the covers preserves the signature up to permutation for $p\ge11$. [Results and proof chains](Results.md#fixed-exponent-families) · [Transfer obstruction](FullConjecture.md#how-far-the-existing-covers-reach) |
| Bounded searches | **Finite evidence.** Lean proves the conjecture for bases at most six with unbounded exponents. A separate search covered bases through 256 and exponents through 1024. [Bounds and search record](Results.md#bounded-verification) |

## Reproduce

From the repository root, use Elan for the pinned Lean toolchain and PARI/GP for the current conductor certificate.

```sh
lake exe cache get
lake build
gp -fq verify_adapted_frey.gp
```

Lean checks the supporting algebraic identities. PARI checks local conductors, polynomial constants, unit lifts, twists at 2 and Frobenius eigenvalues. The global argument excluding forms from $\mathbb Q$ and the height argument are written proofs. [Verification details and commands](Results.md#reproduce) · [Results catalogue](Results.md)
