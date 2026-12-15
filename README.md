# Our attempt to prove Beal’s conjecture

**OpenAI proved Beal’s conjecture first. Our search ended without a proof.** This archive explains where we fell short and which results apply to other equations.

Beal’s conjecture says that if $A^r+B^s=C^u$ in positive integers and all three exponents are at least 3, then some prime divides all three bases. [OpenAI’s Lean proof](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md) passed [MIT’s independent checks](https://math.mit.edu/~drew/beal/index.html).

## How close did we get?

We tried to show that any counterexample would be small enough for an existing computer search to rule out. That required an upper bound on the largest of the three powers.

[Sikora’s search](https://arxiv.org/abs/2410.21552) reached $2^{80}$. Even on the cases covered by our [height estimate](proofs/AbcVanishing.md), our simplified upper bound of $2^{2^{2^{74}}}$ left an enormous range unchecked.

OpenAI’s paper brought the largest term below $2^{57}$ whenever at most one exponent equals 3. That put those cases inside the search range. We lacked the key inequality that combined information from different primes to get there.

The [full comparison](proofs/BealComparison.md) explains that inequality, the separate case of two cubes, and how the published Lean proof differs from the paper.

## What is still worth reading?

### A related equation with an unexpected solution

$$
44059^4 + 71 \cdot 1107503003^2 = 9810^5.
$$

The middle term is divisible by 71 exactly once. It therefore cannot be a perfect power, so this sum falls outside Beal’s theorem. Our [classification](proofs/QuarticRankThree.md) explains why this is the only solution to $V^4+71Y^2=Z^5$ in positive integers with $Z$ even and $V$ coprime to $71Y$.

### Bounds for sums with large power factors

Our [work on rational abc](research/CONTEXT.md#sums-with-large-power-factors) grew out of the search. It includes a way to combine five tests in one equation and a later estimate using OpenAI’s work. We have not established priority for these results.

## Explore the archive

- [Research map](research/ROUTES.md) and [technical notes by topic](research/HISTORY.md) explain what we tried and why particular approaches stopped.
- [Results by question](research/CLAIMS.md) gives the assumptions and limits of each argument. See also the [notation guide](research/NOTATION.md). “Open” describes a gap in an argument here. Beal’s conjecture is settled.
- The [prior work guide](research/PRIOR-ART.md) credits earlier results and identifies overlaps.
- The [verification guide](research/REPRODUCE.md) explains what Lean and the calculation scripts check.

[What we contributed](research/CONTEXT.md) · [Proof notes by topic](proofs/README.md) · [Results catalogue](Results.md) · [Theorem index](THEOREMS.md)
