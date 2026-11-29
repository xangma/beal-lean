# Partial results on Beal’s conjecture

Beal’s conjecture says that if positive integers satisfy $A^x+B^y=C^z$ with $x,y,z>2$, then some prime divides all three bases. The unrestricted conjecture remains open.

## Results

- **Across all exponent triples**, a primitive counterexample requires $H=C^u\ge2^{80}$, $R^{105}<H^{71}$ and $R=\operatorname{rad}(ABC)>10^7$ with a prime factor at least 59. There is a height bound in terms of the two odd bases and the multiplicity of 2 in the even base. A single Frey curve also constrains the multiplicities at 2, 3 and 5, excluding some families that satisfy the equation modulo every fixed integer. [Height and support](FullConjecture.md) · [Three-power bounds](ThreePowers.md) · [Joint multiplicities and a locally soluble septic](JointMultiplicities.md)
- **Two factorizations of the same equality can force a prime outside a prescribed base.** For every prime $q\equiv1\bmod24$, an explicit residue test excludes half the primes in each of four progressions, with arbitrary square factors in the other two terms. The families include both parities of $C$ and a fourth power on either side. For squarefree $A,B>1$, odd $r,s,C$ also force an imaginary quadratic ideal class of exact order $2u$. A second, real class group excludes some cases that pass this order test and arbitrary precision at the left primes. [Four progressions and the residue test](GeneratorPrimeDivisors.md#a-second-factorization-for-either-parity) · [Real class-group obstruction](GeneratorPrimeDivisors.md#the-supplied-prime-and-the-real-class-field) · [Exact order](QuadraticPowerDescent.md)
- **There are no positive coprime solutions to $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$.** The proof uses a genus-two curve, 2-descent and Chabauty over $\mathbb Q(\sqrt5)$. [Genus-two proof](CuspExclusion.md)
- **For every prime $p\ge11$, a primitive solution with $15\mid A$ requires $30\mid A$, $p\nmid C$ and a quintic base $B$ with no prime factor $7$ or $13\bmod15$.** The permitted positive $B$ have density zero. Also $p\mid B$ requires $p\equiv-1\bmod15$. The allowed residues of $B\bmod9$ are $\pm1,\pm2$, restricted to $\pm1$ for inert $p$. [Prime-divisor proof](Level135.md#prime-divisors-of-the-quintic-base) · [Genus-eleven target at exponent 11](Level135.md#an-explicit-global-cover-at-exponent-11)
- For every prime $p\ge13$, a positive coprime solution of $A^3+B^5=C^p$ with $3\mid BC$ and $5\mid AC$ would require **$65708269123530=2\cdot3\cdot5\cdot11\cdot19\cdot29\cdot31\cdot41\cdot59\cdot61\cdot79\mid C$** and **$A\bmod220\in\{1,89,131,219\}$**. Some prime divisor $\ell\ge2p-1$ of $C$ satisfies $\ell\equiv\pm1\bmod p$. It is distinct from the eleven listed primes except possibly when $(p,\ell)=(13,79)$ or $(29,59)$. [Parity](UniformParity.md) · [Joint order tests](EvenRightBase.md#the-forced-prime-79) · [Cubic base](EvenRightBase.md#toric-splitting-at-a-common-parameter) · [Further prime divisor](EvenRightBase.md#the-unramified-alternative)
- In this same family a computable test **forces $p\mid C$ for a set of primes of natural density $5/8$**. It uses the reductions of two fixed genus-two Jacobians and leaves the case $p\mid C$ open. [Trace test and density proof](VaryingPrime.md)
- **For each fixed prime $p\ge13$, only finitely many global parameters can support both prescribed cyclotomic lines.** For a given first-cover point on the primitive branch, a cyclotomic $p$-torsion test on an explicit genus-two Jacobian decides whether it lifts to the second. Every finite list of local tests still admits infinitely many parameters. [Global lifting test](CompanionPrym.md) · [Finiteness](EvenRightBase.md#finitely-many-global-parameters-for-each-exponent) · [Local construction](EvenRightBase.md#common-parameters-at-finitely-many-places)
- **There are no positive coprime solutions to $A^3+B^5=C^{19}$ with $3\mid BC$ and $5\mid AC$.** A solution would give a nonzero strict ideal character. These characters inject into the two-torsion of a torus class group whose ordinary class number is one. The proof uses Wang’s 2026 automorphy preprint and a certified bound for an Artin $L$-value. [Class-number proof and certificates](TorusClass19.md) · [Dyadic exclusion](JointPoints19.md#a-dyadic-tangent-test-on-the-pointed-prym)
- Independently, at $p=19$ a solution would force Mordell–Weil rank at least three on the genus-four Jacobian. A rank upper bound of two would exclude the branch. In the current 2-descent, Selmer dimension three requires both $q=0$ and a nonzero Cassels–Tate row. [Rank obstruction](CuspLog19.md) · [Full Selmer dimension](MiddleReciprocity19.md#the-remaining-pairing-can-be-evaluated-at-2)
- Lean proves the conjecture for $A,B,C\leq 6$ with unbounded exponents. It also proves that if an odd prime $q$ divides both left exponents and $A,B$ are coprime, then $C$ has two distinct prime factors, one congruent to $1\bmod 2q$. [General theorems](Beal.lean)
- An exact search of bases 1 through 256 and exponents 3 through 1024 found 2,535 distinct equalities between power values and zero primitive solutions. The search counts each equality once across different representations of the same power. [Search program](Search.lean) · [Search result](search.log)

## Pathways to resolving the conjecture

```mermaid
flowchart TD
    accTitle: Paths to resolving Beal’s conjecture
    accDescr: Across signatures, height, quadratic ideal classes and prime multiplicities restrict the bases. A second factorization forces outside primes in four families. In the 3,5 family two divisibility cases have stronger conclusions.
    B["Beal’s conjecture"] -->|Disprove| X["Find a primitive equality<br/>None in the bounded search"]
    B -->|Prove| R["Cover every exponent triple<br/>from 4 and the odd primes"]
    R --> O["Varying exponents<br/>Two factorizations can force an outside prime"]
    R --> N["(3,5,p), 15 ∣ A, p ≥ 11<br/>30 ∣ A, p ∤ C, density-zero B"]
    R --> F["A³ + B⁵ = Cᵖ<br/>3 ∣ BC and 5 ∣ AC"]
    F --> K["p = 11 excluded<br/>Descent and Chabauty"]
    F --> U["p ≥ 13<br/>Eleven forced prime divisors of C"]
    U --> J["p = 19 excluded<br/>A solution needs q > 0, but the torus gives q = 0"]
    U --> D["p = 31: a solution needs rank ≥ 4<br/>15 possible full Frey division fields"]
    U --> M["Remaining primes<br/>Density 5/8 forced into p ∣ C"]
```

The unrestricted height bound remains open. The quadratic tests use the exponents and primes actually supplied by the equality. They exclude $2^r+101^s=C^u$ for $r,s\equiv5\bmod6$ and $3\mid u$, although infinitely many prime $C$ pass the earlier class-order and left-prime tests for $u=3$. A separate even-$C$ exclusion has the prime dividing $u$ and the squarefree parts of the bases growing together. A general proof would have to control bases passing the comparisons in both fields. [Ray-class control and unbounded-prime family](GeneratorPrimeDivisors.md) · [Frey exclusions](JointMultiplicities.md#what-remains-for-full-beal)

At $p=31$ a primitive solution would give a fourth independent divisor class. The rank-three descent requires strict dimension one and odd localization rank eight. An independent test leaves just 15 possible full $31$-division fields for the normalized plus Frey Jacobian. The cubic base modulo 683 selects one or seven of these fields. Every field passes the comparisons at 31 and 683 for some base. [Rank criterion](CuspLog31.md) · [Ordinary class and dyadic relation test](Dyadic31.md#ordinary-classes-and-nine-dyadic-relations) · [Division-field and base tests](VaryingPrime.md#a-condition-on-the-actual-cubic-base-at-31-and-683)

For pairwise coprime exponents $r,s,u$, every $t\ne0,1$ in any field occurs as $-b^s/a^r$ for nonzero $a,b,c$ satisfying $a^r+b^s=c^u$. Thus testing the power equation at an auxiliary prime discards no noncuspidal parameter, even when $15p\mid\ell-1$ for $(3,5,p)$ with $p\ge7$ prime. The stable line in the Frey representation supplies an additional restriction in this family. [Lean proof](Beal.lean) · [Pacetti and Villagra Torcomian, Remark 7.15](https://arxiv.org/html/2512.17845v1#S7.Thmprop15)

## Which files matter for which result?

| To follow | Start here | What the supporting files establish |
| --- | --- | --- |
| The restricted $p=11$ proof | [Cusp exclusion](CuspExclusion.md) | The local sieve forces a stable line, the explicit cover represents it, and descent and Chabauty exclude its finite parameters. The checks below reproduce the computational steps. |
| The argument for all $p\ge13$ in this family | [Uniform parity](UniformParity.md), [the even right-hand base](EvenRightBase.md) and [the companion Jacobian](CompanionPrym.md) | These notes give the eleven forced prime divisors, the global lifting criterion and the remaining rational-point problem. |
| The restricted $p=19$ proof | [Dyadic exclusion](JointPoints19.md#a-dyadic-tangent-test-on-the-pointed-prym), [strict classes](StrictClasses19.md) and [torus class number](TorusClass19.md) | The dyadic comparison forces a nonzero character. The class-number certificate excludes it. |
| Independent calculations | [Degree-11 fields](DegreeEleven.md), [bounded quintic points](CuspClasses.md#small-points-and-their-images) and [bounded integer search](Search.lean) | These give additional field restrictions or results within stated search bounds. They can be skipped when following the main exclusion. |

At exponent 19, the coefficient-recovery script regenerates the cover from the original archive. Its verifier can check the stored coefficients directly. [Coefficient recovery](recover_cover19.py) · [Cover verifier](verify_cover19.py)

## Reproduce

The repository pins Lean 4.36.0 and mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. With Elan installed, run from the repository root.

```sh
lake exe cache get
lake build
```

The default build checks nine Lean modules, including the height cutoffs, full-modulus criteria and finite certificates for the locally soluble septic. Some exponent-19 matrix proofs also take generated inputs from their own drivers. [Example driver and kernel checks](MiddleReciprocity19.md)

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
