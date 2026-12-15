# Clearing a polynomial in Witt ratios

[Research record](../research/results/abc.md#witt-ratio-polynomial-clearance) · [Lean proofs](../lean/WittTransport.lean) · [Application](AbcVanishing.md#transporting-the-two-stages-of-vanishing)

**Why clear the ratios?** In length one, multiplying a polynomial in $X_i/Z^{w_i}$ by a sufficiently high power of $Z$ clears its denominators. For longer Witt vectors each component has its own weight. Moreover, $Z$ may become invertible only after mapping to another ring. We construct the numerator in the original ring and prove that it works after any admissible map. The application must still check the weight bound for the particular polynomial it uses.

## Statement

Fix a prime $p$, a commutative ring $R$ of characteristic $p$, a coefficient map $a:A\to R$ from a commutative ring, a commutative target ring $S$, and length $m+1$. Write $[r]$ for the Teichmüller vector of $r$ in this note. The brackets in the application instead mean the zeroth component raised to $p^m$. All Witt equalities involving ratios below are at the given length.

Let $Z,X_i$ be Witt vectors over $R$, let $w_i,L$ be nonnegative integers and take a polynomial $F$ over $A$ in coordinates indexed by $(i,j)$ with $0\le j\le m$. Assume that each monomial with exponent vector $d$ in its support satisfies
$$
 \sum_{i,j} (w_i+m)p^j d_{ij}\le L.
$$
There exists $b\in R$ such that, for every map $f:R\to S$ and every choice of Witt vectors $Y_i$ over $S$ satisfying $f(Z)^{w_i}Y_i=f(X_i)$,
$$
 f(b) = f(Z_0)^L F_{fa}((Y_i)_j).
$$
Here $F_{fa}$ maps coefficients by $f\circ a$. This is `transport`. The numerator is chosen before the map and the ratios. Lean uses infinite Witt vectors and truncates the ratio equations. Every finite vector lifts by surjectivity of truncation.

For $S$ also of characteristic $p$, the same $b$ can be chosen so that $g(b)=t^Lf(b)$ whenever $g:R\to S$ agrees with $f$ on coefficients, $f(Z_0)$ is a unit, $g(Z)=[t]f(Z)$ and $g(X_i)=[t]^{w_i}f(X_i)$ as infinite vectors. The scale $t\in S$ need not be invertible. This is the equivariance statement `homogeneousTransport`.

## Proof

The first-coordinate kernel in length $m+1$ has each element killed by its $(m+1)$st power. Indeed a vector of constant coefficient zero is a Verschiebung. In characteristic $p$, the product of an $i$-fold and a $j$-fold Verschiebung is an $(i+j)$-fold Verschiebung, so the indicated power vanishes at this precision.

Apply the binomial theorem directly to $[Z_0]=Z+([Z_0]-Z)$. In the expansion of $[Z_0]^{w+m}$ every term with fewer than $w$ factors of $Z$ contains at least $m+1$ factors of the error and vanishes. Hence $Z^w$ divides $[Z_0]^{w+m}$ in the truncated Witt ring over $R$. Let $C$ be a quotient. When $f(Z)^w Y=f(X)$, we have
$$
 f(CX)=[f(Z_0)]^{w+m}Y .
$$
Multiplication by $[r]$ scales component $j$ by $r^{p^j}$. This follows from the ghost polynomials over rational polynomial coefficients, injection from integral polynomial coefficients, and surjective specialization. Thus $CX$ supplies the coordinate numerator with exponent $(w+m)p^j$. Multiply these numerators in each monomial and pad by the remaining nonnegative power of $Z_0$. Adding gives $b$.

If $f(Z_0)$ is a unit, the same divisibility for $w=1$ implies $f(Z)$ is a unit after truncation. Choose the ratios using $f$. They also solve the equations for $g$, by multiplication by $[t]^{w_i}$. Comparing both evaluations proves the scaling law.

## Scope and sources

In the [scaled vanishing argument](AbcVanishing.md), put $m=512$ and $L=l p^m$. Dividing the support inequality by $p^m$ recovers the clearing criterion (2). The proof above bypasses the truncated inverse series. The scaling identity is formalized as equality under base changes. The identification of homogeneous support in the specific polynomial ring, preservation of the lower cutoff in the source relation space and induction through the two vanishing stages are outside this module.

The application uses [Alpöge, Anonymous and Claude, project 11](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), especially module 51915, as described in the earlier note. These local lemmas use mathlib independently. The ghost argument follows the strategy in [Teichmuller.lean](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/RingTheory/WittVector/Teichmuller.lean). See also mathlib's [Verschiebung identities](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/RingTheory/WittVector/Identities.lean) and [truncation](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/RingTheory/WittVector/Truncated.lean). No priority claim is made. Run `lake build WittTransport`.
