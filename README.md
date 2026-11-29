# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current Frey argument](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

The active route compares a hypothetical primitive equality $a^q+c^h=C^p$ with candidate modular forms. Here $q,h,p>3$ are distinct primes with $q>h$. When both tests below hold, the exponents alone determine the conductor away from $p$ as the bases vary. Other forms with that conductor remain to be ruled out.

The hypergeometric Frey representation has parameter $t=-a^q/c^h$. Each test proves absolute irreducibility modulo every prime above $p$ and excludes one boundary specialization with complex multiplication (CM). At the indicated prime, the representation has conductor exponent three and the boundary candidate has exponent at most two.

| Test on the bases | Prime tested | Boundary candidate excluded |
| --- | --- | --- |
| $h\mid c$ and $(4a^q)^{h-1}\not\equiv1\pmod{h^2}$ | $h$ | $t=0$ |
| $q\mid a$ and $(4c^h)^{q-1}\not\equiv1\pmod{q^2}$ | $q$ | $t=\infty$ |

When both tests hold, the motive is modular up to Tate twist, and the exact prime-to-$p$ residual conductor is $\operatorname{rad}(qh\mathcal O_K)^3$ over $K=\mathbb Q(\zeta_q)^+\mathbb Q(\zeta_h)^+$. [Conductor proof and hypotheses](AdaptedFrey.md#an-exponent-dependent-field-and-an-irreducibility-test)

**Next checkpoint.** Can the full conductor tables and allowed permutations force irreducibility when neither test applies, including when no exponent divides its own base? If the local tests can all fail, the next question is whether a global constraint can exclude surviving forms across the varying fields $K$. A full proof must also cover repeated exponents and triples containing 3 or 4.

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: The active hypergeometric Frey approach excludes boundary candidates under two tests. Other inputs and forms remain open. The fallback requires an upper height bound. Earlier transfers using rational elliptic twists or fixed covers encountered distinct obstructions. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Hypergeometric Frey representation<br/>Two tests on boundary candidates"]
    F -.-> O["Open<br/>Cover other inputs<br/>Eliminate remaining forms"]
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

Lean checks the adapted elliptic discriminant and twist-valuation identities. PARI checks 1,152 local reduction cases and 1,240 translated polynomial constants. The hypergeometric irreducibility and height arguments are written proofs. [All reproduction commands](Results.md#reproduce) · [Results catalogue](Results.md)
