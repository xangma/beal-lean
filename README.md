# Partial results on Beal’s conjecture

Beal’s conjecture says that if positive integers satisfy $A^x+B^y=C^z$ with $x,y,z>2$, then some prime divides all three bases. The unrestricted conjecture remains open.

## Results

- Lean proves the conjecture for $A,B,C\leq 6$ with unbounded exponents. It also proves that if an odd prime $q$ divides both left exponents and $A,B$ are coprime, then $C$ has two distinct prime factors, one congruent to $1\bmod 2q$. [General theorems](Beal.lean)
- For a positive coprime solution of $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$, a computer-assisted argument forces $831{,}750{,}242{,}070$ to divide $C$. In particular, it rules out $10\mid A$ and $3\mid B$. It also determines the two residual Frey representations up to semisimplification. The argument uses exact point counts, published theorems on Galois representations and class field theory, and the LMFDB Hecke catalogue. [Local exclusions and form e](Signature3511.md) · [Why 11 divides $C$](IsogenyCover.md#why-11-divides-c) · [Lean point-count certificates](SplitPrimeSieve.lean)
- The same solution would give a $\mathbb Q(\sqrt5)$-point on an explicit genus-two curve above $t=-B^5/A^3$. An exact sieve excludes all 608,383 negative rational parameters of height at most 1,000. The simultaneous cover for both isogenies is connected of genus 26. [Argument and reproduction](IsogenyCover.md) · [Plane equation](IsogenyCover.json) · [Lean monodromy calculation](IsogenyCover.lean)
- An exact search of bases 1 through 256 and exponents 3 through 1024 found 2,535 distinct equalities between power values and zero primitive solutions. The search counts each equality once across different representations of the same power. [Search program](Search.lean) · [Search result](search.log)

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

To repeat the bounded search with the same Lean environment, run

```sh
lake env lean -j1 --run Search.lean 256 3 1024
```
