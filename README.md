# Partial results on Beal’s conjecture

Beal’s conjecture says that if positive integers satisfy $A^x+B^y=C^z$ with $x,y,z>2$, then some prime divides all three bases. The unrestricted conjecture remains open.

## Results

- **There are no positive coprime solutions to $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$.** This includes $10\mid A$ and $3\mid B$. The computer-assisted proof uses the Frey representation, an explicit genus-two curve, a 2-descent and Chabauty over $\mathbb Q(\sqrt5)$. The remaining divisibility cases of this signature and the unrestricted conjecture are open in this project. [Proof and certificates](CuspExclusion.md)
- For every prime $p\ge13$, a positive coprime solution of $A^3+B^5=C^p$ with $3\mid BC$ and $5\mid AC$ would require **$330\mid C$** and a further prime divisor $\ell\ge2p-1$ with $\ell\equiv\pm1\bmod p$. In particular either left base being even excludes a solution. The proof uses PVT level lowering, Jaswal's reducibility criterion and exact computations at 2 and 11. The remaining case with those divisors of $C$ is open. [Parity and the factor 330](UniformParity.md) · [Global prime-divisor argument](EvenRightBase.md)
- For $p=19$, a primitive solution in this family would force **Mordell–Weil rank at least three**. Two independent classes are known. When the strict class quotient has dimension $q=0$, a negative Cassels–Tate sign proves rank two and excludes the branch. The sign can be computed from a monic quadratic with two coefficients in a degree-18 field. Such a pair exists unconditionally, and at least one coefficient must generate the full field. The coefficients and sign remain unknown. [Rank obstruction](CuspLog19.md) · [Quadratic norm test](QuadraticNorm19.md) · [Conic sign formula](NormConic19.md)
- Lean proves the conjecture for $A,B,C\leq 6$ with unbounded exponents. It also proves that if an odd prime $q$ divides both left exponents and $A,B$ are coprime, then $C$ has two distinct prime factors, one congruent to $1\bmod 2q$. [General theorems](Beal.lean)
- For $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$, the Frey representations attached to a primitive solution would both have a stable line, and $1{,}740{,}853{,}256{,}652{,}510$ would divide $C$. The signed trace at 2 already excludes form **e** when $10\mid A$ and $3\mid B$. These deductions use the Pacetti–Villagra Torcomian level-lowering theorem, the LMFDB Hecke catalogue and exact point counts. [Local exclusions](Signature3511.md) · [Coefficient prime 11](IsogenyCover.md#why-11-divides-c) · [Lean point counts](SplitPrimeSieve.lean)
- On the explicit genus-two curve over $\mathbb Q(\sqrt5)$ the Jacobian has rank 2 and torsion of order 2. The denominator conditions at 19, 31 and 59 force a point into two pairs of residue disks. Each pair contains exactly its known cusp, and both cusps map to $s=\infty$. This excludes every finite Beal parameter on this curve, without a height bound. [Proof](CuspExclusion.md) · [Model and map](HyperellipticModel.md) · [2-descent](JacobianDescent.md)
- An exact search of bases 1 through 256 and exponents 3 through 1024 found 2,535 distinct equalities between power values and zero primitive solutions. The search counts each equality once across different representations of the same power. [Search program](Search.lean) · [Search result](search.log)

For exponent 19 the strict ideal quotient has **$q=0$ under GRH for its nontrivial quadratic Hecke characters**. Unconditionally, in the degree-54 field all 587 primes outside $2,3,5,19$ of norm at most 4,314 and all 27 primes above $2,3,5,19$ are individually principal. Their principal divisors span the full integer lattice. A nontrivial strict character would force a zero with $5/8<\operatorname{Re}s<1$ and $|\operatorname{Im}s|<110$. The two classes in the quotient of the middle Selmer group by its strict characters are distinguished by Frobenius values at 23 and 71. [Principal ideals and the unit norm equation](NormUnits19.md) · [Class quotient](StrictClasses19.md) · [Finite zero test](StrictZeros19.md) · [Reciprocity and duality](MiddleReciprocity19.md)

## Pathways to resolving the conjecture

```mermaid
flowchart TD
    accTitle: Paths to resolving Beal’s conjecture
    accDescr: A primitive counterexample would disprove Beal. One family forces a stable line for every prime exponent at least 13. The exponent-19 test needs a strict class condition and a pairing sign.
    B["Beal’s conjecture"] -->|Disprove| X["Find a primitive equality<br/>None in the bounded search"]
    B -->|Prove| R["Cover every exponent triple<br/>from 4 and the odd primes"]
    R -.-> O["Other triples and divisibility cases<br/>beyond this descent"]
    R --> F["A³ + B⁵ = Cᵖ<br/>3 ∣ BC and 5 ∣ AC"]
    F --> K["p = 11 excluded<br/>Prime p ≥ 13 forces 330 ∣ C"]
    K --> H["p = 19<br/>A solution would force rank ≥ 3"]
    K --> U["All p ≥ 13<br/>Can the forced stable line occur?"]
    H --> P["Establish q = 0<br/>Find a quadratic norm witness"]
    P --> V["−1 excludes this branch<br/>+1 leaves its rank unresolved"]
```

For pairwise coprime exponents $r,s,u$, every $t\ne0,1$ in any field occurs as $-b^s/a^r$ for nonzero $a,b,c$ satisfying $a^r+b^s=c^u$. Thus testing the power equation at an auxiliary prime discards no noncuspidal parameter, even when $15p\mid\ell-1$ for $(3,5,p)$ with $p\ge7$ prime. The stable line in the Frey representation supplies an additional restriction in this family. [Lean proof](Beal.lean) · [Pacetti and Villagra Torcomian, Remark 7.15](https://arxiv.org/html/2512.17845v1#S7.Thmprop15)

The bounded search covers bases 1–256 and exponents 3–1024. For exponent 19, a single square test decides each proposed coefficient pair. An alternative uses any of twelve ideals of norm 171 and two factors above one auxiliary prime. The strict class condition holds under the GRH stated above. [Exponent reduction](Beal.lean) · [Strict class condition](StrictZeros19.md) · [Quadratic witnesses](QuadraticNorm19.md) · [Auxiliary prime](QuarticIdeals19.md) · [Norm-nine criterion](VariableNorm19.md)

## Reproduce

The repository pins Lean 4.36.0 and mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. With Elan installed, run from the repository root.

```sh
lake exe cache get
lake build
```

The Python check recomputes the local trace tables offline. The second invocation also compares the Hecke coefficients against the public LMFDB SQL mirror and requires `psql` and network access.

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

Two independent computations also restrict the corresponding degree-11 number field and find all quintic points through coordinate height 1,000. [Degree-11 field](DegreeEleven.md) · [Bounded quintic-point search](CuspClasses.md#small-points-and-their-images)

To repeat the bounded search with the same Lean environment, run

```sh
lake env lean -j1 --run Search.lean 256 3 1024
```
