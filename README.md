# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current Frey argument](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

For any two distinct primes $d,e>3$, the exponent on an even base has a computable upper bound in the following family. Write a primitive equality as $a^d+b^p+c^e=0$ with nonzero signed bases and $p$ a third prime. If $b$ is even, $d\mid a$ and $e\mid c$, there are **no solutions for $p>P(d,e)$**. There is no size restriction on the bases. [Theorem and bound](HilbertSources.md)

The even power forces a congruence at 2 for every candidate Hilbert modular form. The trace bound for these forms makes the two sides unequal in characteristic zero, leaving only finitely many possible primes $p$ for each pair $d,e$. The proof also handles reducible representations. [Trace argument](HilbertSources.md#a-trace-forced-by-a-divisor-of-the-middle-base) · [Reducible case](HilbertSources.md#a-computable-bound-for-the-reducible-case)

**Next checkpoint.** A primitive equality with three odd exponents has exactly one even base, which can be labelled $b$. Can the argument still bound $p$ when neither $d\mid a$ nor $e\mid c$ holds? Even within the proved family, $p\le P(d,e)$ remains open and the bound depends on the pair. A full proof must also cover repeated exponents and triples containing 3 or 4.

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: A trace at 2 bounds the exponent on the even base for each pair of outside primes under two divisibility conditions. Removing the divisibility conditions and covering the exponents below each bound remain open. The fallback needs an upper height bound. Two earlier transfers are retired. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Frey representation and trace at 2<br/>Exponent on the even base bounded<br/>under two divisibility conditions"]
    F -.-> O["Open<br/>Remove divisibility conditions<br/>Cover exponents below each bound"]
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

Lean checks the supporting algebraic identities. PARI checks local conductors, polynomial constants, unit lifts, twists at 2 and finite-field calculations. The exponent bound and its applications of modularity and level lowering are written proofs. [Verification details and commands](Results.md#reproduce) · [Results catalogue](Results.md)
