# Effective Mordell for the binomial units and the quartic descent

[Difference ratio](../research/results/abc.md#uniform-height-for-binomial-difference-units) · [Prime growth](../research/results/abc.md#least-largest-base-prime-at-positive-radical-exponent) · [Quartic estimate](../research/results/abc.md#mordell-for-quartic-traces) · [Curve models](../research/results/abc.md#shafarevich-for-the-cyclic-curve) · [Lean](../lean/MordellUnits.lean)

The implications below take the cited MIT-checked statements as external inputs. Use natural logarithms and the absolute logarithmic Weil height $h$. The bounds here are independent of the [abc argument](AbcPowerSlots.md). Their point is the dependence on the individual bases and exponents. The absolute abc cutoff already implies very large constant bounds on the reduced Beal domain.

## A genus zero application

Let $N=U^a,V^k,Z^m$ be a primitive positive sum in nonunit powers with freely varying reduced exponents, $k\le m$. Use [the usual signed order](BinomialUnitHeight.md#the-field-used-for-the-estimate) $V^k-\varepsilon N=\delta Z^m$. Write $H$ for the largest term, $d=\log\operatorname{rad}U$, $G=d+\log(km)>2$. Define
$$
 \alpha^k=\varepsilon N,\quad \zeta\text{ primitive of order }k,\quad
 F_j=V-\zeta^j\alpha,\quad x^m=F_1/F_0,\quad y^m=F_2/F_0.
$$
For any choices of roots, and $\xi$ primitive of order $m$, put
$$
 t=(y-1)/(x-1),\qquad B=(x-\xi)/(1-\xi x).
$$
The argument through (1) and the recovery of $H$ also allows any integer $N>1$ in the signed equation with $d=\log\operatorname{rad}N$, retaining primitivity and the two companion powers. We claim for $u=t$ or $B$ that
$$
 \log(1+h(u))\le 2^{422}+2^{57}G.                                      \tag{1}
$$
In particular for $m>k$ the [difference-ratio question](BinomialDifferenceUnits.md#the-quantitative-question) holds with $b=1,C_0=2^{425}$ since $d\ge\log2$ and $\log k\le k$. There is no missing-root assumption.

Use the Siegel half of [EffectiveMordellSharp.AllDegrees](https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html#EffectiveMordellSharpProvedB), with the [exact definitions](https://math.mit.edu/~drew/alpoge-anon-claude/project-06/logs/EffectiveMordellSharp.lean) of `Type'` and `fieldTerm`. For $u,1-u$ units away from a finite set $S$ of finite places of a field $L$ of degree $n$, the point $(u,1/(u(u-1)))$ is integral there on
$$
                    X(X-1)Y-1=0.
$$
This primitive linear polynomial in $Y$ is geometrically irreducible, of total degree three and coefficient heights zero. Over the algebraic numbers its field is the rational function field in $X$. The smooth completion is the projective line, whose Riemann–Roch dimension is $\deg D+1$ for $\deg D\ge0$. Exactly $0,1,\infty$ are poles of at least one coordinate, so $2g+n_{\rm poles}=3>2$. It follows that
$$
 h(u)\le3^{2^{420}}\left(\frac{\sum_{v\in S}\log Nv}{n}
         +\frac{\log|\Delta_L|}{n}+(1+\log n)^{2^{55}}\right).           \tag{2}
$$

Use $L=\mathbb Q(\zeta,\alpha,x,y)$ for $t$ or $\mathbb Q(\zeta,\alpha,x,\xi)$ for $B$. Both degrees are at most $(km)^2$. In the first field the [difference argument](BinomialDifferenceUnits.md#the-two-units) gives units over $kU$ for any $m$, by taking roots of the three $F_j$ with the prescribed ratios. In the second, $F_1/F_0\ne1$ ensures the denominators are nonzero. Away from $kmU$, if $x$ has a pole, the numerator and denominator of $B$ have equal order, as do those of
$$
                1-B=(1+\xi)(1-x)/(1-\xi x).
$$
Here $1+\xi$ is a unit by separable reduction of $\mu_m$ and $m>2$. Otherwise $x^m-1=(1-\zeta)\alpha/F_0$ has valuation at most zero and hence zero. Thus $x$ cannot reduce to $1,\xi,\xi^{-1}$. Both ratios are units.

Take $S$ over $kmU$ in either field. Its normalized contribution is at most $G$. The [discriminant comparison](BinomialUnitHeight.md#the-field-used-for-the-estimate) applies to both fields. Outside $kmU$ at most one binomial factor is a nonunit and its order is divisible by $m$ by the exact product. Taking the indicated roots is unramified there. Only primes dividing $km$ can be wild since the cyclotomic parts are unramified elsewhere and adjoining roots of orders prime to residue characteristic is tame. Thus the normalized discriminant costs at most $G+2\log n$. Since $\log n\le2G$, the bracket in (2) is at most $2(4G)^{2^{55}}$. Taking logarithms gives (1).

## The least of the largest base primes

The inverse $x=(B+\xi)/(1+\xi B)$ and $V/\alpha=(x^m-\zeta)/(x^m-1)$ each cost at most $\log 2$ in height, by the projective triangle inequality. Primitivity gives $k h(V/\alpha)=\log\max(V^k,N)$. Hence
$$
 \log H\le \log 2+k(\log2+m(\log2+h(B)))\le4km(1+h(B)).
$$
It follows from (1) that $\log\log H\le2^{423}+2^{58}G$. Use the [earlier signed exponent bound](LeastBasePrime.md#the-cost-of-the-other-exponent) $\log m\le680k^2d$. Thus $G\le1361k^2d$ and $\log\log H\le2^{424}k^2d$.

Write $\rho=\log\operatorname{rad}(UVZ)/\log H$ and choose $U$ whose largest prime $P_*$ is smallest among the three. By the [prime estimate and partition](LeastBasePrime.md), $d\le P_*\log4<2P_*$. If $2d\ge\rho\log H$, use $\log\log H\le\log H\le2d/\rho$. Otherwise $\rho\log H\le d+2\log H/k$ gives $\rho k<4$. Since $0<\rho\le1$, both cases give
$$
 \boxed{\log\log H\le2^{429}\rho^{-2}P_*}.
$$
This removes the concentration parameter and holds even without minimality. The right hand side need not be small.

Using the [reduced degree estimate](PrimeDegreeLattice.md#consequence-for-the-triple-logarithm) on the three-power domain gives a sharper alternative. Here $\log m\le300k(d+\log k)$, with the fourth-power and square exclusion as in that proof. Thus $G\le301 k(d+\log k)$. When $\rho k<4$ use $d+\log k\le2P_*+\log(4/\rho)$. The other case already gives $\log H\le 4P_*/\rho$. In either case
$$
 \log\log H\le2^{423}+2^{70}\rho^{-1}(P_*+\log(4/\rho)).
$$

## A smaller field for the quartic descent

Assume positive integers $V^4+WY^2=Z^m=H$, $Z$ even, $W$ squarefree, $\gcd(V,WY)=1$, $m\ge7$ an odd prime. Then $V,Y,W$ are odd and $W\equiv7\bmod8$. No class-number condition is required. Put $s^2=-W$, $E=\mathbb Q(s)$, $b^m=f=V^2+sY$, $c=Z/b=\bar b$, $t=b+c\ne0$. In this section $x=b/c$ and
$$
 w=(b-c)/(st),\qquad x=(1+sw)/(1-sw).
$$
By the [factor valuations](QuarticTraceUnits.md#fixing-the-field) the two valuations of $f$ at two are $1,mv_2(Z)-1$ in some order. Hence $[E(b):E]=m$. The fixed field of complex conjugation contains $t,w$ and has degree $m$ over $\mathbb Q$. The ideal gcd of $f,\bar f$ is $(2)$, and at both embeddings $|f|=|\bar f|=\sqrt H$. Consequently $m h(x)=\tfrac12\log H-\log2$. Also $h(x)\le h(w)+\tfrac12\log W+\log2$.

Write $l=(m-1)/2$, $a^2=2t$. Expanding $b^m+c^m=2V^2$ gives the point
$$
 \left(\frac{2^{l+1}V}{a t^l}\right)^2
   =g(w),\qquad g(T)=\sum_{j=0}^l {m\choose 2j}(-W)^jT^{2j}.
$$
The field $L=\mathbb Q(t,w,a)$ has degree at most $D=2m$. The polynomial has degree $m-1$, with simple roots by the invertible fractional linear substitution from $X^m+1$ (the root $-1$ goes to infinity). Its coefficient height sum is $A=\sum_{j=0}^l\log{m\choose 2j}+l(l+1)\log W/2$.

For a convenient discriminant bound enlarge to $E(b,a)$ of degree at most $4m$. Away from $2mW$ the orders of $f$ are multiples of $m$, so adjoining $b$ is unramified. At such a prime, if $t$ is a nonunit then both $b,c$ are units by coprimality of $f,\bar f$. The cofactor $(b^m+c^m)/(b+c)$ reduces to $m c^{m-1}$, a unit. Thus $t$ has even order and adjoining $a$ is unramified. Only two and $m$ can be wild. The [local different estimate](BinomialUnitHeight.md#the-field-used-for-the-estimate) and monotonicity of root discriminants in towers give $\log|\Delta_L|\le D Q$ where $Q=\log(2mW)+2\log(4m)$.

Apply [EffectiveMordellSharp.Special](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#EffectiveMordellSharpProvedA), [Superelliptic](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/EffectiveMordellSharp.lean), with $N=2$ and $l\ge3$. This yields
$$
 \log H\le\log4+2m\left((15mD)^{2\cdot10^8D}(1+A+DQ)
               +(15mD)^{4\cdot10^{15}D}+\tfrac12\log W+\log2\right).
$$
This is linear in $\log W$ at fixed $m$. At seven, $D=14$ and $g(T)=1-21WT^2+35W^2T^4-7W^3T^6$. The relaxed point at [95](QuarticCompanions.md#why-the-forced-input-escapes) still qualifies. This argument does not force $W\mid Y$.

## What Shafarevich controls

[EffectiveShafarevich](https://math.mit.edu/~drew/alpoge-anon-claude/project-02/index.html#EffectiveShafarevichProved) gives a [small plane model](https://math.mit.edu/~drew/alpoge-anon-claude/project-02/logs/EffectiveShafarevich.lean) of degree at most $8g-8$ for a smooth proper geometrically integral curve of genus $g\ge2$ with good reduction outside $S$. Our [four-point construction](CyclicCoverReduction.md#the-factor-and-its-three-inertia-actions) establishes that reduction condition for the primitive abelian factor of the Jacobian. It does not supply a smooth proper model of the curve at each such prime. Even with those models we would need to recover the marked parameter from unmarked plane models. For the fixed genus-two curve $Y^2=\Phi_{14}(X)$ the degree-six plane model already has coefficient heights zero and good reduction of its smooth completion outside $2,7$ by separable reduction. A model bound alone gives no point-height estimate there.

## Verification

`lake build MordellUnits` checks the cubic and ratio identities, the height compression and the smaller-$k$ numerical implication, and the seventh-power sextic calculation. The field arguments, the genus and pole count, and the imported mathematical results are written inputs. The external Lean projects were not built here.
