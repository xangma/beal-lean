# Partial results on Beal’s conjecture

Beal’s conjecture says that if positive integers satisfy $A^x+B^y=C^z$ with $x,y,z>2$, then some prime divides all three bases. The unrestricted conjecture remains open.

## Results

- **There are no positive coprime solutions to $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$.** When $10\mid A$ and $3\mid B$, the signed trace at 2 already excludes form **e**. The full branch uses the Frey representation, an explicit genus-two curve, a 2-descent and Chabauty over $\mathbb Q(\sqrt5)$. The other divisibility cases of this signature remain open in this project. [Local exclusions](Signature3511.md) · [Proof and certificates](CuspExclusion.md)
- For every prime $p\ge13$, a positive coprime solution of $A^3+B^5=C^p$ with $3\mid BC$ and $5\mid AC$ would require **$65708269123530=2\cdot3\cdot5\cdot11\cdot19\cdot29\cdot31\cdot41\cdot59\cdot61\cdot79\mid C$** and **$A\bmod220\in\{1,89,131,219\}$**. Some prime divisor $\ell\ge2p-1$ of $C$ satisfies $\ell\equiv\pm1\bmod p$. It is distinct from the eleven listed primes except possibly when $(p,\ell)=(13,79)$ or $(29,59)$. [Parity](UniformParity.md) · [Joint order tests](EvenRightBase.md#the-forced-prime-79) · [Cubic base](EvenRightBase.md#toric-splitting-at-a-common-parameter) · [Further prime divisor](EvenRightBase.md#the-unramified-alternative)
- **For each fixed prime $p\ge13$, only finitely many global parameters can support both prescribed cyclotomic lines.** For a given first-cover point on the primitive branch, a cyclotomic $p$-torsion test on an explicit genus-two Jacobian decides whether it lifts to the second. Every finite list of local tests still admits infinitely many parameters. [Global lifting test](CompanionPrym.md) · [Finiteness](EvenRightBase.md#finitely-many-global-parameters-for-each-exponent) · [Local construction](EvenRightBase.md#common-parameters-at-finitely-many-places)
- At $p=19$, **every eligible ordinary point on the genus-82 joint cover reduces to the same cusp at every place over 23, 29, 41, 71 and 79**. Its first-cover image must lift to one fixed genus-seven curve over $K=\mathbb Q(\sqrt5)$. Reduction at 71 distinguishes its two lifts. If $q=0$, exactly one gives a Prym class divisible by two over $K$. The joint cover has exactly three rational cusps. The pointed Prym has 2-Selmer dimension exactly $q+2$. If $q=0$, its rank is one or two. Whether any eligible ordinary point exists remains open. [Global double-cover lift](JointPoints19.md#a-single-global-double-cover-for-every-eligible-point) · [Selection at 71](JointPoints19.md#selecting-the-global-lift-at-71) · [Prym 2-descent](JointPoints19.md#the-pointed-prym-2-selmer-group) · [Restrictions on the bases](JointPoints19.md#which-primes-can-divide-the-quintic-base)
- For $p=19$, a primitive solution in this family would force **Mordell–Weil rank at least three**. If the strict class quotient has dimension $q=0$, a negative Cassels–Tate sign gives rank two. A positive sign leaves a second possible exclusion by a failed 4-Selmer lift. A norm point would evaluate the first sign. Such points exist, and sixteen explicit maximal quaternion orders give integral equations for finding one. The sign remains unknown. [Rank obstruction](CuspLog19.md) · [Quadratic norm test](QuadraticNorm19.md) · [Integral norm coordinates](NormConic19.md#integral-coordinates-for-a-norm-witness) · [4-Selmer test](SelmerLift19.md#a-second-pairing-test-when-the-first-entry-vanishes)
- Lean proves the conjecture for $A,B,C\leq 6$ with unbounded exponents. It also proves that if an odd prime $q$ divides both left exponents and $A,B$ are coprime, then $C$ has two distinct prime factors, one congruent to $1\bmod 2q$. [General theorems](Beal.lean)
- An exact search of bases 1 through 256 and exponents 3 through 1024 found 2,535 distinct equalities between power values and zero primitive solutions. The search counts each equality once across different representations of the same power. [Search program](Search.lean) · [Search result](search.log)

For exponent 19 the strict ideal quotient has **$q=0$ under GRH for its nontrivial quadratic Hecke characters**. Unconditionally, in the degree-54 field all 587 primes outside $2,3,5,19$ of norm at most 4,314 and all 27 primes above $2,3,5,19$ are individually principal. Their principal divisors span the full integer lattice. A nontrivial strict character would force a zero with $5/8<\operatorname{Re}s<1$ and $|\operatorname{Im}s|<110$. The two classes in the quotient of the middle Selmer group by its strict characters are distinguished by Frobenius values at 23 and 71. [Principal ideals and the unit norm equation](NormUnits19.md) · [Class quotient](StrictClasses19.md) · [Finite zero test](StrictZeros19.md) · [Reciprocity and duality](MiddleReciprocity19.md)

## Pathways to resolving the conjecture

```mermaid
flowchart TD
    accTitle: Paths to resolving Beal’s conjecture
    accDescr: In one family exponent 11 is excluded. Higher primes have a companion lifting test. At exponent 19 the ordinary points project to a fixed genus-seven curve. Two independent classes survive the pointed Prym 2-descent. Finding the ordinary points remains open.
    B["Beal’s conjecture"] -->|Disprove| X["Find a primitive equality<br/>None in the bounded search"]
    B -->|Prove| R["Cover every exponent triple<br/>from 4 and the odd primes"]
    R -.-> O["Other triples and divisibility cases<br/>beyond this descent"]
    R --> F["A³ + B⁵ = Cᵖ<br/>3 ∣ BC and 5 ∣ AC"]
    F --> K["p = 11 excluded<br/>Prime p ≥ 13 forces eleven primes to divide C"]
    K --> H["p = 19<br/>A solution would force rank ≥ 3"]
    K --> U["Finitely many global parameters per p<br/>Both lines survive finite local tests"]
    U --> M["Apply the companion torsion test<br/>to the global first-cover points"]
    M --> J["p = 19 · Prym 2-Selmer dimension q + 2<br/>Find a second point for the disk test at 71"]
    H --> P["Establish q = 0<br/>Find a quadratic norm witness"]
    P --> V["−1 excludes this branch<br/>For +1, test lifting to the 4-Selmer group"]
```

For pairwise coprime exponents $r,s,u$, every $t\ne0,1$ in any field occurs as $-b^s/a^r$ for nonzero $a,b,c$ satisfying $a^r+b^s=c^u$. Thus testing the power equation at an auxiliary prime discards no noncuspidal parameter, even when $15p\mid\ell-1$ for $(3,5,p)$ with $p\ge7$ prime. The stable line in the Frey representation supplies an additional restriction in this family. [Lean proof](Beal.lean) · [Pacetti and Villagra Torcomian, Remark 7.15](https://arxiv.org/html/2512.17845v1#S7.Thmprop15)

## Which files matter for which result?

| To follow | Start here | What the supporting files establish |
| --- | --- | --- |
| The restricted $p=11$ proof | [Cusp exclusion](CuspExclusion.md) | The local sieve forces a stable line, the explicit cover represents it, and descent and Chabauty exclude its finite parameters. The checks below reproduce the computational steps. |
| The argument for all $p\ge13$ in this family | [Uniform parity](UniformParity.md), [the even right-hand base](EvenRightBase.md) and [the companion Jacobian](CompanionPrym.md) | These notes give the eleven forced prime divisors, the global lifting criterion and the remaining rational-point problem. |
| The open $p=19$ calculation | [Joint points](JointPoints19.md), [first cover](Level19.md), [strict classes](StrictClasses19.md) and [the pairing sign](NormConic19.md) | Every eligible point lifts to the fixed genus-seven curve. A rank bound on the first cover gives a second route to exclusion. |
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
