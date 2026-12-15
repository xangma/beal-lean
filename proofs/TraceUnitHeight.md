# Comparing two conjugates of the trace unit

[Theorem record](../research/results/traces.md#linear-companion-cost-from-conjugate-trace-units) · [Trace calculation](BinomialDifferenceUnits.md#a-trace-in-degree-m) · [Earlier two-root bound](BinomialUnitHeight.md) · [Open target](../research/results/abc.md#uniform-height-for-binomial-difference-units)

**Which exponent costs less?** Hold one term $U^a$ apart and call the other two exponents $k\le m$. Comparing two conjugates reduces the dependence of the estimate on $m$ from quadratic to linear. This improvement still allows the height bound to grow with $m$, which was the obstacle to a uniform search cutoff.

## Statement

Let $N=U^a,V^k,Z^m$ be the terms of a primitive positive three-power sum, with nonunit bases and independently reduced exponents (four or odd primes), $k\le m$. Let $H$ be the largest term, $d=\log\operatorname{rad}U$ and $g=d+\log(km)$. In every placement,
$$
 \boxed{\log\log H\le 2^{10} k^2 m g.}                                      \tag{1}
$$
The previous estimate was $256 k^2 m^2 g$. In particular the new bound saves a factor $m/4$ for $m>4$. All logs are natural. Both bounds may be used.

The key is to compare two conjugates of a unit from a field of relative degree $m$. Their quotient lives in a larger field, but the generators of the group containing the quotient come from the smaller field. A bound for a single logarithmic form can use this distinction.

## The degree-m field

Use $V^k-\varepsilon N=\delta Z^m$ with $(\varepsilon,\delta)=(+,-),(+,+),(-,+)$ for $H=N,V^k,Z^m$ respectively. Let $\alpha^k=\varepsilon N$, $\zeta$ be primitive of order $k$, $K=\mathbb Q(\zeta,\alpha)$, $b=[K:\mathbb Q]\le k^2$, $w=V/\alpha$ and $F_i=V-\zeta^i\alpha$.

For $m=4$ the [earlier bound](BinomialUnitHeight.md#bound-for-all-reduced-exponents) gives (1). If both $F_1/F_0,F_2/F_0$ have $m$th roots in $K$, use that same bound with degree $b$. In every other case $m$ is an odd prime and we can take $j\in\{1,2\}$ with $A=F_j/F_0\notin K^{\times m}$. This includes ties $k=m$ and imposes no order on $a$.

Take a primitive $m$th root $\xi$ and set
$$
 x^m=A,\qquad J=K(x),\quad M=K(\xi),\quad L=M(x),\qquad n=bm,\quad D=ng .
$$
Since $[M:K]\mid m-1$, taking norms shows $A\notin M^{\times m}$. The extension $L/M$ is Galois with a nontrivial subgroup of $\mu_m$ acting on $x$, hence has degree $m$. Thus $[J:\mathbb Q]=n\ge6$ and $q=[L:\mathbb Q]\le n^2$.

Let $S$ consist of infinity and the places of $J$ over $kU$, and $s=|S|$. Write $h$ for absolute logarithmic height. The [trace calculation](BinomialDifferenceUnits.md#a-trace-in-degree-m) gives
$$
 P=\frac{1}{1-x},\qquad C=\frac{w-1}{\zeta^j-1},\qquad
 u=P^m-(P-1)^m=P^m/C.
$$
Indeed $C=1/(1-A)$, so the minimal polynomial of $P$ is $T^m-C(T^m-(T-1)^m)$. The norm of $P$ to $K$ equals $C$, and $u$ has norm one. Since $C$ is integral away from $kU$, the polynomial makes $P$ an $S$-integer and $u$ an $S$-unit. In particular $h(C)\le m h(P)$ and $h(u)\le2m h(P)$.

We need only the following estimates in $J$.
$$
 \log R_S\le8D,\qquad s\le6D,\qquad s\log n\le9D,\qquad s\log s\le19D.    \tag{2}
$$
Here $R_S$ denotes the $S$-regulator. For clarity, the [discriminant and regulator calculation](BinomialUnitHeight.md#the-field-used-for-the-estimate) applies to one root as follows. Outside $kmU$ at most one $F_i$ has positive valuation. The product $\delta Z^m$ makes that valuation divisible by $m$. After removing powers of a uniformizer, adjoining $x$ amounts to taking an $m$th root of a local unit and is unramified there. Above $U$ away from $km$ the extension is tame since $A$ reduces to one and the part from $\alpha$ has ramification dividing $k$. Only the at most two rational primes dividing $km$ can be wild. Thus $\log|\Delta_J|\le n(g+2\log n)\le5D$, and the [same regulator bounds](BinomialUnitHeight.md#applying-the-unit-equation-bound) give $\log R_S\le8D$. The product condition on $Z$ enters here.

For $T=1+\omega(U)$, $T\log T\le2d$ and $T\le3d$ by the [factorial estimate](BinomialUnitHeight.md#counting-places). Thus $s\le2nT$. Reduction of $\zeta$ away from $k$ gives $s\log k\le2n\log k+nd$. Above infinity and $km$ there are at most $3n$ places. At the other places in $S$ either $x$ reduces to an element of order $m$, costing at most $nd$ in total for $\log m$, or it reduces to one. The unique simple lift at one gives at most one such place per place of $K$, costing at most $b\omega(U)\log m\le3nd$. Consequently $s\log m\le3n\log m+4nd$. Using $n\le k^2m$ and $s\log T\le4nd$ gives (2).

## The conjugate quotient

Let $\sigma_+,\sigma_-$ be the two $K$-embeddings of $J$ into $L$ sending $x$ to $\xi x,\xi^{-1}x$ respectively. Define
$$
 \psi(z)=\sigma_+(z)/\sigma_-(z),\qquad
 \Gamma=\psi(\mathcal O_{J,S}^{\times}),\quad \gamma=\psi(u),\quad
 B=\frac{x-\xi}{1-\xi x}.
$$
Then
$$
 \gamma=\left(\frac{1-\xi^{-1}x}{1-\xi x}\right)^m=-B^m,\qquad
 1-B=\frac{(1+\xi)(1-x)}{1-\xi x},\qquad h(\gamma)\le4m h(P).             \tag{3}
$$
In particular $\gamma$ is not torsion. Otherwise its conjugates over $M$ would all have modulus one in a complex embedding. Formula (3) then makes $|1-\xi^{i-1}x|=|1-\xi^{i+1}x|$ for all $i$. Since $m$ is odd, all $m$ distinct points $\xi^i x$ would have equal distances from both zero and one. Two such circles intersect in at most two points. Hence $\Gamma$ has positive rank and $1+\gamma\ne0$.

Use the absolute value extending the ordinary one on $\mathbb Q$ at a place $v$ of $L$. At every place $|1-\xi|_v\ge1/m$, by the sine formula at infinity and divisibility of $m$ at finite places. If $|P|_v>4m$, then $|1-\xi x|_v\ge1/(2m)$, so $|1-B|_v\le4m/|P|_v$ and $|B|_v\le2$. Factoring $1-B^m$ gives $|1+\gamma|_v\le4m\,2^m/|P|_v$. Including the smaller values of $|P|_v$ gives
$$
 \log^+ |P|_v\le\log(4m)+m\log2+\log^+ |1+\gamma|_v^{-1}.               \tag{4}
$$

For $v$ above $S$ put $N(v)=2$ at infinity and use the prime ideal norm otherwise. Then $\log N(v)\le D$. In fact $L/K$ is the splitting field of $X^m-A$ with group acting by affine maps $i\mapsto ci+t$ on the roots. A translation has order dividing $m$, and every other element has a fixed point and order dividing $m-1$. A lift of a residue Frobenius in a decomposition group has order divisible by the relative residue degree, even at a ramified prime. Thus that degree is at most $m$, giving absolute residue degree at most $bm$. This avoids using the full degree $q$ in the prime norm.

## Generators from the smaller field

Write $r=\operatorname{rank}\Gamma$, so $1\le r\le s-1$. We exhibit generators of $\Gamma$ modulo torsion whose product of heights $\theta$ satisfies
$$
 \log\theta\le125D.                                                       \tag{5}
$$
By [Győry, Lemma 2](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=10) take fundamental $S$-units $\epsilon_i$ of $J$ with $\prod_i h(\epsilon_i)\le(s!)^2 n^{s-1} R_S$. The images under $\psi$ generate modulo torsion, with heights at most $2h(\epsilon_i)$. Choose $r$ independent images, sorted by increasing height. For every omitted index we have $h(\epsilon_i)\ge 1/(52n^2\log(6n))\ge n^{-5}$ by [Blanksby–Montgomery as quoted in (2)](https://arxiv.org/pdf/1511.00607#page=2), since $n\ge6$.

Here is the basis adjustment if the independent images span only a subgroup of finite index. In $\Gamma$ modulo torsion, intersect with the successive rational spans of the sorted vectors $v_1,\ldots,v_r$. Each successive quotient is infinite cyclic. Lift a generator at step $i$, choosing its sign so its coefficient of $v_i$ is $1/e_i$ for an integer $e_i\ge1$. Subtract integer multiples of the preceding $v_j$ to put their coefficients in $[-1/2,1/2]$. Its height is then at most $i h(v_i)$ by clearing denominators and the height triangle inequality. The lifts form a basis. Thus
$$
 \theta\le r!\,2^r n^{5(s-1-r)+s-1} (s!)^2 R_S,
 \qquad \log\theta\le3s\log s+s\log2+6s\log n+8D\le125D.
$$

## A single logarithmic form

Apply [Győry, Proposition 5](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=11) with the [corrected minus sign](https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs#page=1), field $L$, group $\Gamma$, coefficient $-1$ and element $\gamma$. The coefficient parameter is one. With $\log^* t=\max(1,\log t)$ it gives
$$
 \log^+ |1+\gamma|_v^{-1}
 \le c\frac{N(v)}{\log N(v)}\theta\log^*(N(v)h(\gamma)),\qquad
 c\le24(r+1)\log^*(qr)(\log^*q)^2(16\mathrm e q)^{3r+5}.
$$
The cited absolute value is ours raised to the local degree, so this weaker inequality follows by division. Here $\mathrm e$ is Euler's number. Since $16\mathrm e\le n^3$, $q\le n^2$ and $3r+5\le4s$, we have
$$
 \log c\le\log24+2\log s+6\log n+20s\log n\le300D .
$$
Using (2), (3), (5) and $\log N(v)\le D$ for $v$ over $S$, and putting $Y=\log(1+h(P))$, we get
$$
 \log^+ |1+\gamma|_v^{-1}\le \exp(450D)(2D+Y).
$$
Indeed $1/\log N(v)<2$ and $\log(4m)\le D$. In (4) choose any extension of each place of $S$ to $L$. The local degree weights in the height on $J$ are at most one and $P$ is integral off $S$. Consequently
$$
 1+h(P)\le1+6D\big(\log(4m)+m\log2+\exp(450D)(2D+Y)\big)
 \le\exp(460D)(1+Y).
$$
For the last step $m\le D$ and $1+24D^2\le\exp(10D)$ suffice. Taking logs and using $\log(1+Y)\le1+Y/2$ gives $Y\le922D$.

Finally $w=(A-\zeta^j)/(A-1)$, so $h(w)\le m(h(P)+\log2)+\log2$ by the fractional linear height inequalities. Primitivity gives $\log H\le k h(w)+\log2$. Hence $\log H\le2km(1+h(P))$ and $\log\log H\le923D$, proving (1). For the original difference ratio $t$, [the upper half of (2)](BinomialDifferenceUnits.md#degree-and-recovery-under-a-missing-root) now gives $\log(1+h(t))\le2^{10}k^2m g$ on the missing-root branch.

## Radical concentration and the remaining gap

Write $\rho=\log\operatorname{rad}(UVZ)/\log H$ and $\Delta$ for the fraction of this log radical outside its largest contributor. The [existing bound](LeastBasePrime.md#the-cost-of-the-other-exponent) on $\log m$ gives $g\le681k^2d$. It follows that
$$
 \log\log H\le 2^{20}k^4m d,\qquad
 \log\log H\le 2^{28}\Delta^{-1}\rho^{-5}d .                             \tag{6}
$$
Indeed if $2d\ge\Delta\rho\log H$ the second follows directly. Otherwise [the radical shares](LeastBasePrime.md#how-much-of-the-radical-each-term-supplies) give $k<3/\rho$, $m<2/(\Delta\rho)$, and $2^{20}\cdot3^4\cdot2<2^{28}$.

The remaining factor $m$ is significant. The bound on $\log m$ does not remove it at the [target rate](BinomialDifferenceUnits.md#the-quantitative-question). The proof uses the exact power $Z^m$ for the discriminant. It does not exploit the lower bound on $a$ in the denominator $U^a$. The finite [arithmetic replay](../scripts/verify_trace_unit_height.py) checks the identities and numerical estimates. The number-field bounds are written proofs.

## Why the full group still costs a factor of m

[Rank and constant record](../research/results/traces.md#rank-cost-of-the-trace-unit-quotient)

In the missing-root case write $S_K$ for the places of $K$ below $S$. The group used above has exact rank
$$
 r=s-|S_K|\ge b(m-1)/2.
$$
Indeed $\psi(z)$ is torsion exactly when some positive power of $z$ belongs to $K$. Equality of its two images forces membership in $K$, since an element of $J$ outside $K$ generates the entire extension of prime degree. Conversely the embeddings agree on $K$. Thus the kernel after tensoring with $\mathbb Q$ is precisely the span of the $S_K$-units. The rank formula follows from the [unit ranks](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=9). The infinite places already contribute the lower bound since $K$ and $J$ are totally imaginary.

There is a second limitation for any subgroup of $L^\times$ containing $\gamma$ and stable under $\operatorname{Gal}(L/M)$. The orbit of $\gamma$ alone has rank exactly $m-1$. In fact the generator $\tau:x\mapsto\xi x$ acts on this orbit. Its product is one by cancellation of the factors in $\gamma=\tau(u)/\tau^{-1}(u)$. Hence the rational span modulo torsion is a cyclic $\mathbb Q[T]$-module killed by $1+T+\cdots+T^{m-1}$ with $T$ acting as $\tau$. It is nonzero by (3). This polynomial is irreducible by Eisenstein after translation by one, proving the assertion. We do not require $\Gamma$ itself to be stable.

For either group of finite rank $r'$ and any basis modulo torsion, the actual constant $c_{11}$ in Proposition 5 and its product of generator heights $\theta'$ satisfy
$$
 c_{11}\theta'\ge\left(\frac{(16\mathrm e q)^3}{52q^2\log(6q)}\right)^{r'}
 \ge q^{r'/2}.
$$
This follows from the same height lower bound used in (5), now in degree $q$, and $\log(6q)\le2\sqrt q$ for $q\ge6$. Even before the prime norm and final logarithm, the log of that prefactor is at least $(m-1)\log m/2$. This is a cost of using the stated inequality with these groups. It gives no lower bound on the height of any solution. A smaller group tailored to one element need not be Galois stable, but a useful bound must also control the heights of its generators independently of $h(P)$.
