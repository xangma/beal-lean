# Partial results on Beal’s conjecture

Beal’s conjecture says that if positive integers satisfy $A^x+B^y=C^z$ with $x,y,z>2$, then some prime divides all three bases. The unrestricted conjecture remains open.

## Results

- **There are no positive coprime solutions to $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$.** This includes $10\mid A$ and $3\mid B$. The computer-assisted proof uses the Frey representation, an explicit genus-two curve, a 2-descent and Chabauty over $\mathbb Q(\sqrt5)$. The remaining divisibility cases of this signature and the unrestricted conjecture are open in this project. [Proof and certificates](CuspExclusion.md)
- For every prime $p\ge13$, a positive coprime solution of $A^3+B^5=C^p$ with $3\mid BC$ and $5\mid AC$ would require **$330\mid C$** and a further prime divisor $\ell\ge2p-1$ with $\ell\equiv\pm1\bmod p$. In particular either left base being even excludes a solution. The proof uses PVT level lowering, Jaswal's reducibility criterion and exact computations at 2 and 11. The remaining case with those divisors of $C$ is open. [Parity and the factor 330](UniformParity.md) · [Global prime-divisor argument](EvenRightBase.md)
- For $p=19$, any such primitive solution would force **Mordell–Weil rank at least three** on the genus-four Jacobian over $\mathbb Q(\sqrt5)$. Two independent classes are known. If the strict class quotient has dimension $q=0$, a single Cassels–Tate sign decides whether the full 2-Selmer bound gives rank two. **A point on any of three explicit conics over the degree-54 bitangent field computes that sign.** All three have global points. On every one, the coordinate ratio $u/v$ must generate the whole bitangent field. Constructing a point and evaluating the sign remain open. A negative sign excludes the branch. A positive sign leaves the rank unresolved. [Rank obstruction](CuspLog19.md) · [Three conics and the sign evaluator](NormConic19.md) · [Marked-prime splitting test](ScalarTransfer19.md)
- Lean proves the conjecture for $A,B,C\leq 6$ with unbounded exponents. It also proves that if an odd prime $q$ divides both left exponents and $A,B$ are coprime, then $C$ has two distinct prime factors, one congruent to $1\bmod 2q$. [General theorems](Beal.lean)
- For $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$, the Frey representations attached to a primitive solution would both have a stable line, and $1{,}740{,}853{,}256{,}652{,}510$ would divide $C$. The signed trace at 2 already excludes form **e** when $10\mid A$ and $3\mid B$. These deductions use the Pacetti–Villagra Torcomian level-lowering theorem, the LMFDB Hecke catalogue and exact point counts. [Local exclusions](Signature3511.md) · [Coefficient prime 11](IsogenyCover.md#why-11-divides-c) · [Lean point counts](SplitPrimeSieve.lean)
- On the explicit genus-two curve over $\mathbb Q(\sqrt5)$ the Jacobian has rank 2 and torsion of order 2. The denominator conditions at 19, 31 and 59 force a point into two pairs of residue disks. Each pair contains exactly its known cusp, and both cusps map to $s=\infty$. This excludes every finite Beal parameter on this curve, without a height bound. [Proof](CuspExclusion.md) · [Model and map](HyperellipticModel.md) · [2-descent](JacobianDescent.md)
- An exact search of bases 1 through 256 and exponents 3 through 1024 found 2,535 distinct equalities between power values and zero primitive solutions. The search counts each equality once across different representations of the same power. [Search program](Search.lean) · [Search result](search.log)

For exponent 19 the strict ideal quotient has **$q=0$ under GRH for its nontrivial quadratic Hecke characters**. Unconditionally, in the degree-54 field all 587 primes outside $2,3,5,19$ of norm at most 4,314 and all 27 primes above $2,3,5,19$ are individually principal. Their principal divisors span the full integer lattice. A nontrivial strict character would force a zero with $5/8<\operatorname{Re}s<1$ and $|\operatorname{Im}s|<110$. The two classes in the quotient of the middle Selmer group by its strict characters are distinguished by Frobenius values at 23 and 71. [Principal ideals and the unit norm equation](NormUnits19.md) · [Class quotient](StrictClasses19.md) · [Finite zero test](StrictZeros19.md) · [Reciprocity and duality](MiddleReciprocity19.md)

## Pathways to resolving the conjecture

```mermaid
flowchart TD
    accTitle: Paths to resolving Beal’s conjecture
    accDescr: One primitive solution would disprove the conjecture. A proof must cover all reduced exponent triples. The current descent treats one family and has two outstanding steps at exponent 19.
    B["Beal’s conjecture"] -->|Disprove| X["Find one primitive solution"]
    X --> S["Bounded search completed<br/>Bases 1–256, exponents 3–1024<br/>None found"]
    B -->|Prove| T["Exclude every exponent triple<br/>drawn from 4 and the odd primes"]
    T --> F["Project focus<br/>A³ + B⁵ = Cᵖ<br/>3 divides BC and 5 divides AC"]
    T -.-> G["Beyond this descent<br/>Other triples and divisibility cases"]
    F --> J["p = 11<br/>This branch is excluded"]
    F --> U["Prime p ≥ 13<br/>330 divides C<br/>Both left bases must be odd"]
    U -.-> O["Other primes p ≥ 13<br/>Even-C cases remain in this approach"]
    U --> H["p = 19<br/>A solution would force rank ≥ 3"]
    H --> Q["Establish q = 0<br/>Known under GRH for the relevant characters"]
    H --> C["Find a point on any of three conics<br/>The slope must generate the degree-54 field"]
    Q --> P{"Pairing sign"}
    C --> P
    P -->|−1| L["Rank 2 would exclude this branch"]
    P -->|+1| V["Rank remains unresolved"]
```

The exponent reduction applies to arbitrary positive bases. The two rank outcomes in the diagram require both an exponent-19 conic point and the strict class-group condition. [Exponent reduction](Beal.lean) · [Bounded search](search.log) · [Strict class-group condition](StrictZeros19.md) · [Conic criterion](NormConic19.md)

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
