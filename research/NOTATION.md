# Reading the mathematics

[Overview](../README.md) · [Topics](CLAIMS.md) · [Who did what](CONTEXT.md) · [Proof notes](../proofs/README.md)

## A common starting point

Most routes begin by assuming a counterexample and deriving a necessary condition. If the calculation forces a prime to divide a base, the next task is to exclude that prime or contradict another necessary condition. A long list of individually strong conditions can still leave a gap.

For positive integers $A^r+B^s=C^u$ we usually write

$$
X=A^r,\qquad Y=B^s,\qquad H=C^u=X+Y.
$$

“Primitive” means $\gcd(A,B,C)=1$. In this equation that implies pairwise coprimality, since any prime dividing two terms divides the third. A nonunit positive base exceeds one. A **signature** is a triple of exponents. Some notes rearrange the terms, allow signs, or introduce coefficients. Always take the equation and its coprimality conditions from the statement in question.

A **reduced label** is $4$ or an odd prime. For example $a^{12}$ can be written $(a^3)^4$ or $(a^4)^3$. We may reduce each exponent independently. A proof using one such representation need not apply to every other one.

## A small example of what changes

Consider $1^4+31\cdot1^2=2^5$. The coefficient 31 prevents the middle term from being a higher power. For the more general equation $V^4+WY^2=Z^5$ with $W$ squarefree, a prime $p\mid W$ occurs in $WY^2$ to order $1+2v_p(Y)$. If $WY^2$ is a power of exponent at least three, then $p\mid Y$. Thus the full power condition implies $W\mid Y$.

This explains why a [list for arbitrary positive Y](results/descent.md#primitive-quintic-sums-at-31-and-71) can have solutions even when none gives three powers. It also explains why a result excluding only $W\mid Y$ can settle a Beal subcase while leaving the classification of all triples unfinished.

## Notation that recurs

| Symbol or term | Meaning in these notes |
|---|---|
| $v_p(n)$ or order at $p$ | Exponent of $p$ in $n$. An order-three prime divides $n$ exactly three times. |
| Multiplicative order modulo $p$ | Least positive $d$ with $x^d\equiv1\pmod p$ for a unit $x$. This is a different use of “order”. |
| $p\mid c$, $p\nmid c$, $p^e\parallel c$ | Divisibility, nondivisibility and exact divisibility. |
| $\operatorname{rad}(n)$ | Product of the distinct primes dividing $n$. For $72=2^3 3^2$ this is $6$. |
| $\operatorname{sf}(n)$ | Squarefree part, the product of primes of odd valuation. For $72$ this is $2$. |
| Support, $S$-unit | The primes involved in a factorization. A rational $S$-unit has numerator and denominator supported on $S$. |
| $H$, $h$ | Usually the largest term and its natural logarithm in height estimates. Elsewhere $h$ may be a logarithmic height of an algebraic number. |
| $T_j(v)$ | Where used for towers, $T_0(v)=v$ and $T_{j+1}(v)=2^{T_j(v)}$. |
| Frey curve | An elliptic curve constructed from a proposed solution so that local properties of that solution restrict the curve. Some routes use higher-dimensional Jacobians instead. |
| Second case | A divisibility branch at the exponent prime. For $a^{11}+b^{11}=c^p$ the branch is $p\mid c$. Check which base each note designates. |
| Density one | The proportion of primes covered tends to one. The exceptional set can still be infinite. |
| Selmer bound | A descent may give an upper bound for the rank. Equality requires a matching lower bound or another argument. |
| Chabauty calculation | Constraints from global points and local logarithms restrict possible points. A finite residue check requires a lifting or exclusion argument to cover a whole disk. |

## How to read a result

- **Setting** fixes the quantified objects. **Additional condition** marks a restriction on the inputs or the test. **Input** identifies a theorem, table or earlier step invoked in the argument.
- **Claim** in the evidence list means that the record assigns the full stated result to that evidence under its hypotheses. **Support** can mean a single identity, a finite enumeration or a calculation inside the argument. Follow the links for the exact declaration or replay command.
- For a **refuted** entry the displayed proposition is the one that failed. For an **inconclusive** entry neither direction was decided by that test. In both cases, check whether the example satisfies the original equation or a relaxation.
- An implication about hypothetical primitive Beal solutions may now be vacuous. To find a contribution with a wider domain, look for a statement about another equation, a formal lemma or a limit of a particular method.

The summaries retain the compact notation of the records. A caret indicates an exponent and an underscore indicates a subscript. Follow the proof note for displayed formulas and local conventions.
