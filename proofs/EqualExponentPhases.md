# A double logarithm for two equal prime exponents without a root assumption

[Height record](../research/results/traces.md#equal-prime-labels-without-global-extraction) · [Prime count record](../research/results/traces.md#projected-phases-on-equal-prime-bases) · [Checks](../scripts/verify_projected_phases.py)

## Statement

Let $5\le k<m$ be primes and let $V,U,Z$ be pairwise coprime rational integers of absolute value greater than one with
$$
 V^k-U^k=Z^m,\quad H=\max(|U|^k,|V|^k,|Z|^m),\quad
 Y=\log\max(|U|,|V|).
$$
Signs handle every placement. Put $d_A=\log\operatorname{rad}|A|$ for each base $A$. Then
$$
 \boxed{\log\log H\le 2^{15}k^3\min(d_U,d_V).}                         \tag{1}
$$
No factor root, class number, radical share or divisibility hypothesis is imposed. With $P_*$ the least of the three largest base primes and $\rho=\log\operatorname{rad}|UVZ|/\log H$ this also gives
$$
 \boxed{\log\log H\le 2^{21}\rho^{-4}P_*.}                              \tag{2}
$$

The extra ingredient at large height is a count of **different rational primes** on each of $U,V$. Set
$$
 t=(k-1)/2,\quad n=m^{k-1},\quad r=8kn,\quad J=\log(2mnr),\quad
 Y_0=100n^2r^2J.
$$
If $Y\ge Y_0$, each base $A=U,V$ has at least
$$
 \left\lceil \frac{m^h-1}{(m-1)t}\right\rceil-1
$$
distinct prime divisors $q\nmid km$ with $m\mid q^{\operatorname{ord}_k(q)}-1$, for the dimension $h\ge2$ defined below. In particular
$$
 m\log m\le (k-1)^2 d_A.                                               \tag{3}
$$
The threshold is for the prime count only. This argument does not apply to $k=3$, where the space used below has dimension at most one.

## Relations from conjugate factors

Use $K=\mathbb Q(\zeta)$, $\zeta$ primitive of order $k$, and $F_i=V-U\zeta^i$. Let $I=\{1,\ldots,t\}$ represent pairs $\{i,-i\}$. Work in $\mathbb F_m^I$, viewed as the span of $e_i-e_{-i}$ inside the space of coefficient lists on all $k$ indices. Put
$$
 R=\{v:\ \prod_{i\in I}(F_i/F_{-i})^{v_i}\in K^{\times m}\},
 \qquad h=\dim R .
$$
Use any integral lifts of the exponents. Multiplying the indices by a nonzero residue modulo $k$ acts by signed permutation and preserves $R$. Negation acts as minus the identity. Interchanging $U,V$ replaces each ratio by its inverse times $\zeta^{2i}$, an $m$th power, so the same $R$ works for either base.

Each ratio generates an ideal $\mathfrak a_i^m$. Away from $k$ this follows from pairwise coprimality of the factors there and the product $Z^m$. The unique place over $k$ has equal valuations on conjugate factors, including when $k\mid Z$. Conjugation inverts $\mathfrak a_i$. The kernel of $v\mapsto [\prod\mathfrak a_i^{v_i}]$ in the class group is exactly $R$. Indeed principality writes the corresponding product of ratios as $u z^m$ for a unit $u$. Dividing by its complex conjugate gives the square of the product. All conjugates of $u/\bar u$ have modulus one, so by Kronecker it is a root of unity and hence an $m$th power in $K$. Since $m$ is odd this proves the assertion. The converse follows from unique ideal factorization.

The image is in the minus part of the $m$-torsion. Its order divides the $m$-part of the relative class number $h^-_K$. Indeed on the $m$-primary groups the plus part is the class group of the maximal real subfield, via extension and norm whose composites act by squaring on these groups of invariants. The [relative class number bound, Louboutin (2)](https://publi.math.unideb.hu/paper/1570/download/10_5486_PMD_2011_4882.pdf#page=1) yields
$$
 m^{t-h}\le h^-_K\le 2k(k/32)^{t/2}<k^{t-1}<m^{t-1}.
$$
For $t=2,3$ substitute $k=5,7$ respectively. For $t\ge4$ use $k^{2-t/2}\le1$. Thus $h\ge2$, even if the class number is divisible by $m$. This also gives an explicit lower bound on $h$ using the displayed upper bound.

## Projecting the choices of roots

Choose $\beta_i^m=F_i$ in a splitting field containing a primitive $m$th root $\xi$. They can be chosen so that
$$
 B_v=\prod_{i\in I}(\beta_i/\beta_{-i})^{v_i}\in K
 \quad\text{for all }v\in R.                                         \tag{4}
$$
Indeed start with arbitrary choices and integral lifts of a basis of $R$. For each basis vector the product differs from a chosen root in $K$ by a power of $\xi$. Multiplying the $\beta_i$ for $i\in I$ by powers of $\xi$ corrects these discrepancies by a linear system of full row rank. Lift changes multiply the products by elements of $K$.

An exponent list $a=(a_0,\ldots,a_{k-1})$ in $\mathbb F_m$ with $a_0=0$ projects onto the dual space $R^\vee$ by
$$
 \pi(a)(v)=\sum_{i\in I}v_i(a_i-a_{-i}).
$$
This map is onto, since a linear functional on $R$ extends to the whole coordinate space. We classify the projections up to nonzero scalar and multiplication of indices by $(\mathbb Z/k)^\times$. There are at least $(m^h-1)/((m-1)t)$ nonzero orbits since negation acts trivially on lines.

At $q\mid U$, $q\ne m$, reduce $\beta_i/\beta_0$ to $\xi^{a_i}$ at any place. The orbit of $\pi(a)$ is independent of the place. To see this, an automorphism sending $\zeta$ to $\zeta^s$ sends $\beta_i$ to $\xi^{b_i}\beta_{si}$. The discrepancy list $b$ pairs to zero with every $v$ in (4). Indeed both the conjugated product and the reindexed product belong to $K$, which has no nontrivial $m$th roots of unity. Thus only the signed permutation and change of scalar on $\xi$ remain. This argument also applies to the analytic branches at infinity below.

A nonzero projection means some $B_v$ reduces to an element of order $m$ in the residue field of $K$. The prime $k$ is impossible as its residue field has size $k$. Otherwise $m\mid q^{\operatorname{ord}_k(q)}-1$ by cyclotomic Frobenius. Assign the zero projection at $m$.

## How many orbits must occur

Fix a nonzero orbit $\mathcal O$ and let $u$ be the number of lists projecting into it. Use the [polynomial construction](RequiredBinomialReductions.md#contact-at-all-other-lists) with $P=V$, $Q=U$, $c_i=\beta_i$, $T=U/(V-U)$ and $y_i=\beta_i/\beta_0$. Take $S$ to be the $s=n-u$ lists outside this orbit. The construction works over $\mathbb Q(\zeta,\xi)$ before specializing. Its degree count, integral coefficient bounds and [specialization by height](RequiredBinomialReductions.md#specialization-and-the-infinite-places) do not require the $\beta_i$ to be in $K$. Here $h_{\rm Weil}(T)\ge Y-\log2$. Take the norm of the nonzero integer $\beta_0^D F(T,(y_i))$ in the full splitting field, dividing log norms by its degree. We detail the changes in the local estimates.

At finite $q\mid U$ away from $m$, membership in $S$ is independent of the place by (4). The same Taylor expansion gives depth $r v_q(U)$ if the orbit is outside $\mathcal O$. At $m\mid U$ only the bound $r(v_m(U)-2)$ is needed. When $v_m(U)>2$, the analytic roots of the ratios $F_i/F_0$ near one exist in the completion of $K$ by the binomial series. Comparing the actual roots $y_i$ with those local choices gives a list of powers of $\xi$ whose projection is zero. Indeed every corresponding product (4) lies in that completion, unramified over $\mathbb Q_m$, which contains no nontrivial $m$th root of unity. The [same coefficient losses](RequiredBinomialReductions.md#finite-depths-and-the-missing-mass) therefore suffice.

At infinity, if $Y-d'>\log8$ with $d'=\log|U|$, the embedded $y_i$ determine a list relative to the analytic roots near one. All embeddings give a **single projected orbit** by the automorphism rule above, since the power series branches are reindexed by $i\mapsto si$ and $T$ is rational. Omit this one orbit from the demand, if it is nonzero. Every other nonzero orbit has all infinite lists in its complement. For $Y-d'\le\log8$ no omission is necessary.

Consequently for every demanded orbit the [norm calculation](RequiredBinomialReductions.md#finite-depths-and-the-missing-mass) applies with exactly the same constants and gives
$$
 \sum_{\substack{q\mid U\\ \pi(a)\ {\rm in}\ \mathcal O}}v_q(U)\log q
 \ge \frac{uY}{2n}>0 .
$$
The proof needs only the membership of all conjugate lists in $S$ when contact is counted. No symmetry of a whole list under complex conjugation is being assumed. Different demanded orbits require different primes. The number is at least $(m+1)/t-1\ge m/(2t)$, as $h\ge2$ and $m>2t$. Each costs at least $(\log m)/(k-1)$ in $d_U$, proving (3). Swapping the bases proves the other count.

## Primes in two residue classes

More precisely, if a projected line has trivial stabilizer under $(\mathbb Z/k)^\times/\{\pm1\}$, its prime satisfies $q\equiv1$ or $-1\bmod km$, with the **same sign** modulo both primes. Indeed at the chosen place the Frobenius on $K$ sends $B_v$ to the reindexed product for $qv$ (here $q$ multiplies the indices). Equality follows from uniqueness of the root in $K$ when the integral lifts are reindexed too. On reductions this says
$$
 \pi(a)(\sigma_q v)=q\,\pi(a)(v),\qquad \sigma_q(e_i)=e_{qi}.
$$
Thus $q$ acts trivially on the line, forcing $q\equiv\pm1\bmod k$. On $R$ those two actions are $+1$ and $-1$, giving the same sign modulo $m$.

For $k=5,7$ the class bound is below two, so $h=t$. For $k=5$ a generator on the two coordinates acts by a signed interchange whose square is $-1$. At most two of the $m+1$ lines are fixed. Thus each base has at least $(m-3)/2$ primes $\pm1\bmod 5m$ after allowing one lost orbit. For $k=7$ multiplication by 2 permutes the oriented representatives $1,2,4$ cyclically. At most three lines are fixed, so each base has at least $(m^2+m-2)/3-1$ primes $\pm1\bmod 7m$. In particular $m=73$ requires at least 1,799 such primes on each side when $Y\ge Y_0$. Here $k$ labels both terms, unlike the example $N=73^e d^7$ in the [earlier theorem](RequiredBinomialReductions.md#a-concrete-consequence-at-degrees-7-and-73).

## Removing the height threshold

If $Y<Y_0$, we have $\log H\le 2kY_0$, hence $\log\log H\le8k\log m$. Indeed $2kY_0=12800 k^3 n^4 J$, $12800\le m^5$, $J\le 3k\log m\le m^3$ and $k\ge5$. The [signed one-base estimate](LeastBasePrime.md#the-cost-of-the-other-exponent) gives $\log m\le680k^2 d_U$, sufficient for (1).

Now let $Y\ge Y_0$. If $F_1/F_0$ is an $m$th power in $K$, use the [global root estimate](GlobalRootHeight.md) with the real rational root. Otherwise apply the [restricted trace bound](RestrictedTraceSupport.md) with $b=k-1$ and $W=1$. If necessary multiply all $F_i$ by $-1$ to put $V$ on the positive side, which leaves their ratios unchanged. By (3),
$$
 b(d_U+m\log(km))\le 3k^3d_U .
$$
This proves (1), also after interchanging the two bases. By the [difference ratio height comparison](BinomialDifferenceUnits.md#degree-and-recovery-under-a-missing-root), the same conclusion up to an additive constant bounds $\log(1+h_{\rm Weil}((y_2-1)/(y_1-1)))$ for arbitrary root choices.

For (2), $k\le3/\rho$ by the three sizes and $d_A\le2P_*$ for a minimizing base $A$ by the [primorial estimate](LeastBasePrime.md#how-much-of-the-radical-each-term-supplies). If it is $U$ or $V$ apply (1). If it is $Z$, the [trace estimate with tied companion labels](TraceUnitHeight.md) gives $\log\log H\le 2^{10}k^3(d_Z+2\log k)\le 2^{12}k^4 d_Z$. These bounds imply (2). They still permit all three largest prime divisors to grow.
