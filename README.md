# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

Write a primitive equality as $a^d+b^p+c^e=0$ with nonzero signed bases and label the even base $b$. For distinct primes $d>e>3$ and $p>3$, the exponent $p$ can be bounded even when $de$ is coprime to all three bases. If $6\mid b$ and either $e\equiv3\pmod4$ or $d>B_-(e)$, there are **no solutions for $p>P_-(d,e)$**. Both bounds are computable. All three exponents can vary. [Theorem and hypotheses](ModularityBridge.md)

Here the minus Frey representation gives a trace test at 3. Its ramification at 2 survives for large $p$. A separate height argument bounds $p$ when the absolute value of $b$ is a power of two, for every fixed pair of integer exponents $d,e\ge3$, including cubes, fourth powers and repeated exponents. The plus representation still gives bounds using 2 in other divisibility cases. [Trace at 3 and obstruction at 2](ModularityBridge.md#why-the-minus-trace-at-3-cannot-simply-be-moved-to-2) · [Power-of-two proof](ModularityBridge.md#a-pure-power-of-two) · [Bounds using 2](Results.md#a-bound-for-the-exponent-on-the-even-base)

**Next checkpoint.** When $de$ is coprime to the bases, can the equality bound $p$ if the least odd prime divisor of $b$ is arbitrarily large? The first test is $b=\pm2^k\ell^m$ with $\ell$ a varying odd prime. The existing bounds depend on $d,e$ and leave smaller exponents open for each pair.

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: A trace at a fixed divisor of the even base bounds its exponent in the stated modular families. A height argument covers powers of two. Even bases with arbitrarily large least odd prime divisor and exponents below the pair-dependent bounds remain open in general. The fallback needs an upper height bound. Two earlier transfers are retired. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Bounds on the even-base exponent<br/>Trace at a fixed prime divisor<br/>Height for powers of two"]
    F -.-> O["Open<br/>Unbounded least odd prime divisor<br/>Exponents below each bound"]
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

Lean checks the supporting algebraic identities. PARI checks local conductors, polynomial constants, unit lifts, twists at 2 and finite-field calculations. The modularity, ramification and height arguments for the new bounds are written proofs. [Verification details and commands](Results.md#reproduce) · [Results catalogue](Results.md)
