# The degree-m trace and the cubic denominator

[Trace and ramification record](../research/results/cubic-units.md#cubic-trace-unit-and-ramification) · [Limitation record](../research/results/cubic-units.md#relaxed-controls-for-the-cubic-trace-unit) · [Replay](../scripts/verify_cubic_trace_unit.py)

## What the trace retains

Use the [signed placements](GlobalRootHeight.md#statement) at $k=3$. Let $N=U^a$, $V^3-\varepsilon N=\delta W$, $W>1$, $\gcd(U,V)=1$, $U,V>1$, and $H=\max(N,V^3,W)$. The genuine hypothesis is $W=Z^m$ with prime $m>3$. To distinguish its contribution we initially keep only $W$ integral. The signs $(\varepsilon,\delta)=(+,-),(+,+),(-,+)$ put $N,V^3,W$ respectively at the height. Let $\alpha$ be the irrational real cube root of $\varepsilon N$, $\zeta$ a primitive cube root of unity, $K=\mathbb Q(\zeta,\alpha)$, $F_i=V-\zeta^i\alpha$. Write
$$
 A=F_1/F_0\notin K^{\times m},\quad x^m=A,\quad J=K(x),\quad
 P=(1-x)^{-1},\quad C=(1-A)^{-1}=\frac{V/\alpha-1}{\zeta-1}.
$$
Missing extraction is a branch assumption. The product of the three factors is $\delta W$.

The degree is $m$ since taking the norm of $x^m=A$ in any smaller degree would give an $m$th power by Bézout. For $D(T)=T^m-(T-1)^m$ the minimal polynomial of $P$ is
$$
 f(T)=T^m-CD(T)=(1-C)T^m+C(T-1)^m.
$$
In particular $\mathrm N_{J/K}P=\mathrm{Tr}_{J/K}P/m=C$ and $u=D(P)=P^m/C$ has relative norm one. In fact
$$
 \mathrm{Tr}_{J/K}(u^{-1})=m,\qquad
 \mathrm{Tr}_{J/K}(u)\in m^m C^{m-1}+\mathbb Z[C]_{\le m-2}.
$$
For the first identity sum $C(1-\xi x)^m$ over $\xi^m=1$, leaving $mC(1-A)$. For the second, all nonleading coefficients of $f$ are integral multiples of $C$. Newton's recurrence for the $j$th power sum, $1\le j\le m$, gives a polynomial divisible by $C$ with leading term $m^j C^j$ by induction (only multiplication of the preceding sum by $mC$ contributes at the top for $j>1$). Divide the $m$th sum by $C$. Thus even the symmetric trace of this unit is a polynomial in the original parameter.

Use valuations with $v(\ell)=1$. Away from $3U$ the difference $F_0-F_1=(\zeta-1)\alpha$ is a unit, so $C$ is integral there. If $v(C)>0$, then $v(A)=-v(C)$ and $v(P)=v(C)/m$. If $v(C)=0$, then $A$ is integral and $x$ cannot reduce to 1, so $v(P)=0$. In both cases $v(u)=0$, including at places over $m$ outside $3U$. This proof of the unit support allows ramification.

Over $\ell\mid U$, $\ell\nmid3m$, one has $v(C)=-a v(U)/3$ and $A$ reduces to 1. The separable local polynomial $T^m-A$ has one simple residue root 1, hence one degree-one branch there, with $v(1-x)=v(1-A)=-v(C)$. All other branches have $v(P)=0$. Thus the respective depths of $u$ are $(m-1)v(C)$ and $-v(C)$. In particular $v(\mathrm{Tr}\,u)=(m-1)v(C)$ from the leading term above. The remaining places have total local degree $m-1$ and their individual degrees can exceed one. These assertions also use no power condition on $W$.

Exactly
$$
 (1+(\zeta-1)C)^3=V^3/(\varepsilon N)
$$
has reduced denominator $N$ by coprimality. This recovers the original reduced fraction. For absolute logarithmic height $h$ one has
$$
 |3m h(P)-\log H|\le (3m+10)\log 2 .
$$
Indeed $|h(P)-h(x)|\le\log2$, $m h(x)=h(A)$, $|h(A)-h(C)|\le\log2$ and $|h(C)-h(V/\alpha)|\le2\log2$ by the two affine changes and $h(\zeta-1)\le\log2$. Also $3h(V/\alpha)=\log\max(V^3,N)$ and $H\le2\max(V^3,N)$. Hence the degree factor here gives only an additive logarithmic adjustment on passing to the double log scale.

The height of the unit satisfies the following two-sided estimate.
$$
 (m-1)h(x)-2(m-1)\log m\le h(u)\le(m-1)(h(x)+\log2).
$$
Use the homogeneous pair $\sum_{j=0}^{m-1}X^jY^{m-1-j},(Y-X)^{m-1}$ at $(x:1)$. Locally normalize the larger coordinate to 1 and denote the other by $z$. At a finite place the maximum norm is at most 1 and at least $|m|_v^{m-1}$. Indeed, if $|1-z|_v<|m|_v$ the sum has norm $|m|_v$, otherwise the second coordinate suffices. At infinity the maximum is at most $2^{m-1}$ and at least $m^{-(m-1)}$, since for $|1-z|<1/m$ the sum differs from $m$ by at most $\sum j/m<m/2$. Sum with absolute height weights and use the product formula for $m$.

## Exactly where the companion enters

At every $\ell\nmid3mU$, $K$ is unramified by separable reduction of the cubic. For $e=v_\ell(W)>0$ exactly one $F_i$ has depth $e$ at each place, by the product and unit differences. Since the irrational cubic gives all translations over $\mathbb Q(\zeta)$, the three choices occur with equal total residue degree, namely two each in $[K:\mathbb Q]=6$. The depths of $A$ are $-e,e,0$ in that order. When $e=0$ all depths vanish.

A local depth divisible by $m$ permits scaling to the $m$th root of a unit, giving only unramified factors by separability. Any other depth forces ramification index $m$ by the denominator of the valuation of $x$, hence total tame ramification. Consequently
$$
 v_\ell(\mathrm N_{K/\mathbb Q}\mathfrak d_{J/K})=
 \begin{cases}
 4(m-1)&m\nmid v_\ell(W),\\
 0&m\mid v_\ell(W),
 \end{cases}
$$
where $\mathfrak d$ denotes the relative discriminant. Indeed the tame different exponent is $m-1$ (equivalently take a uniformizer by powering $x$ and multiplying by a base uniformizer power to reach depth $1/m$, then differentiate its Eisenstein binomial). The two nonzero-depth types supply total residue degree four.

Thus $J/K$ is unramified outside $3mU$ **exactly** when
$W=3^b m^c Z_0^m$ with $0\le b,c<m$, since $W$ is coprime to $U$. This recovers the [away-from-characteristic input](BinomialDifferenceUnits.md#the-two-units) for the genuine equality. A field discriminant bound discarding primes outside $3mU$ needs this input. Neither the trace, the denominator nor the displayed unit support supplies it. If $W$ is even known coprime to $3m$, imposing this unramifiedness restores the entire missing power condition.

## Relaxed controls at the quadratic scale

For every prime $m>3$ take a prime $\ell\equiv2\pmod3$ dividing $6m!-1$, where $m!$ is the factorial. Such a factor exists by reduction modulo 3, and $m<\ell<6m!$. This choice is existential and requires no factorization in the argument. Put
$$
 B=1+3m^{m^2},\qquad U=2^B,\quad a=4,\quad N=U^4.
$$
Then $d=\log\operatorname{rad}U=\log2$ and $K=\mathbb Q(\zeta,\sqrt[3]2)$ is fixed since $4B\equiv1\pmod3$. For either $\varepsilon$ choose $0<V_0<L=6m\ell^2$ odd, divisible by $3m$, with
$$
 V_0^3\equiv \varepsilon N+\ell\pmod{\ell^2}.
$$
Cubing permutes the units modulo $\ell^2$ since $3\nmid\ell(\ell-1)$, and CRT gives the other conditions. For height $N$ or $W$ use $V=V_0$ with the appropriate sign. For height $V^3$ take $V=V_0+LN$. Indeed $V_0^3<N$ since $\log L\le\log(216m^{2m+1})<4m^2$ and $4B\log2>12m^2$. Put $W=|V^3-\varepsilon N|$.

These are exact primitive sums with two whole powers and $W$ coprime to $3mU$. Its depth at $\ell$ is one. Thus $A$ is not an $m$th power, the degree and all the preceding trace, norm, unit, local branch and denominator data hold, yet the relative discriminant contains $\ell^{4(m-1)}$ in norm. The large prime lies outside $3mU$. For fixed $m$ the same construction allows arbitrarily large $B\equiv1\pmod3$ with a fresh CRT choice for each $B$, so these data alone do not even bound height in terms of $m,d$.

With the displayed $B$, $\log H$ is between $4B\log2$ and $3\log N+3\log(2L)$ for all three placements. Hence
$$
 \log(1+h(P))=m^2\log m-\log m+O(1).
$$
This family even fits the *numerical* $O(m^2(d+\log m))$ scale while defeating every $o(m^2)(d+\log m)$ substitute. The controls do not establish any sharpness on genuine inputs or on extensions unramified outside the indicated primes. They isolate the failure of an inference from the listed unit and trace arithmetic alone. The [conjugate comparison](TraceUnitHeight.md) uses the ramification restriction to improve the bound for genuine inputs. The [three-factor theorem](GlobalRootHeight.md) has a different extraction hypothesis.

The proof is written. Run `python3 -B scripts/verify_cubic_trace_unit.py` for exact polynomial, local and relaxed checks. No Lean formalization or search for Beal inputs is used.
