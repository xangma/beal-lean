# Partial results on Beal’s conjecture

Beal’s conjecture says that if positive integers satisfy $A^x+B^y=C^z$ with $x,y,z>2$, then some prime divides all three bases. The unrestricted conjecture remains open.

## Results

- **There are no positive coprime solutions to $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$.** When $10\mid A$ and $3\mid B$, the signed trace at 2 already excludes form **e**. The full branch uses the Frey representation, an explicit genus-two curve, a 2-descent and Chabauty over $\mathbb Q(\sqrt5)$. The other divisibility cases of this signature remain open in this project. [Local exclusions](Signature3511.md) · [Proof and certificates](CuspExclusion.md)
- For every prime $p\ge13$, a positive coprime solution of $A^3+B^5=C^p$ with $3\mid BC$ and $5\mid AC$ would require **$624030=2\cdot3\cdot5\cdot11\cdot31\cdot61\mid C$** and a further prime divisor $\ell\ge2p-1$ with $\ell\equiv\pm1\bmod p$. The cubic base must satisfy **$A\bmod220\in\{1,89,131,219\}$**. At 31 and 61 only four good-reduction cases pass the first Frey representation's point-count test. The second representation excludes all four. [Parity](UniformParity.md) · [Joint sieve](EvenRightBase.md#testing-both-lines-at-31-and-61) · [Cubic base](EvenRightBase.md#toric-splitting-at-a-common-parameter) · [Further prime divisor](EvenRightBase.md#the-unramified-alternative)
- **For each fixed prime $p\ge13$, only finitely many global parameters can support both prescribed cyclotomic lines**, even before imposing the power equation. The first representation's trivial quotient gives a point on a cover whose every component has genus at least two. For any finite set of primes, infinitely many parameters from positive coprime $A,B>1$ carry both lines and satisfy the power equation locally throughout that set. Whether even one primitive parameter meets all the global conditions remains open. [Residual characters](EvenRightBase.md#the-two-characters) · [Global finiteness](EvenRightBase.md#finitely-many-global-parameters-for-each-exponent) · [Local construction](EvenRightBase.md#common-parameters-at-finitely-many-places)
- For $p=19$, a primitive solution in this family would force **Mordell–Weil rank at least three**. Two independent classes are known. When the strict class quotient has dimension $q=0$, a negative Cassels–Tate sign proves rank two and excludes the branch. The sign can be computed from a monic quadratic with two coefficients in a degree-18 field. Such a pair exists unconditionally, and at least one coefficient must generate the full field. The coefficients and sign remain unknown. [Rank obstruction](CuspLog19.md) · [Quadratic norm test](QuadraticNorm19.md) · [Conic sign formula](NormConic19.md)
- Lean proves the conjecture for $A,B,C\leq 6$ with unbounded exponents. It also proves that if an odd prime $q$ divides both left exponents and $A,B$ are coprime, then $C$ has two distinct prime factors, one congruent to $1\bmod 2q$. [General theorems](Beal.lean)
- An exact search of bases 1 through 256 and exponents 3 through 1024 found 2,535 distinct equalities between power values and zero primitive solutions. The search counts each equality once across different representations of the same power. [Search program](Search.lean) · [Search result](search.log)

For exponent 19 the strict ideal quotient has **$q=0$ under GRH for its nontrivial quadratic Hecke characters**. Unconditionally, in the degree-54 field all 587 primes outside $2,3,5,19$ of norm at most 4,314 and all 27 primes above $2,3,5,19$ are individually principal. Their principal divisors span the full integer lattice. A nontrivial strict character would force a zero with $5/8<\operatorname{Re}s<1$ and $|\operatorname{Im}s|<110$. The two classes in the quotient of the middle Selmer group by its strict characters are distinguished by Frobenius values at 23 and 71. [Principal ideals and the unit norm equation](NormUnits19.md) · [Class quotient](StrictClasses19.md) · [Finite zero test](StrictZeros19.md) · [Reciprocity and duality](MiddleReciprocity19.md)

## Pathways to resolving the conjecture

```mermaid
flowchart TD
    accTitle: Paths to resolving Beal’s conjecture
    accDescr: In one family the exponent 11 is excluded. For each prime exponent at least 13 the global candidate set is finite, and every finite list of local tests still admits parameters. Exponent 19 also has a rank test.
    B["Beal’s conjecture"] -->|Disprove| X["Find a primitive equality<br/>None in the bounded search"]
    B -->|Prove| R["Cover every exponent triple<br/>from 4 and the odd primes"]
    R -.-> O["Other triples and divisibility cases<br/>beyond this descent"]
    R --> F["A³ + B⁵ = Cᵖ<br/>3 ∣ BC and 5 ∣ AC"]
    F --> K["p = 11 excluded<br/>Prime p ≥ 13 forces 624030 ∣ C"]
    K --> H["p = 19<br/>A solution would force rank ≥ 3"]
    K --> U["Finitely many global parameters per p<br/>Both lines survive finite local tests"]
    U --> M["Determine which global points<br/>carry both lines"]
    H --> P["Establish q = 0<br/>Find a quadratic norm witness"]
    P --> V["−1 excludes this branch<br/>+1 leaves its rank unresolved"]
```

For pairwise coprime exponents $r,s,u$, every $t\ne0,1$ in any field occurs as $-b^s/a^r$ for nonzero $a,b,c$ satisfying $a^r+b^s=c^u$. Thus testing the power equation at an auxiliary prime discards no noncuspidal parameter, even when $15p\mid\ell-1$ for $(3,5,p)$ with $p\ge7$ prime. The stable line in the Frey representation supplies an additional restriction in this family. [Lean proof](Beal.lean) · [Pacetti and Villagra Torcomian, Remark 7.15](https://arxiv.org/html/2512.17845v1#S7.Thmprop15)

## Which files matter for which result?

| To follow | Start here | What the supporting files establish |
| --- | --- | --- |
| The restricted $p=11$ proof | [Cusp exclusion](CuspExclusion.md) | The local sieve forces a stable line, the explicit cover represents it, and descent and Chabauty exclude its finite parameters. The checks below reproduce the computational steps. |
| The argument for all $p\ge13$ in this family | [Uniform parity](UniformParity.md) and [the even right-hand base](EvenRightBase.md) | These notes give necessary conditions on any solution and specify the remaining obstruction. |
| The open $p=19$ calculation | [Level 19](Level19.md), [strict classes](StrictClasses19.md) and [the pairing sign](NormConic19.md) | The files with “19” in their names record models, arithmetic certificates and intermediate reductions for this one exponent. The JSON files supply exact coefficients to the corresponding verifiers. |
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
