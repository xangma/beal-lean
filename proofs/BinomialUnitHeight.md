# A height bound with quadratic dependence on the larger companion exponent

[Research record](../research/results/binomial.md#quadratic-companion-cost-for-three-powers) · [Construction of the units](BinomialDifferenceUnits.md) · [Stronger bound under a class condition](GlobalRootHeight.md) · [Open estimate](../research/results/abc.md#uniform-height-for-binomial-difference-units)

The later [conjugate comparison](TraceUnitHeight.md) improves (1) with $n$ replaced by its worst-case upper bound $k^2m^2$ when $m>4$. The actual degree in (1) remains useful for smaller fields.

## Bound for all reduced exponents

Choose any one term $N=U^a$ of a primitive positive three-power sum with nonunit bases. Write the companions $V^k,Z^m$ in order $k\le m$, with independent exponents reduced to four or odd primes. Let $H$ be the largest term, $d=\log\operatorname{rad}U$, and $g=d+\log k+\log m$. All logarithms are natural.

**Theorem.** In every placement, without a hypothesis on power classes,
$$
 \boxed{\log\log H\le256\,n g\le256\,k^2m^2\log(km\operatorname{rad} U).}       \tag{1}
$$
Here $n$ is the degree over $\mathbb Q$ of the field of two chosen roots defined below. At fixed $k$ and support of $U$ the explicit dependence on $m$ drops from [cubic](LeastBasePrime.md#the-cost-of-the-other-exponent) to $m^2\log m$. In particular
$$
 \log\log H\le 2^{18} k^4 m^2 d,\qquad
 \log\log H\le 2^{27}\Delta^{-2}\rho^{-6}d,                            \tag{2}
$$
where $\rho=\log\operatorname{rad}(UVZ)/\log H$ and $\Delta$ is the fraction of this log radical outside its largest contributor. The second inequality improves the power of $\Delta^{-1}$ from three to two at the expense of a larger numerical constant.

## The field used for the estimate

Use $V^k-\varepsilon N=\delta Z^m$ with $(\varepsilon,\delta)=(+,-),(+,+),(-,+)$ when $H=N,V^k,Z^m$ respectively. Take $\alpha^k=\varepsilon N$, a primitive $k$th root of unity $\zeta$, $K=\mathbb Q(\zeta,\alpha)$ and $F_i=V-\zeta^i\alpha$. Set
$$
 x^m=A=F_1/F_0,\quad y^m=B=F_2/F_0,\quad t=(y-1)/(x-1),\quad
 E=K(x,y),\quad b=[K:\mathbb Q],\quad e=[E:K].
$$
We can choose any pair of roots. We have $b\le k^2$, $e\le m^2$, $n=be$. Adjoining all $m$th roots of unity is unnecessary for the estimate. For $m>k$ prime with a [missing root](BinomialDifferenceUnits.md#degree-and-recovery-under-a-missing-root), rank two forces $e=m^2$ by extending scalars to $K(\mu_m)$. In rank one write $B=c^m A^j$ in $K$ and take $y=c x^j$, giving $e=m$ by the same degree comparison. If both roots exist in $K$ choose them there for $e=1$.

Take $S$ to consist of infinity and the places of $E$ over $kU$. The [difference argument](BinomialDifferenceUnits.md#the-two-units) works unchanged for equal exponents and $m=4$. In detail, multiply $1,x,y$ by an $m$th root of $F_0$ in a further field. The pair differences of the resulting algebraic integers divide $\alpha(\zeta^i-\zeta^j)$ up to sign. They are therefore units away from $kU$, so $t$ and $1-t$ are $S$-units in $E$.

Put $D=ng$. We first show
$$
 \log|\Delta_E|\le n(g+2\log n)\le5D,                                  \tag{3}
$$
where $\Delta_E$ is the absolute field discriminant. Away from $kmU$ both polynomials for $\zeta,\alpha$ have separable reduction. At most one $F_i$ has nonzero valuation there, and $\prod_i F_i=\delta Z^m$ makes its valuation divisible by $m$, including for $\delta=-1$. For $A,B$ one can remove powers of a uniformizer and adjoin roots of local units. These are [unramified extensions](https://math.mit.edu/classes/18.785/2025/LectureNotes10.pdf#page=6) by separable reduction and Hensel lifting. At a prime over $U$ away from $km$ the cyclotomic extension is unramified and adjoining $\alpha$ over it has ramification index dividing $k$ since the field contains $\zeta$. Here $A,B$ are units reducing to one, so adjoining $x,y$ again gives unramified extensions. Thus only primes over $km$ can be wild.

For a place $\mathfrak q$ over a rational prime $\ell$ let $e_{\mathfrak q}$ be its ramification index. The [local different bound](https://math.mit.edu/classes/18.785/2019fa/LectureNotes12.pdf#page=9) is $e_{\mathfrak q}-1+v_{\mathfrak q}(e_{\mathfrak q})$ with integral valuation. After weighting by residue degrees and multiplying by $\log\ell$, the first part contributes at most $n\log\ell$ at $\ell$. The second part is zero in the tame case and at most $n\log n$ in total at each wild prime, since $v_\ell(e_{\mathfrak q})\log\ell\le\log n$. At most two rational primes divide $km$, and $\log n\le2g$. This proves (3).

## Counting places

Write $s=|S|\ge2$ and $T=1+\omega(U)$. We have $T!\le\operatorname{rad} U$ by ordering the primes and $(T!)^2\ge T^T$ by pairing opposite factors. Thus $T\log T\le2d$, $T\le3d$, and $s\le n(T+1)\le2nT\le6nd$. For any finite set of rational primes the sum of the log norms of all places over them is at most $n$ times the sum of their logarithms.

We need $s\log n$ to be linear in $D$. Above infinity and $k$ there are at most $2n$ places. Elsewhere in $S$ the reduction of $\zeta$ has exact order $k$, so $\log k\le\log N\mathfrak q$. Hence
$$
 s\log k\le 2n\log k+nd .
$$
For $s\log e$ the places at infinity and over $km$ cost at most $6n\log m$ in total. At any remaining place, $x,y$ reduce to $m$th roots of unity.

* If either reduction differs from one, its order is $m$ for prime $m$ and at least two for $m=4$. In both cases $\log m\le2\log N\mathfrak q$. The contribution of such places to $s\log e$ is at most $4nd$.
* If both reduce to one, there is at most one such place above each given place of $K$. Indeed each of $X^m-A$ and $X^m-B$ has a unique root reducing to one in an algebraic closure of the completion, and that root lies in the completion by Hensel lifting. Every embedding inducing such a place has to give those same values to the two generators. This costs at most $b\omega(U)\log e\le3nd$ since $\log e\le e$.

It follows that $s\log n\le4n\log k+6n\log m+9nd$. In particular,
$$
\begin{aligned}
 2(s+3)\log(16ns)
 &\le 5s(\log32+2\log n+\log T)\\
 &\le5n(46d+8\log k+12\log m)\le230D .
\end{aligned}                                                         \tag{4}
$$
Here $s\log32\le24nd$ and $s\log T\le4nd$. Using only $s\le6nd$ inside the first line would introduce a product of $d$ and $\log m$.

## Applying the unit equation bound

Let $h$ be absolute logarithmic height, $P_S$ the largest norm of a finite place in $S$, and $\log^* u=\max(1,\log u)$. Use the [class number and regulator bound, Lemma 3.1](https://arxiv.org/pdf/2310.09704v1#page=7) and [Győry, Lemma 1](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=9) for the following bounds.
$$
 h_E R_E\le |\Delta_E|^{1/2}(\log^*|\Delta_E|)^{n-1},
 \qquad R_S\le h_E R_E\prod_{\mathfrak q\in S_f}\log N\mathfrak q.
$$
By (3), $\log(5D)=\log5+\log n+\log g\le4g$ since $g\ge\log18$. Thus $\log(h_E R_E)\le7D$. The sum of finite log norms is at most $n(d+\log k)\le D$, giving $\log P_S\le D$ and $\log R_S\le8D$.

Apply [Győry–Yu as stated in Győry, Theorem A (2.1)](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3) to $t+(1-t)=1$ with coefficient bound enlarged to four. By (4),
$$
 h(t)<4(16ns)^{2(s+3)}P_S(1+\log^*R_S/\log^*P_S)R_S
 \le4\exp(247D),\qquad \log(1+h(t))\le248D .
$$
The parenthesis costs at most $8D$ in the logarithm.

Finally set $z=1/(x-1)$ and $\lambda=1+\zeta$. Then
$$
 (z+t)^m-z^m=\lambda((z+1)^m-z^m).
$$
The first two coefficients after cancellation cannot both vanish since $t\ne0,1$. The [polynomial height calculation](GlobalRootHeight.md#recovering-the-scale) uses only $m\ge3$ and gives $h(z)\le4m^2(1+h(t))$. We recover $A=((z+1)/z)^m$ and $V/\alpha=(A-\zeta)/(A-1)$. Primitivity gives $k h(V/\alpha)=\log\max(V^k,N)\ge\log H-\log2$. As in that calculation, $\log H\le25k m^3(1+h(t))$. Since $\log(25k m^3)\le5g$, this proves (1).

## Radical concentration

By [the signed polynomial estimate](LeastBasePrime.md#the-cost-of-the-other-exponent), $\log m\le680 k^2d$. Thus $g\le681k^2d$ using $d+\log k\le k^2d$. Substitution gives the first inequality in (2). If $2d\ge\Delta\rho\log H$, the second follows directly from $\log\log H\le2d/(\Delta\rho)$. Otherwise $d<\rho\log H/3$ and the two companions contribute at most $2\log H/k$, giving $k<3/\rho$. The $V$-term contributes at most $(1-\Delta)\rho\log H$. This leaves more than $\Delta\rho\log H/2$ on $Z$, so $m<2/(\Delta\rho)$. Now $2^{18}\cdot3^4\cdot2^2<2^{27}$ gives (2).

The loss of $m^2$ in (1) can be an actual field degree. The [square control](BinomialDifferenceUnits.md#arithmetic-control) realizes it in a relaxed equation. The argument uses $N$ through its support and valuations, so it does not exploit the full third exponent. It still leaves the [uniform estimate](BinomialDifferenceUnits.md#the-quantitative-question) open as $\Delta$ shrinks. The [finite checks](../scripts/verify_binomial_difference_units.py) test residue orbits and arithmetic constants. The estimates here are written proofs.
