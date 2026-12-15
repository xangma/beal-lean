# When one prime supplies all normalized lists

[Record](../research/results/binomial.md#full-phase-fibres-at-irrational-prime-degree) · [Checks](../scripts/verify_projected_phases.py) · [Contrasting equal-exponent case](EqualExponentPhases.md)

Let $V^k-\varepsilon N=\delta Z^m$ be a primitive positive equality in nonunit powers as in [the factor test](BinomialFactorOrders.md#statement-at-every-height). Take odd primes $k<m$, real $\alpha^k=\varepsilon N$, $\zeta$ primitive of order $k$, $F_i=V-\zeta^i\alpha$ and $K=\mathbb Q(\zeta,\alpha)$. Suppose $\alpha$ is irrational and $F_1/F_0$ is not an $m$th power in $K$. These are extra hypotheses.

Choose $x_i^m=F_i/F_0$ for $1\le i<k$, put $x_0=1$, and take $M=K(\xi)$ for a primitive $m$th root $\xi$, $L=M(x_1,\ldots,x_{k-1})$. Then
$$
 \operatorname{Gal}(L/M)\simeq\mathbb F_m^{k-1}
$$
by the independent multipliers $x_i\mapsto \xi^{b_i}x_i$. For **every** $q\mid N$, $q\ne m$, and **each** place of $M$ above $q$, the $m^{k-1}$ places of $L$ above it realize every exponent list $(0,a_1,\ldots,a_{k-1})$ exactly once, where $x_i\equiv\xi^{a_i}$. The corresponding statement for $q\mid V$, $q\ne m$, uses $\zeta^{li}x_{-i}$, $lm\equiv1\bmod k$. Thus the presence of many lists over the extension gives no count of distinct rational primes by this method.

## Proof

By the [simple module calculation](BinomialDifferenceUnits.md#when-the-two-classes-are-independent), the permutation module on the indices over $\mathbb F_m$ modulo constants injects into $K^\times/K^{\times m}$ by $e_i\mapsto[F_i]$. Indeed the product kills constants, the missing ratio makes the map nonzero, and the full affine group acts since $\alpha$ is irrational. The translation eigenlines other than the constants are distinct and the multipliers act transitively on them, proving simplicity after extension of scalars. The $k-1$ differences $e_i-e_0$ are a basis modulo constants since $m\nmid k$. Norms preserve independence on passing to $M$ since $[M:K]\mid m-1$. A proper subgroup of the independent multipliers would fix a nontrivial monomial with exponents modulo $m$, contradicting this independence. This proves the degree and rules out any nonzero invariant linear projection of the lists.

At $q\mid N$, $F_i/F_0$ reduces to one. The $m$ distinct roots of unity in the completion of $M$ lift separately to roots of every ratio by simple lifting. Thus the extension splits completely there. Independent multipliers move any one list to each other list uniquely. At $q\mid V$ the normalized powers $\zeta^i F_{-i}/F_0$ reduce to one and the same argument applies. Above infinity, whenever the [analytic branches near one](RequiredBinomialReductions.md#specialization-and-the-infinite-places) are used, the embeddings extending a fixed embedding of $M$ likewise run once through all lists.

For example, for **any** subset $S$ of lists, the average of its indicator above the fixed place is exactly $|S|/m^{k-1}$. In the contact argument, counting order $r$ on those lists at $q\mid N$ thus gives only the fraction $|S|/m^{k-1}$ of $r\,v_q(N)/k$ in the normalized norm estimate. This is the same fraction built into the leading degree cost in [the polynomial construction](RequiredBinomialReductions.md#contact-at-all-other-lists). Even a nonlinear label constant over all these lifts must be constant on the whole list space. This limitation concerns grouping the lifts by their lists alone. It does not exclude extra information correlating different places or other forms of height control.
