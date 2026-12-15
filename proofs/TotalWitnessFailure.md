# Bounding two exponents after failure at every label

Let $X+Y=H$ be a primitive positive equality of three nonunit powers, with actual reduced labels $4$ or odd primes on each whole term. Put $T=XYH$, $D=\operatorname{sf}(T)$, $d=D_{\mathrm{odd}}$ for the odd part of $D$, and $P=P(D)$ for the largest prime divisor of $D$ (with $P(1)=1$). Set $b=\max\{163,P\}$, $M_D=256d^2$, and
$$
 h_D=1+4(8d-3)\prod_{\substack{\ell\mid d\\\ell\ {\rm prime}}}(\ell+1)=\dim S_2(\Gamma_0(M_D)),
 \qquad
 B(D)=\max\{163,(4P)^{h_D}\}.
$$

**Theorem.** At every height and across all reduced presentations (allowing shared labels and relabelling), either some actual prime label $p\ge5$ has an odd prime $\ell\ne p$ dividing $T$ (necessarily on a companion, with $\ell=3$ allowed) such that $p\nmid v_\ell(T)$, or two distinct whole terms admit actual reduced labels at most $B(D)$—never both $4$. Under total witness failure, every shared prime label $p\ge5$ satisfies $p\le B(D)$, the even term admits only labels $3$ or $4$ whenever no prime label at least five is shared, and at each fixed $D$ only finitely many primitive heights can occur. [Research record](../research/results/witness.md#two-bounded-exponents-after-total-witness-failure)

## Genus bound and impossible squarefree parts

At $256=2^8$, the modular curve $X_0(256)$ has index $384$, cusp count $24$, and no elliptic points ($\nu_2(256)=\nu_3(256)=0$ since $4\mid256$). Multiplicativity of $\nu_2$ and $\nu_3$ keeps both zero at $M_D=256d^2$ for every odd squarefree $d$. Each prime-square factor $\ell^2$ ($\ell\mid d$) multiplies the index by $\ell(\ell+1)$ and the cusp count by $1+\varphi(\ell)+1=\ell+1$. The genus formula gives
$$
 \dim S_2(\Gamma_0(M_D))=1+\left(\frac{384d}{12}-\frac{24}{2}\right)\prod_{\ell\mid d}(\ell+1)=1+4(8d-3)\prod_{\ell\mid d}(\ell+1)=h_D.
$$
In particular $h_D\ge 21$ for all $d\ge1$, and $h_D$ dominates the disjoint-case genus $g=1+4(d-1)\prod_{\ell\mid d}(\ell+1)=\dim S_2(\Gamma_0(32d^2))$ term by term. [Genus checks](../lean/TotalWitnessFailure.lean)

If $D\in\{1,2\}$, then $d=1$ and every odd prime dividing $XYH$ occurs to even multiplicity. Primitivity forces both odd terms to be whole squares, contradicting total witness failure by the all-height two-odd-square theorem. Hence total failure requires $d\ge3$, so $P\ge3$ is an odd prime dividing $d$ and at least one odd term is nonsquare. [Two odd squares](OddSquareWitnesses.md) · [Odd square criterion](../lean/TotalWitnessFailure.lean)

When no prime $p\ge5$ labels two distinct whole terms, the disjoint-exponent theorem bounds the even label by $3$ or $4$ and bounds every label of any nonsquare odd term by $M(D)=\max\{163,(4P)^g\}\le B(D)$. [Disjoint case](DisjointWitnessFailure.md)

## Shared prime exponent with an odd third term

Suppose total witness failure holds and some prime $p\ge5$ labels two distinct whole terms. Write the third term as $W^s=a^p-b^p>0$, where $a>b$ are coprime signed integers with $|a|,|b|>1$ (taking the negative of one root for shared summands, and their positive difference for a shared height and summand) and $s$ is an actual reduced label ($4$ or an odd prime) on $W^s$. [Cyclotomic setup](SharedPrimeGauss.md#an-odd-multiplicity-prime-on-the-third-term)

Suppose $W$ is odd. Total witness failure at $p$ forces $p\mid v_\ell(W^s)$ for every odd prime $\ell\ne p$ dividing $W^s$. If $p\nmid W$, or even if $p\mid v_p(W^s)$, prime factorization shows that $W^s=W_0^p$ is a whole $p$th power for a positive integer $W_0>1$. Then $a^p-b^p=W_0^p$ with nonzero integers $a,b,W_0$ and $p\ge5$, contradicting Fermat’s Last Theorem. Therefore $p\mid W$ (with $p\nmid v_p(W^s)$). By the shared-prime cyclotomic theorem for odd $W$, either some prime $\ell\mid\operatorname{sf}(W^s)\mid D$ divides $\Phi_p(a,b)$ to odd multiplicity with $2p+1\le\ell\le P$, or $p\nmid W$. Since $p\mid W$, the first alternative holds, so
$$
 p\le\left\lfloor\frac{P-1}{2}\right\rfloor\le\max\{163,(4P)^{h_D}\}=B(D).
$$
This bounds **both** shared terms at once. [Odd-companion characteristic](../lean/TotalWitnessFailure.lean) · [Signed FLT and the cofactor implication in Lean](../lean/DisjointWitnessFailure.lean) · [Wiles](https://doi.org/10.2307/2118559)

## Shared prime exponent with an even third term

Now suppose $W^s=E$ is even, so both shared terms are odd. Total witness failure excludes two odd squares by the two-odd-square theorem, so at least one of the two shared odd terms, call it $U$, is nonsquare. Hence $U$ has an odd prime divisor $t\mid\operatorname{sf}(U)\mid d$ with $t\le P\le b$ and $p\mid v_t(U)$. [Nonsquare input prime](../lean/TotalWitnessFailure.lean)

If $p\le b=\max\{163,P\}$, then $p\le B(D)$ since $P\le(4P)^{h_D}$. Otherwise $p>b=\max\{163,P\}$. Apply the square-target level-lowering criterion with designated input $U$, shared companion input $V$ (here $V$ is a whole $p$th power, so its $p$-free coefficient is $B=1$ and $p\mid g_j$ holds), and square side $S=E=Cz^2$ ($C=\operatorname{sf}(E)$). Mazur’s theorem gives irreducibility for $p>163$, and the minimal level divides $2^\nu C_{\mathrm{odd}}^2\mid 256d^2=M_D$ ($\nu\in\{5,8\}$). Because every prime factor $\ell\mid d$ satisfies $\ell\le P<p$ and $p>2$, we have $p\nmid\varphi(M_D)$, so the lowered weight-two newform $f\in S_2(\Gamma_0(M_D))$ has trivial character. Since $t\mid U$ is an odd prime distinct from $p$ with $p\mid v_t(U)$ and $t\nmid E$, the prime $t$ is removed from the actual level. Tate uniformization and Deligne’s bound give a nonzero rational integer norm divisible by $p$, whence
$$
 p\le(t+1+2\sqrt t)^{[\mathbb Q(a_t(f)):\mathbb Q]}\le(4t)^{h_D}\le(4P)^{h_D}\le B(D).
$$
This again bounds both shared terms simultaneously and ensures $B(D)\le K(D)=\max\{b,(1+b)^{2h_D}\}$. [Level and removed-prime bound](SquareTargetLevels.md#a-bounded-label-from-a-removed-prime) · [Totient and bound lemmas](../lean/TotalWitnessFailure.lean)

## Fixed-$D$ finiteness and remaining gaps

In every total-failure case, two distinct whole terms admit reduced labels $(r_1,r_2)$ at most $B(D)$ that are never $(4,4)$:
- In the disjoint case, the even term has label $r_1\in\{3,4\}$ and a nonsquare odd term has odd prime label $r_2\ge3$ at most $M(D)\le B(D)$.
- In the shared case, both bounded labels equal the shared odd prime $p\ge5$ at most $B(D)$.

Fix the squarefree parts $d_i=\operatorname{sf}(T_i)$ of the three terms. For each of the two bounded terms take $k_i=r_i$ if its label is odd, and take $k_i=2$ if its label is $4$. Then $T_i=(d_i u_i^2)^{k_i}$ for $i=1,2$, with $d_i=1$ in the fourth-power case. The remaining term has the form $T_3=d_3 z^2$. After the appropriate signs are assigned, the exponents on the coordinates are $(2k_1,2k_2,2)$. Their reciprocal sum is at most $1/4+1/6+1/2=11/12<1$. The coordinates divide their respective original terms and are pairwise coprime. Since $d_1d_2d_3=D$, each fixed $D$ gives finitely many choices of coefficients, signs and bounded indices. Darmon–Granville’s Theorem 2 gives finitely many proper triples for each choice and hence finitely many heights. [Fixed-signature projection](ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) · [Reciprocal sum check](../lean/TotalWitnessFailure.lean) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

This closes the disjunction at every height with a single computable bound $B(D)$, without providing an effective height cutoff or excluding isolated equalities at fixed $D$, without bounding $D$, and without forcing an actual forbidden divisor on the complementary retained-prime branch.
