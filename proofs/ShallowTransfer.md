# When can the shallow congruence be applied?

[Research record](../research/results/lattices.md#transfer-to-the-shallow-integral-root-congruence) · [Lean theorem being tested](../lean/ShallowRatio.lean)

## Exact criterion

Let $T_1+T_2=T_3$ be a primitive positive equality in three nonunit powers with independent reduced labels (4 or an odd prime). This includes a hypothetical counterexample of least height across all signatures. Put
$$
 M_i=\gcd_{\ell\mid T_i} v_\ell(T_i)
$$
over **all** prime divisors, including 2 and 3. By unique factorization $T_i$ is a $d$th power exactly when $d\mid M_i$. Thus the available reduced labels are precisely the odd prime divisors of $M_i$ and also 4 if $4\mid M_i$.

There is a presentation meeting the hypotheses of
`Beal.ShallowRatio.primitive_shallow_ratio` **if and only if** some permutation $(i,j,h)$ and odd primes $k<m$ satisfy
$$
 \boxed{M_i=k,\qquad k\mid M_j,\qquad m\mid M_h,\qquad v_m(T_i)=k.}
$$

Indeed, set $T_i=V^k$, $T_j=U^a$, $T_h=Z^m$. Integrality of $\alpha$ with $\alpha^k=\varepsilon T_j$ is equivalent to $k\mid M_j$ since $k$ is odd. The condition $m\parallel V$ means $v_m(T_i)=k$. Hence $k\mid M_i\mid k$, forcing **exactly** $M_i=k$. Conversely the displayed conditions give these roots and depth. Keep any admissible label $a$ on $T_j$ and take $\alpha=\varepsilon T_j^{1/k}$. In $T_i-\varepsilon T_j=\delta T_h$ the signs $(\varepsilon,\delta)$ are $(+,+),(+,-),(-,+)$ when the largest term is respectively $T_i,T_j,T_h$. Primitivity and addition give pairwise coprimality, hence $\gcd(V,U)=1$. Relabelling preserves height.

Thus even a repeated odd label can fail if neither term has maximal exponent exactly that prime, the third term has no larger odd prime label, or every eligible root misses depth one. Sharing only 4 does not suffice. For maximal exponents themselves reduced, the only eligible multiset is $(k,k,m)$ with odd primes $k<m$, and one of the two $k$th roots must have depth one at $m$. In particular three distinct prime maximal exponents are outside. Distinct *displayed* labels alone do not decide this when extra powers are present.

## Uniform modular obstruction

For every $N\ge2$, every ordered triple of distinct odd primes $(p,q,r)$ and every bound $D\ge1$, there are pairwise coprime positive bases $A,B,C>D$ with
$$
 A^p+B^q\equiv C^r\pmod N,\qquad C^r>A^p+B^q,
 \qquad (M_1,M_2,M_3)=(p,q,r)
$$
for these three terms. No label prime divides any base exactly once.

**Construction.** Put $L=Npqr$. Choose a prime $d>D$ not dividing $L$ and set $A=L^2d$. For any $P>1$ choose a prime $e\nmid P$. The Chinese remainder theorem gives arbitrarily large positive $W$ satisfying
$$
 W\equiv1\pmod P,\qquad W\equiv e\pmod{e^2}.
$$
Choose $B>D$ this way with $P=A$, then $C>D$ with $P=AB$, taking $C$ large enough for the strict inequality. The first congruence gives pairwise coprimality and the base residues $(0,1,1)$ modulo $N$. The second gives a prime of valuation one on each new base, as $d$ does on $A$. Consequently each base has multiplicity gcd one, giving precisely the asserted maximal exponents after powering. Every label prime has depth at least two on $A$ and zero on $B,C$, even if it divides $N$.

There is no shared odd label, and independently no required depth in any ordering. The construction also works verbatim for repeated odd primes. Since each maximal exponent is prime, its only reduced label is that prime and its positive root is the constructed base. Thus even prescribing $(k,k,m)$ with $k<m$ cannot force the depth by these tests. [Finite replay](../scripts/verify_shallow_transfer.py)

## Scope of the obstruction

Take the lcm to handle any finite list of moduli fixed before choosing the bases. The quantifiers are $\forall N\,\exists(A,B,C)$, with a nonzero defect. A single triple passing **all** moduli would give equality. Even testing modulo the actual largest term suffices when both summands are smaller, by the size of the defect.

The [full summand controls](../proofs/SharedWholeTerms.md#what-simultaneous-congruences-allow) impose stronger moving moduli for special composite multiplicities. The [fixed squarefree part controls](../proofs/WholeBaseLogarithms.md#an-exact-fixed-squarefree-part-control) preserve order obstructions at specified places. Here the labels are arbitrary odd primes and are the exact maximal exponents. Neither moving summand moduli nor a fixed squarefree part is asserted.

These examples have no claim to least height. To apply the shallow theorem universally one would still need a global proof from exact addition and possibly minimality that some ordered triple meets **all four** conditions above, or a separate treatment of the complement. Even on that triple the [shallow result](../research/results/binomial.md#shallow-congruence-for-an-integral-binomial-root) is only necessary. Existence in its surviving residue class remains open.
