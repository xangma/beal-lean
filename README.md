# Partial results on Beal’s conjecture

Beal’s conjecture says that if positive integers satisfy $A^x+B^y=C^z$ with $x,y,z>2$, then some prime divides all three bases. The unrestricted conjecture remains open.

## Results

- **There are no positive coprime solutions to $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$.** When $10\mid A$ and $3\mid B$, the signed trace at 2 already excludes form **e**. The full branch uses the Frey representation, an explicit genus-two curve, a 2-descent and Chabauty over $\mathbb Q(\sqrt5)$. The other divisibility cases of this signature remain open in this project. [Local exclusions](Signature3511.md) · [Proof and certificates](CuspExclusion.md)
- For every prime $p\ge13$, a positive coprime solution of $A^3+B^5=C^p$ with $3\mid BC$ and $5\mid AC$ would require **$65708269123530=2\cdot3\cdot5\cdot11\cdot19\cdot29\cdot31\cdot41\cdot59\cdot61\cdot79\mid C$** and **$A\bmod220\in\{1,89,131,219\}$**. Some prime divisor $\ell\ge2p-1$ of $C$ satisfies $\ell\equiv\pm1\bmod p$. It is distinct from the eleven listed primes except possibly when $(p,\ell)=(13,79)$ or $(29,59)$. [Parity](UniformParity.md) · [Joint order tests](EvenRightBase.md#the-forced-prime-79) · [Cubic base](EvenRightBase.md#toric-splitting-at-a-common-parameter) · [Further prime divisor](EvenRightBase.md#the-unramified-alternative)
- **For each fixed prime $p\ge13$, only finitely many global parameters can support both prescribed cyclotomic lines.** For a given first-cover point on the primitive branch, a cyclotomic $p$-torsion test on an explicit genus-two Jacobian decides whether it lifts to the second. Every finite list of local tests still admits infinitely many parameters. [Global lifting test](CompanionPrym.md) · [Finiteness](EvenRightBase.md#finitely-many-global-parameters-for-each-exponent) · [Local construction](EvenRightBase.md#common-parameters-at-finitely-many-places)
- **For $A^3+B^5=C^{19}$ with $3\mid BC$ and $5\mid AC$, the primitive branch is excluded if $q=0$**, where $q$ is the dimension of a specified ideal class quotient. Unconditionally, any such solution would give a nonzero strict ideal character represented by a rational Prym point. On the genus-82 joint cover the eligible ordinary point must lift to a fixed genus-seven curve. In its dyadic cusp disk the tangent and the Prym reduction image give distinct lines over $\mathbf F_4$ modulo 8. [Proof of the exclusion](JointPoints19.md#a-dyadic-tangent-test-on-the-pointed-prym) · [Small quartic and the two columns](PrymTwist19.md#the-two-columns-modulo-8) · [Class quotient](StrictClasses19.md#the-quotient)
- Independently, at $p=19$ a solution would force Mordell–Weil rank at least three on the genus-four Jacobian. A rank upper bound of two would exclude the branch. In the current 2-descent, Selmer dimension three requires both $q=0$ and a nonzero Cassels–Tate row. [Rank obstruction](CuspLog19.md) · [Full Selmer dimension](MiddleReciprocity19.md#the-remaining-pairing-can-be-evaluated-at-2)
- Lean proves the conjecture for $A,B,C\leq 6$ with unbounded exponents. It also proves that if an odd prime $q$ divides both left exponents and $A,B$ are coprime, then $C$ has two distinct prime factors, one congruent to $1\bmod 2q$. [General theorems](Beal.lean)
- An exact search of bases 1 through 256 and exponents 3 through 1024 found 2,535 distinct equalities between power values and zero primitive solutions. The search counts each equality once across different representations of the same power. [Search program](Search.lean) · [Search result](search.log)

For exponent 19 the strict ideal quotient has **$q=0$ under GRH for its nontrivial quadratic Hecke characters**. Unconditionally, all primes of norm at most 4,314 in the degree-54 field and all its primes above $2,3,5,19$ are principal. All 262,143 quartics arising from ordinary units are excluded. The degree-18 base field has class number one. Every nontrivial two-torsion class of the degree-54 field therefore supplies one candidate for the second norm test. The survivors inject into the two-torsion of a six-dimensional torus class group. Six explicit units generate an odd-index subgroup of the torus’s ordinary units. A survivor would have an integral representative of height $86.4<H_1<795.692$ and would force a Hecke zero with $2/3<\operatorname{Re}s<9999/10000$ and $\pi/28<|\operatorname{Im}s|<3$. [Torus units and the second norm](RelativeClasses19.md#six-explicit-torus-units-and-their-saturation-at-two) · [Quartic and height tests](StrictClasses19.md) · [Finite zero test](StrictZeros19.md) · [Selmer quotient at 23 and 71](MiddleReciprocity19.md)

## Pathways to resolving the conjecture

```mermaid
flowchart TD
    accTitle: Paths to resolving Beal’s conjecture
    accDescr: In the indicated family exponent 11 is excluded. Higher primes have a companion lifting test. At exponent 19 a solution forces a nonzero strict ideal quotient. GRH for its quadratic characters rules this out.
    B["Beal’s conjecture"] -->|Disprove| X["Find a primitive equality<br/>None in the bounded search"]
    B -->|Prove| R["Cover every exponent triple<br/>from 4 and the odd primes"]
    R -.-> O["Other triples and divisibility cases<br/>beyond this descent"]
    R --> F["A³ + B⁵ = Cᵖ<br/>3 ∣ BC and 5 ∣ AC"]
    F --> K["p = 11 excluded<br/>Prime p ≥ 13 forces eleven primes to divide C"]
    K --> H["p = 19<br/>A solution would force rank ≥ 3"]
    K --> U["Finitely many global parameters per p<br/>Both lines survive finite local tests"]
    U --> M["Apply the companion torsion test<br/>to the global first-cover points"]
    M --> J["p = 19 · dyadic lines are disjoint<br/>A solution forces q > 0"]
    J --> P["Prove q = 0<br/>Torus class-group parity, ideal norms, or low zeros"]
```

For pairwise coprime exponents $r,s,u$, every $t\ne0,1$ in any field occurs as $-b^s/a^r$ for nonzero $a,b,c$ satisfying $a^r+b^s=c^u$. Thus testing the power equation at an auxiliary prime discards no noncuspidal parameter, even when $15p\mid\ell-1$ for $(3,5,p)$ with $p\ge7$ prime. The stable line in the Frey representation supplies an additional restriction in this family. [Lean proof](Beal.lean) · [Pacetti and Villagra Torcomian, Remark 7.15](https://arxiv.org/html/2512.17845v1#S7.Thmprop15)

## Which files matter for which result?

| To follow | Start here | What the supporting files establish |
| --- | --- | --- |
| The restricted $p=11$ proof | [Cusp exclusion](CuspExclusion.md) | The local sieve forces a stable line, the explicit cover represents it, and descent and Chabauty exclude its finite parameters. The checks below reproduce the computational steps. |
| The argument for all $p\ge13$ in this family | [Uniform parity](UniformParity.md), [the even right-hand base](EvenRightBase.md) and [the companion Jacobian](CompanionPrym.md) | These notes give the eleven forced prime divisors, the global lifting criterion and the remaining rational-point problem. |
| The open $p=19$ calculation | [Joint points](JointPoints19.md), [first cover](Level19.md), [strict classes](StrictClasses19.md) and [the pairing sign](NormConic19.md) | The dyadic comparison excludes the primitive branch under $q=0$. The first-cover rank obstruction gives an independent approach. |
| Independent calculations | [Degree-11 fields](DegreeEleven.md), [bounded quintic points](CuspClasses.md#small-points-and-their-images) and [bounded integer search](Search.lean) | These give additional field restrictions or results within stated search bounds. They can be skipped when following the main exclusion. |

At exponent 19, the coefficient-recovery script regenerates the cover from the original archive. Its verifier can check the stored coefficients directly. [Coefficient recovery](recover_cover19.py) · [Cover verifier](verify_cover19.py)

## Reproduce

The repository pins Lean 4.36.0 and mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. With Elan installed, run from the repository root.

```sh
lake exe cache get
lake build
```

The default build checks eight Lean modules. The stand-alone search uses the command below. Some exponent-19 matrix proofs also take generated inputs from their own drivers. [Example driver and kernel checks](MiddleReciprocity19.md)

Run the Python certificates with assertions enabled. The first command recomputes the local trace tables offline. The second also compares the Hecke coefficients against the public LMFDB SQL mirror and requires `psql` and network access.

```sh
python3 -B verify_signature3511.py
python3 -B verify_signature3511.py --lmfdb
```

The following commands check the birational map, identification with the Frey cover, cusp restrictions, rank bound and the two logarithm matrices. The FLINT scripts declare their dependencies for `uv`. The descent and the independent Coleman integration were run with SageMath 10.10. Lean checks the finite permutation, trace, residue and matrix calculations. The global arithmetic geometry is given as a written proof.

```sh
uv run --python 3.12 verify_hyperelliptic.py
sage -python verify_belyi_ramification.py
uv run --python 3.12 verify_monodromy.py
python3 -B verify_cusp_classes.py
sage -python rank_certificate.py
uv run --python 3.12 chabauty_certificate.py
sage -python verify_coleman.py
```

To repeat the bounded search with the same Lean environment, run

```sh
lake env lean -j1 --run Search.lean 256 3 1024
```
