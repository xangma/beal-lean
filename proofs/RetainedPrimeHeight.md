# Height with bounded retained primes

Let $T_1+T_2=T_3=H$ be a primitive positive sum of three nonunit powers. Fix **any** actual prime label $p\ge5$ on a term and an integer $L\ge2$. Assume that every odd companion prime $t\ne p$ with $p\nmid v_t(T_1T_2T_3)$ is at most $L$. Put $S=\{p\}\cup\{t\le L:t\text{ prime}\}$, so $2\in S$. No condition is imposed on $D=\operatorname{sf}(T_1T_2T_3)$. [Open question](../research/results/support.md#effective-height-with-bounded-retained-primes)

## The primitive coordinates

Write $T_i=c_i x_i^p$ with $c_i>0$ $p$th-power-free and $x_i>0$. The designated coefficient is one. Each prime of $S$ has at most $2p-1$ assignments to the other two coefficients, since its nonzero residue depth can occur on only one term. Outside $S$ all residues vanish. At 2 and $p$ take the actual depths modulo $p$, including zero. All $c_i$ are bounded by $A_0=(\prod_{t\in S}t)^{p-1}$. The three $x_i$ are pairwise coprime. They give a proper solution of a signed equation with fixed coefficients and signature $(p,p,p)$. Since $3/p<1$, there are finitely many such solutions for each $p,L$, already without imposing the two companion labels. Each solution fixes the term magnitudes. This application of Darmon–Granville is ineffective in height. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

In the chart with denominator $x_k$, both rational coordinates $x_i/x_k$ for $i\ne k$ have reduced denominator exactly $x_k$. For $t\notin S$ dividing $T_k$, its depth in **both** denominators is $v_t(T_k)/p$. To check invariance, write $c_i' y_i^p=\lambda c_i x_i^p$ for the same three ordered terms up to common scaling, with all $c_i'$ rational $S$-units. Then $p(v_t(y_i)-v_t(x_i))=v_t(\lambda)$ for every $i$ at each $t\notin S$. Taking ratios cancels the shift. Thus some chart is integral outside a given finite $S'\supseteq S$ exactly when one entire original term is supported in $S'$. Unit coordinates are allowed and give such a chart immediately.

For **any** actual reduced label $r_i$ (4 or an odd prime), write $T_i=b_i^{r_i}$. At $t\notin S$ we have
$$
   p\,v_t(x_i)=r_i\,v_t(b_i),\qquad
   \operatorname{lcm}(p,r_i)\mid v_t(T_i).
$$
When $r_i\ne p$ (including $r_i=4$), the two labels are coprime. In that case $v_t(x_i)=r_i h_t$ and $v_t(b_i)=p h_t$ for the same nonnegative integer $h_t$. If $r_i=p$, then $x_i=b_i$ and $c_i=1$. A prime in the base of a companion with a different label can therefore enter the denominator to a multiple of that label. Taking its true integer root does not clear this prime.

## An effective bound in terms of one denominator

Let $Q_i$ be the largest prime outside $S$ dividing $T_i$, taking $Q_i=1$ for empty outside support. Put $Q=\min_i Q_i$, $K=\max\{p,L,Q\}$ and $J=\max\{Q,p(L+\log p)\}$. All logarithms are natural. There is an **effective absolute** constant $C$ such that
$$
                         \log\log H < C p J.                         \tag{1}
$$
In particular, if $\log\log H\ge Cp^2(L+\log p)$, **each** term has a prime outside $S$ greater than $(\log\log H)/(Cp)$. The three primes are distinct by primitivity. Their full multiplicities on their respective terms are divisible by $\operatorname{lcm}(p,r_i)$ for every actual reduced label $r_i$ there. [Quantitative record](../research/results/support.md#prime-size-in-each-term-with-bounded-retained-primes)

Choose $k$ attaining $Q$. If $T_k=H$, take $T_k=c_i x_i^p+c_j x_j^p$. If $T_k$ is either summand, use the height as the positive input and subtract the other summand. In either case take as value primes **only the actual prime divisors of $T_k$**. They are at most $K$ and avoid both nonzero signed coefficients by primitivity. There is at least one value prime since $T_k>1$. The inputs $x_i,x_j$ are coprime and may equal one. The binomial has $p$ simple roots in characteristic zero, and Proposition 3 of Bugeaud–Győry allows reducible forms, both signs and arbitrary nonnegative exponents on the value primes. In particular a shared label or a characteristic dividing a term causes no exception. [Bugeaud–Győry, Proposition 3, p. 4](https://irma.math.unistra.fr/~bugeaud/travaux/BuKa1.pdf#page=4)

Let $c_7$ be the effective absolute constant there. Since $H\le2\max(T_i,T_j)$, their bound gives
$$
 \log\log H < \log 2+c_7p\{\pi(K)\log(p\pi(K))+p\log K+
                      \pi(K)\log\log K+\log A_0\}.                 \tag{2}
$$
Indeed the actual number of value primes is at most $\pi(K)$, and the largest prime parameter (at least 3 in the proposition) is at most $K$. By $\pi(x)\log x<2x$ for $x\ge2$, the two terms with factor $\pi(K)$ sum to less than $6K$. Also $p\log K=p\log p+p\log(K/p)\le p\log p+K$ and $\log A_0\le (p-1)(2L+\log p)$, counting the exceptional prime $p$ separately. Since $K\le J$, the braces are at most $10J$. This gives (1) with $C=1+10c_7$. One may replace $c_7$ by any effective integer upper bound. At the indicated height, (1) forces $J=Q>p(L+\log p)$. The height inequality itself uses the bounded coefficients and exact addition. The two further whole powers specify the multiplicities on the primes it locates. [Rosser–Schoenfeld, Theorem 1 and Corollary 1](https://doi.org/10.1215/ijm/1255631807)

For example, a $p,L$-only cutoff follows if **one** companion with an actual label $r_i\ne p$ has $p$th-power-free base outside $S$. Every $v_t(b_i)<p$ there, hence every such depth is zero. This includes fourth-power companions under the same base condition. There is also a test independent of the chosen presentation. Write a companion as $u^g$ at its maximal exponent $g$. If $p\nmid g$ and $u$ is $p$th-power-free, every prime of the term belongs to $S$, since an outside prime would have $p\mid g v_t(u)$ and hence $v_t(u)\ge p$. In particular one nonshared companion with equal prime multiplicities (including any prime-power term lacking label $p$) suffices, however large those multiplicities are. In either case use (2) with $K=\max(p,L)$.

More generally if $Q\le Q_0$ for a given integer $Q_0$, one may compute an integer $c>3C$ and return $2^{\,2^{c p\max(Q_0,p(L+p))}}$. Conversely an effective height bound implies $Q\le H\le F(p,L)$. Thus bounding the least of the three largest outside primes is equivalent in effectivity to the full question. A maximal root whose prime multiplicities have gcd one can still have individual depths divisible by $p$ on large primes. [Formal depth and scaling identities](../lean/RetainedPrimeHeight.lean)

At $L=2$ the allowed set is $\{2,p\}$. Failure here is at the designated label alone. For example, if neither companion shares $p$, both companion coefficients exceed one, so one is $2^\rho$ and the other $p^\tau$, $1\le\rho,\tau<p$. Put the companion carrying $p^\tau$ on the right. Its full depth at $p$ is at least three by its true exponent. Modulo $p^2$ the two units on the other side show that $2^\rho$ is a $p$th power, signs included. Hence $(2^{p-1})^\rho\equiv1\bmod p^2$. Since $2^{p-1}\equiv1\bmod p$ and $p\nmid\rho$, this forces $2^{p-1}\equiv1\bmod p^2$. This existing restriction leaves the outside coordinates undetermined. The fixed-$D$ bound under failure at every label has different hypotheses. [Single-label normalization](DiagonalFreyPrime.md#signed-normalization-and-reciprocity) · [All-label failure](AllThreeTotalFailure.md)

## Three large denominators in one congruence control

For every prime $p\ge5$, integer modulus $m\ge1$ and cutoff $B\ge p$, one can realize all of the following on **one** positive, pairwise coprime triple. Its three maximal power exponents are distinct primes $p,r,s$, with $r,s$ independently selectable outside a finite set depending on $p,m$. The $p$th-power-free coefficients are $(1,8,9)$, so 3 is the only retained prime at $p$. Every chart denominator contains its own prime $q_i>B$. The defect vanishes modulo $m$, and at each $q_i$ and at 2 and 3 it vanishes to at least one digit beyond the full multiplicity on the occupied term. The defect is nonzero as an integer. [Control record](../research/results/support.md#three-large-denominators-with-bounded-retained-primes)

Take $m_0=\operatorname{lcm}(p^2,m_{\rm prime\ to\ }6)$, where the second argument is the largest divisor of $m$ coprime to six. Set $d_0=\operatorname{lcm}(p,\varphi(m_0))$. Choose any distinct odd primes $r,s$ prime to $d_0$, and positive integers $h,j$ with $rh\equiv sj\equiv1\bmod d_0$. Put $I=8^{rh}$ and $J=9^{sj}$. Use the three whole powers
$$
              T_1=a^p,\qquad T_2=(8^h b^p)^r,\qquad T_3=(9^j c^p)^s .
$$
Choose distinct primes $q_i>\max(B,r,s)$ prime to $6m$ with $\gcd(prs,q_i(q_i-1))=1$. Dirichlet's theorem gives infinitely many in the class $-1\bmod 2prs$.

Modulo $m_0$ prescribe $a=b=c=1$. The required equality reduces to $1+8=9$. At $2^{\max(v_2(m),3rh+1)}$ and $3^{\max(v_3(m),2sj+1)}$ prescribe $b=c=1$ and take $a^p=J-I$. This is a unit at both primes, and $p$-powering permutes their unit groups. At each $q_i$ use the following residues. Each indicated root exists on units because its exponent is coprime to the unit group order.

| Modulus | Prescribed residues | Remaining unit equation |
| --- | --- | --- |
| $q_1^{p+1}$ | $a=q_1,\ b=1$ | $c^{ps}=(q_1^p+I)/J$ |
| $q_2^{pr+1}$ | $b=q_2,\ c=1$ | $a^p=J-I q_2^{pr}$ |
| $q_3^{ps+1}$ | $c=q_3,\ b=1$ | $a^p=J q_3^{ps}-I$ |

Apply the Chinese remainder theorem. Choose positive representatives successively, making each later one $1$ modulo all prime factors of the earlier ones outside these moduli. Inside the moduli only the prescribed owner is a nonunit. This gives pairwise coprimality, including at 2 and 3. Increasing $c$ in its progression gives $T_3>T_1+T_2$. The depths at the three $q_i$ are exactly $p,pr,ps$. At 2 the depth of $T_2$ is $3rh$ and at 3 that of $T_3$ is $2sj$. The equalities $\gcd(3rh,pr)=r$ and $\gcd(2sj,ps)=s$ certify the asserted maximal exponents. Since $rh\equiv sj\equiv1\bmod p$, reducing all prime depths modulo $p$ gives exactly $(1,8,9)$. The three genuine global powers, their coefficient support and these simultaneous local tests thus allow arbitrarily large primes in every denominator. Exact global addition on these same coordinates is the missing hypothesis in the control. Whether it forces a computable bound on $Q$ remains open. [Arithmetic replay](../scripts/verify_retained_prime_charts.py)
