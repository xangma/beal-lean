# The median largest prime in a primitive three-power sum

Let $A^r+B^s=C^u=H$ be positive and primitive, with nonunit bases and each label independently 4 or an odd prime. Write $Q$ for the median of their largest prime divisors, $R=\operatorname{rad}(ABC)$, and $\log_j$ for the $j$-fold natural logarithm. The two terms supported on primes at most $Q$ are $D_i=U_i^{a_i}$, $i=1,2$. Write $N=V^m$ for the remaining term, $n_i=\omega(U_i)$ and $w=\min(n_1,n_2)$. Primitivity gives three disjoint nonempty supports, so $Q\ge3$, $P(V)>Q$ and $2w\le\pi(Q)$. $N$ can be either summand or the sum.

**Theorem.** With effective absolute constants, at every height

$$
 \log_2 H\le C_0 m^2 Q,\qquad
 \log_3 H\le 2w\log_2 Q+O(w+\log(2Q)).                         \tag{1}
$$

In particular two distinct bases have primes exceeding $c\,\log_3 H\,\log_4 H/\log_5 H$ for every $0<c<1$ beyond an effective height depending only on $c$. If $R\ge H^\gamma$ for any fixed $0<\gamma\le1$, the requested double-logarithmic rate **does** hold at every height, with $\log_2 H\ll\gamma^{-2}Q$. The unrestricted absolute bound $\log_2 H\ll Q$ remains open.

## What the two square-part estimates give

Write the signed equation as $V^m=\pm Ez^2\pm Fx^2$, with positive squarefree $E,F$ and $z$ from the smooth term having fewer primes. Every occupied valuation of that term is at least three, so $t=1+\omega(z)=1+w$. Only the primes of $z$ are inverted. Put $M=\max(E,F)$ and $\vartheta(Q)=\sum_{q\le Q}\log q$ over primes. The support of either squarefree coefficient omits the other term's entire support of at least $w$ primes. Thus $M\le M_t=e^{\vartheta(Q)}/(t-1)!$, and $\operatorname{rad}(z)\le e^{\vartheta(Q)}$. Substitution in the existing two inequalities gives

$$
 J_t=4^{48t}(40t)^{76t}M_t^{24}Q^4(\log Q)^{6t},\qquad m\le2J_t\log J_t,
$$
$$
 \log_2 H\le \log(2+\log(2M_t))+112m^3t\log(12t)+76m^2\vartheta(Q).
$$

Maximizing over $1\le t\le1+\lfloor\pi(Q)/2\rfloor$ gives a fully explicit envelope from these estimates alone. It gives $\log_2 H\ll m^3 Q$ and $\log_3 H\le(150+o(1))Q$. Indeed $\log((t-1)!)\ge t\log t-O(t)$, so $\log J_t\le24\vartheta(Q)+52t\log t+O(t(1+\log_2 Q)+\log Q)$. Here $\vartheta(Q)\le\pi(Q)\log Q$ and $t\log t\le(1/2+o(1))Q$. The errors here and below are effective, for example by the explicit upper bounds for $\pi(x)$ in Rosser–Schoenfeld. [Two-support inequalities](ExponentGap.md#using-the-primes-of-the-other-summands) · [Bérczes et al., Theorems 2.1(ii) and 2.2](https://arxiv.org/pdf/2310.09704#page=4) · [Rosser–Schoenfeld, Theorem 1 and Corollary 1](https://doi.org/10.1215/ijm/1255631807)

## An exponent bound using either smooth term

Fix $i$, and let $j$ be the other smooth index. Divide the multiplicities in $D_i$ by $m$ and write

$$
 D_i=W_i t_i^m,\qquad W_i=\prod_{\ell\mid U_i}\ell^{b_\ell},\qquad 0\le b_\ell<m.
$$

Then $\rho=D_i/N=(t_i/V)^m\prod\ell^{b_\ell}\ne1$. The rational $t_i/V$ is reduced, positive and different from 1. Its logarithmic height satisfies $h(t_i/V)=\log\max(t_i,V)\le (\log H)/m$. Let $d=1+n_i$, $\log^*x=\max(1,\log x)$ and

$$
 B_i=10^{6(d+2)}Q^2\prod_{\ell\mid U_i}\log^*\ell.
$$

We claim

$$
 m < B_i\log(2edm),\qquad m\le 2B_i\log(2ed B_i).                 \tag{2}
$$

If $D_j<\sqrt H$, the other two terms consist of $H$ and $H-D_j$. For the smaller of $\rho,\rho^{-1}$ the distance from 1 is $D_j/H<H^{-1/2}$. Apply the archimedean logarithmic-form bound to that ratio minus 1, with $d$ positive rational generators $t_i/V,\ell$ and exponents of absolute value at most $m$. Their logarithmic heights qualify as the $A_j$, since $h(\alpha)\ge\max(|\log\alpha|,\log 2)$ for every positive rational $\alpha\ne1$. The constant multiplying the product of heights and $\log(edm)$ is $3.15\,30^{d+4}(d+1)^{5.5}$. [Győry–Pink–Pintér, Lemma 4, p. 347](https://publi.math.unideb.hu/paper/980/download/10_5486_PMD_2004_3312.pdf#page=7)

If $D_j\ge\sqrt H$, it divides $D_i^2-N^2$ in every placement. Every $q\mid D_j$ is prime to $D_i N$, so $v_q(D_j)\le v_q(\rho^2-1)$. The $q$-adic bound applies to the same generators, none a root of unity, with exponents of absolute value at most $2m$. Over $\mathbb Q$ its constant is $(16e)^{2(d+1)}d^{5/2}\log(2d)\log 2\cdot q/(\log q)^2$, multiplying the product of heights and $\log(2m)$. Multiply by $\log q$ and sum over the actual primes of $D_j$, using $\sum q/\log q\le Q^2/\log2$. This includes $q=2$ and primes dividing $m$ or a companion label. [Győry–Pink–Pintér, Lemma 6, p. 348](https://publi.math.unideb.hu/paper/980/download/10_5486_PMD_2004_3312.pdf#page=8)

In both cases compare with $(\log H)/2$ and cancel $(\log H)/m$. Twice either constant, with the indicated prime sum in the finite case, is covered by the prefactor in $B_i$ (use $16e<44$ and $d+1\le2^d$). Zero exponents may be dropped. For the second inequality in (2) use $\log x\le x/2$ with $x=m/B_i$.

**The two prescribed smooth powers.** Each also gives the representation $D_i=(U_i^{\lfloor a_i/m\rfloor})^m U_i^{a_i\bmod m}$. Thus (2) holds with $d=2$ and $B'_i=10^{24}Q^2\log^* U_i$. Both choices $i=1,2$ apply to the same equality. One may use the smaller of these and the support bounds, or count only the nonzero remainders in (2). For example, when a smooth base is squarefree, $\log U_i\le\vartheta(Q)$ yields $m\ll Q^3\log(2Q)$ and (1) gives $\log_2 H\ll Q^7\log^2(2Q)$, independently of its label. In general both base heights can enter this two-generator comparison. If $m$ is prime and $m\nmid a_1a_2$, every tuple of remainders $b_\ell$ on both disjoint supports occurs among pairs of exact powers. Choose $v_\ell(U_i)\equiv a_i^{-1}b_\ell\pmod m$ positive and arbitrarily large. This establishes the limitation of using the label congruences alone. It supplies no third power or additive equality.

## Recovering the height in every placement

The positive term $D_j$ equals a signed binomial $\pm V^m\pm W_i t_i^m$. Its prime divisors avoid both coefficients, $\gcd(t_i,V)=1$, and $m\ge3$. The binary form has simple roots, and Proposition 3 of Bugeaud–Győry allows arbitrary nonzero signed coefficients, including when the form is reducible or $t_i=1$. With $P_j=\max(3,P(U_j))$, $A_i=\max(3,W_i)$, it bounds $\log\log\max(N,D_i)$. Since $H\le2\max(N,D_i)$, it gives

$$
 \log_2 H < \log2+c_7m\{n_j\log(m n_j)+m\log P_j+n_j\log\log P_j+\log A_i\},       \tag{3}
$$

where $c_7$ is an effectively computable absolute constant. Using $\log A_i\le\log3+(m-1)\vartheta(Q)$, $n_j\le\pi(Q)$ and $\pi(Q)\log Q<2Q$ gives the first inequality of (1), for example with $C_0=1+10\max(1,c_7)$. The estimate holds for either $W_i$, including the alternative $U_i^{a_i\bmod m}$ above. It also gives $\log_2 H\ll Q$ whenever $m^2(n_i+1)+m n_j\le Q/\log(2Q)$ in either ordering, using $\log W_i\le (m-1)n_i\log Q$ for the primewise remainders. This last condition allows growing $m$ and growing supports. [Bugeaud–Győry, *On binomial Thue–Mahler equations*, Proposition 3](https://irma.math.unistra.fr/~bugeaud/travaux/BuKa1.pdf#page=4)

For an envelope involving only $Q$, set $d_0=1+\lfloor\pi(Q)/2\rfloor$ and $B_0=10^{6(d_0+2)}Q^2(\log Q)^{d_0-1}$. Equations (2) and (3) give $\log_2 H\le4 C_0 Q B_0^2\log^2(2e d_0 B_0)$. Keeping the smaller actual support in (2) instead gives $\log m\le w\log_2 Q+O(w+\log(2Q))$ by the displayed formula for $B_i$. Taking a logarithm of the first bound in (1) proves its second bound. If $w$ is bounded, (2) also gives $m\ll_w Q^2(\log Q)^{w+1}$ and hence $\log_2 H\ll_w Q^5(\log Q)^{2w+2}$. In particular

$$
 \log_3 H\le(1+o(1))\,Q\log_2 Q/\log Q .                          \tag{4}
$$

For the inverse inequality put $L=\log_3 H$ and $g(x)=x\log_2 x/\log x$. At large $x$, $g(x)$ increases and $g(x)/x$ decreases. For fixed $0<c<1$ and large $L$, $v=cL\log L/\log_2 L\ge L$, so $g(v)\le cL$. If $Q\le v$, (4) with effective coefficient strictly less than $1/c$ contradicts $L\le(1+o(1))g(Q)$. The explicit fixed-$Q$ bounds dispose of the finite initial range of $Q$. This proves the two-prime assertion. The moving-support argument for (1)–(4) uses only one true power $N$ and two coprime smooth terms, apart from the separately stated two-generator refinement.

## A linear bound at positive radical exponent

Disjointness of the two smooth supports gives $R\le e^{\vartheta(Q)}\operatorname{rad}(V)\le e^{\vartheta(Q)} H^{1/m}$. If $R\ge H^\gamma$ and $m\ge2/\gamma$, then $\log H\le 2\vartheta(Q)/\gamma$. For $m<2/\gamma$, (1) gives $\log_2 H\le4C_0\gamma^{-2}Q$. Together they give an effective absolute $C$ with $\log_2 H\le C\gamma^{-2}Q$. In particular the whole conclusion applies for each fixed $\gamma>0$ below $103/156$ as well. Whenever $\gamma>1/3$, already $\log H\le\vartheta(Q)/(\gamma-1/3)$. On the old exception $\gamma=103/156$ this gives $\log H\le (52/17)\vartheta(Q)$, and the earlier individual-base estimates also apply. For three genuine powers $R\le ABC\le H^{1/r+1/s+1/u}\le H$, so one may insert the actual $\gamma=\log R/\log H$. [Earlier radical-exception theorem](PerfectPowerGap.md#prime-growth-in-each-base-on-the-radical-exceptions)

**Remaining range.** Along any putative sequence with $\log_2 H/Q\to\infty$, (1) and the fixed-$Q$ estimate force $m,Q\to\infty$. The positive-radical-exponent result forces $\log R/\log H\to0$. In the other direction, Pasten’s Theorem 1.4(2) gives $\log_2 H\le\log Q+O(\sqrt{(\log R)\log_2 R})$, since the *least* largest base prime is at most $Q$. His bounds are effective as explained immediately after Corollary 1.5. Thus $(\log R)\log_2 R/Q^2\to\infty$ along that sequence. This also forces $\log\operatorname{rad}(V)/Q\to\infty$, since $\log R\le\vartheta(Q)+\log\operatorname{rad}(V)$ and $Q\to\infty$. In (3) the term $m^2\log P_j$ persists even when $W_i=1$. In (2) the smaller support can still contain up to $\pi(Q)/2$ primes. For instance, at the level of those two bounds any $Q\le m\le2Q$ satisfies their exponent ceiling, while $m^2\log P_j$ alone is at least $Q^2\log3$ in both orderings. These are estimates on parameters, without a construction of a sum. The equality would need additional control in this simultaneous range to give $\log_2 H\ll Q$ by these estimates. [Pasten, Theorem 1.4(2)](https://arxiv.org/pdf/2312.03566#page=2)

For comparison, Bugeaud's Theorem 1.1 applies to $|x-V^m|$ taking a smooth term $x$ on the opposite side of the original equality from $N$. This difference is the other smooth term and $\max(x,N)=H$. Take the prime set of $x$ itself. Enlarging it to every prime $\le Q$ could introduce a prime of $V$, contrary to the coprimality hypothesis. Choosing $x$ on the same side gives a sum instead. The theorem's large-height prime-factor lower bound has order $\log_3 H\,\log_4 H/\log_5 H$ with a multiplier depending on that chosen set. The uniform multiplier here follows by tracking both actual supports in (2) and (3). [Bugeaud, Theorem 1.1 and proof](https://arxiv.org/pdf/2604.27490#page=2)

The analytic estimates and theorems above have written proofs. The [exact arithmetic replay](../scripts/verify_median_base_prime.py) checks the signed binomials, rational heights before taking logarithms, real errors, finite divisibilities and label-remainder diagnostic. Its examples concern the normalizations and do not assert the existence of three-power equalities.
