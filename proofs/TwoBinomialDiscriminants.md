# Distinct reductions on both terms and the primes left in the unit equation

[Record](../research/results/binomial.md#two-discriminants-and-partial-coincidences) · [Split case](SplitBinomialChords.md) · [Checks](../scripts/verify_binomial_chords.py)

## One extraction gives two discriminants

Use a primitive positive equality in nonunit powers $N=U^a,V^k,Z^m$ in any placement,
$$
 V^k-\varepsilon N=\delta Z^m,\qquad H=\max(N,V^k,Z^m).
$$
Here $k$ is four or an odd prime, $m>k+1$ prime and $a>2$. Take $\alpha^k=\varepsilon N$, $\zeta$ primitive of order $k$, $K=\mathbb Q(\zeta,\alpha)$. Assume
$$
 V-\zeta^i\alpha=\beta_i^m,\qquad \beta_i\in K,\quad 0\le i<k.
$$
This is the extra hypothesis. The [specified ratio root](GlobalRootHeight.md#the-conjugate-edges) suffices. There is no restriction on the radicand and no table of exponents. Apply everything below separately to the two rows, with $lm\equiv1\bmod k$.

| $P$ | $Q$ | $c_i$ | $L=|Q|^k$ |
|---|---|---|---|
| $V$ | $\alpha$ | $\beta_i$ | $N$ |
| $-\alpha$ | $-V$ | $\zeta^{li}\beta_{-i}$ | $V^k$ |

Indeed $c_i^m=P-Q\zeta^i$. Write $b=\binom k2$. For each $q\mid L$ let $a_q$ count unordered pairs with equal reductions of $c_i$ at a place over $q$. The count is independent of that place. The Galois action on the $\beta_i$ permutes them because $K$ has no nontrivial $m$th root of unity (the degree after adjoining $\zeta_m$ to $\mathbb Q(\zeta)$ is $m-1>k$). On the second row it permutes the entries up to a common root of unity. All the $c_i$ are integral. Define
$$
 G_L=\prod_{a_q=0} q^{v_q(L)},\qquad
 R_L=\prod_{0<a_q<b}q,\qquad
 W=\prod_{q\mid N,\ k\nmid v_q(N)}q.
$$
The first product counts full powers with all reductions distinct. The second counts just the primes with some but not all pairs equal. Empty products are one.

**Theorem.** With $Y=\log\max(V,|\alpha|)$, $T=(Y+\log2)/m$ and $C=\log k/(k-1)$, both rows satisfy
$$
 \boxed{\frac{\log G_L}{k}\ge Y-(b+2k)T-bC-(k+2)\log2
                 -\mathbf1_{m\mid L}\log m.}                         \tag{1}
$$
In particular for $m\ge16k^2\log_2 k$ (base two here), **both** $G_N$ and $G_{V^k}$ are at least $\sqrt H$. Moreover, setting $d_L=\log(2 W R_L)$,
$$
 \boxed{\log\log H\le100k^3d_L+\log(25k)+3\log m.}                    \tag{2}
$$
If $R_L>1$ then $\log m\le k\log R_L$ and (2) gives $\log\log H\le 2^7 k^3 d_L$. The potentially very large primes counted by $G_L$ cost nothing in $R_L$.

## Finite places

Normalize $v_q(q)=1$, let $w_q=v_q(L)/k$, and fix $q\mid L$. All $c_i$ are units there. If $q\ne m$ and a pair coincides, its depth is
$$
 v_q(c_i-c_j)=w_q+v_q(\zeta^i-\zeta^j)
$$
by the unit divided difference of the power map. At $q=m$ all coincide and the depth is $w_m-1>0$. Indeed the ramification index divides $k$ over the unramified cyclotomic base. The linear binomial term dominates since the initial depth is at least $1/k>1/(m-1)$.

If there are two distinct reductions, their quotient has order $m$, so $m\mid q^{f_q}-1$ for the residue degree in $K$. By the [affine action and inertia calculation](BinomialFactorOrders.md#where-a-residue-order-can-occur), $f_q\le k$ and $q$ cannot divide $k$. If all are distinct, inertia fixes the indices of the $\beta_i$ on the first row. On the second row, at $q\mid V$ we already have $q\nmid kN$, so again $K$ is unramified. Consequently $k\mid v_q(N)$ on the first row. In particular $W$ and $G_N$ are coprime.

A further test on the first row uses $D=\prod_q q^{\lfloor v_q(N)/k\rfloor}$. At $q\mid G_N$ factor $x^k-\varepsilon N/D^k$ modulo $q$. Frobenius on its roots permutes the indices as it does the reductions of the $\beta_i$. On the $m$th roots of $V$ it acts by an affine map with slope $q$ modulo $m$. Thus for $q\equiv1\bmod m$ the polynomial splits completely (a nontrivial translation has no invariant set of size $k$). Otherwise all degrees are $\operatorname{ord}_m(q)$ except for at most one linear factor.

For the second row one can use the same cycle test with $x^k-\varepsilon N$ at $q\mid G_{V^k}$. In fact if Frobenius takes $\alpha$ to $\zeta^t\alpha$, it takes $c_i$ to $\zeta^{lt} c_{qi-t}$. Dividing the Frobenius image by $\zeta^{lt}$ permutes the $m$th roots of $-\alpha$ with slope $q$. The index map $i\mapsto qi-t$ is conjugate by negation to the action on the roots of the polynomial.

## Bounding the two products

The nonzero discriminant $\prod_{i<j}(c_i-c_j)^2$ has equal valuations at conjugate places by the permutation and common scalar action. Its absolute value at each embedding is at most $k^k\exp(2bT)$ by the Vandermonde column bound in [the earlier calculation](RamifiedBinomialClasses.md#distinct-reductions-and-the-discriminant). Taking the norm and square root gives
$$
 \sum_{q\mid L}a_q(w_q-\mathbf1_{q=m})\log q\le b(T+C).
$$
Hence $(\log L-\log G_L)/k\le b(T+C)+\mathbf1_{m\mid L}\log m$ since every depth in the sum is positive.

The [complex conjugation argument](RamifiedBinomialClasses.md#removing-the-size-of-v) gives $Y-\log|Q|\le2kT+(k+2)\log2$ on either row. Explicitly choose $i,j$ with different $|P-Q\zeta^i|,|P-Q\zeta^j|$, possible since no line contains the regular polygon. The nonzero integer of $K$ given by $c_i\bar c_i-c_j\bar c_j$ has modulus at most $2\exp(2T)$ under every embedding. At the fraction at least $1/k$ commuting with conjugation, if $z=|Q|/\exp Y<1/4$ its modulus is at most $4z\exp(2T)$ by the ratio bound $((1+z)/(1-z))^{2/m}\le1+4z$. The absolute norm is at least one, giving the inequality also for $z\ge1/4$. This proves (1).

For the stated threshold put $h=\log H$. We have $h-\log2\le kY\le h$ and $h\ge m\log2$. The loss $h-\log G_L$, divided by $h$, is at most
$$
 \frac{b+2k}{m}+
 \frac{1+k(b+2k)/m+(k^2/2)\log_2 k+k(k+2)+k\log_2 m}{m}.
$$
Here $b+2k\le k^2$, $1+k(b+2k)/m+k(k+2)\le2k^2$ and $\log_2 m\le\sqrt m$ for $m\ge16$. Thus the loss fraction is at most $(3+1/2)/16+1/4<1/2$.

## What remains in the unit equation

Use $t=(c_2-c_0)/(c_1-c_0)$. Outside $kL$ every difference is a unit by factoring the difference of powers. Above $L$ away from $k$, both $t$ and $1-t$ are units if all reductions are distinct **or if all coincide**, because in the latter case the three depths are identical. Thus only places over $kR_L$ and infinity are needed.

Use the [explicit unit bound and recovery](GlobalRootHeight.md#explicit-height-of-the-difference-ratio) with support enlarged to the primes of $2kWR_L$. The power-free part $N/D^k$ is at most $W^{k-1}$, and $K=\mathbb Q(\zeta,\alpha/D)$, so the field discriminant estimate there holds with $d_L$ in place of $d$. The place count uses the distinct primes of $2WR_L$ and the prime dividing $k$. This gives $\log(1+h(t))\le100k^3 d_L$ for absolute logarithmic height $h(t)$. The recovery polynomial uses $P/Q$ in place of $V/\alpha$ and the same ratio of differences $1+\zeta$. As $P/Q$ is $V/\alpha$ or its reciprocal, $k h(P/Q)=kY$ and $\log H\le25 k m^3(1+h(t))$. This proves (2). The estimate uses the same [Győry–Yu inequality](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3) as the original proof.

Outside the [split case](SplitBinomialChords.md) a partial coincidence has not been forced. Neither estimate provides the original extraction when the binomial class is nontrivial.
