# The four conic factors and their symmetry quotients

For **every** pair of distinct odd primes $p,q$, the minimum positive genus of a geometric automorphism quotient of the smooth projective curve
$$
C_{p,q}:\qquad y^q=\frac{x^p-1}{x^p+1}
$$
is $(p-1)(q-1)/4$. The minimum is attained. The same lower bound applies to every twist obtained from the integer powers.

## The twist from the actual terms

Let $M_1+M_2=M_3$ be a positive primitive equality in three nonunit powers. Write $M_\nu=d_\nu z_\nu^2$ with $d_\nu$ squarefree and $z_\nu>0$. The $d_\nu$ are pairwise coprime, so $D=\operatorname{sf}(M_1M_2M_3)=d_1d_2d_3$. Choose distinct terms $i,j$ admitting distinct odd prime whole exponents $p,q$. Write $k$ for the remaining slot and $(A_1,A_2,A_3)=(d_1,d_2,-d_3)$. Put
$$
 \alpha^2=-A_i/A_k,\qquad \beta^2=-A_j/A_k,\qquad
 K=\mathbb Q(\alpha,\beta),\qquad (U,V,W)=(\alpha z_i,\beta z_j,z_k).
$$
Then $U^2+V^2=W^2$. The signs include all choices of height slot. A rational square root adds no extension. The degree is at most four and $K$ is unramified away from $2D$, since each quadratic radicand has square class supported on $D$ up to sign.

Over $K$ parametrize the conic by
$$
 [U:V:W]=[2mn:m^2-n^2:m^2+n^2].
$$
The two roots of the $i$th coordinate are $0,\infty$ on the $t=m/n$ line and those of the $j$th coordinate are $1,-1$. These are four distinct harmonic marks. Their ordered linear-factor ratios on the original point are
$$
 t=\frac{W+V}{U}=\frac mn,\qquad
 h=\frac{V}{W+U}=\frac{m-n}{m+n}=\frac{t-1}{t+1}.
$$
Indeed $(W+V)(W-V)=U^2$, so $t+t^{-1}=2W/U$ and $t-t^{-1}=2V/U$. This also recovers the projective coordinates. Changing the sign of $\alpha$ sends $(t,h)$ to $(-t,1/h)$, and changing the sign of $\beta$ sends it to $(1/t,-h)$. Nonvanishing of $U,V,W$ gives $W\ne\pm U,\pm V$ and keeps the point off all six geometric marks, including $t=\pm\sqrt{-1}$ from the third coordinate.

At every finite place $v$ of $K$ above $\ell\nmid2D$, use the integer-valued ideal valuation. Both scaling constants are units and primitivity allows at most one of $U,V,W$ to have positive valuation. If $\ell\mid z_i$, $W+V$ and $W-V$ cannot both vanish in the residue field. Their valuations are $0,2v_\ell(z_i)$ in some order by their product. If $\ell\nmid z_i$, both are units. The identical argument for $(W+U)(W-U)=V^2$ gives the **full** valuations
$$
 |v(t)|=v_\ell(z_i)=\tfrac12 v_\ell(M_i),\qquad
 |v(h)|=v_\ell(z_j)=\tfrac12 v_\ell(M_j).
$$
At a prime of $z_i$, $v(t)>0$ precisely when $W+V$ vanishes modulo $v$. At a prime of $z_j$, $v(h)<0$ precisely when $W+U$ vanishes. This includes $\ell=p,q$ outside $2D$ and arbitrary repeated prime factors. Since the $p$th root of $M_i$ has square class $d_i$, write it as $d_i b_i^2$. Then $z_i=d_i^{(p-1)/2}b_i^p$, giving $|v(t)|=p\,v_\ell(b_i)$ here. Likewise $|v(h)|=q\,v_\ell(b_j)$. At places over $2D$ the exact expressions are $v(W+V)-v(U)$ and $v(V)-v(W+U)$, with the displayed scaling constants retained.

Take $S$ to contain the infinite places, the places above $2D$ and prime ideals generating the class group of $K$. For instance all prime ideals of norm at most the Minkowski bound suffice for the last step. The field and these places are computable from the allocation alone, with only finitely many allocations and orderings for fixed $D$. The fractional ideals of $t,h$ in $\mathcal O_{K,S}$ are $p$th and $q$th powers. Their ideal roots are principal there. Consequently, for $\xi,\upsilon\in K^*$ and $S$-units $\epsilon,\eta$ on this same point,
$$
 t=\epsilon\xi^p,\qquad h=\eta\upsilon^q,\qquad
 \eta\upsilon^q=\frac{\epsilon\xi^p-1}{\epsilon\xi^p+1}.
$$
This gives a $K$-point on a twist of $C_{p,q}$, identified over the algebraic closure by $x=\epsilon^{1/p}\xi$, $y=\eta^{1/q}\upsilon$. The unit classes are taken modulo their respective powers and can depend on the point and the labels. Ratios can have denominators away from $S$ to the full depths just computed. [Earlier individual factor ideals](ConicPowerFactors.md#the-six-linear-factors-at-one-primitive-parameter) · [Minkowski bound, Theorem 7.1.2](https://wstein.org/books/ant/ant/ch_classgroup.html)

The transfer uses exact addition, the third square class and the two selected whole powers. The **third whole exponent** gives an additional requirement on the reconstructed primitive integer coordinate. An odd label $s$ gives $z_k=d_k^{(s-1)/2}b_k^s$, and a fourth power gives $d_k=1$ and $z_k=b_k^2$. At $\ell\mid z_k$ outside $2D$, $t$ and $U$ are units, so $v(t^2+1)=v_\ell(z_k)$ by $t^2+1=2tW/U$. A converse would have to recover this remaining power, positivity and primitive integral coordinates from a point on a twist. The third label may repeat either selected label or be four. The transfer requires two distinct odd labels on distinct terms, regardless of which term is even.

## The full geometric automorphism group

Work over $\overline{\mathbb Q}$. The projection onto $x$ has degree $q$, totally ramified at the $2p$ simple zeros and poles $x^p=\pm1$ and unramified elsewhere. A simple zero ensures the Kummer cover is connected. Consequently the map to $t=x^p$ has degree $pq$, with indices $p,p,q,q$ at $0,\infty,1,-1$, respectively. Riemann–Hurwitz for the $x$ projection gives $2g-2=-2q+2p(q-1)$, hence $g=(p-1)(q-1)$. Interchanging the projection gives $x^p=(1+y^q)/(1-y^q)$, of degree $p$ over the $y$-line. The bihomogenized equation is smooth in $\mathbb P^1\times\mathbb P^1$. Its zeros and poles over finite $x$ are simple, its nonzero finite $y$ fibres away from the poles are smooth by the $y$ derivative, and over $x=\infty$ there are $q$ simple roots of $y^q=1$. [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)

The rotations $N=\mu_p\times\mu_q$ act on the two coordinates. Two commuting involutions
$$
 a(x,y)=(-x,1/y),\qquad b(x,y)=(1/x,-y)
$$
preserve the equation since both primes are odd. On $x^p$ they act by $t\mapsto-t$ and $t\mapsto1/t$. Thus they generate a Klein four group $V_4$ disjoint from $N$. Conjugation by $a$ inverts the $q$-rotation and fixes the $p$-rotation, and $b$ does the reverse. This gives $4pq$ automorphisms.

To prove completeness set $m=\min(p,q)$, $n=\max(p,q)$. Let $F$ be the function field of the curve and $F_0$ the rational subfield of the degree-$m$ coordinate projection. If an automorphism carried $F_0$ to a different subfield $F_1$, the index $[F:F_0F_1]$ would divide the prime $m$. Index $m$ would give $F_0F_1=F_0$ and then $F_1=F_0$ by their equal indices. Hence the two rational subfields would generate $F$, giving $g\le(m-1)^2$ by Castelnuovo–Severi. Here $g=(m-1)(n-1)>(m-1)^2$. Thus **every** automorphism descends to this same projective line. [Poonen, Proposition 2.1](https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2007/0014/0004/MRL-2007-0014-0004-a014.pdf#page=3)

The branch set of that projection is $\mu_{2n}$. After an embedding in $\mathbb C$, any Möbius transformation preserving the set preserves its unit circle, the unique generalized circle through any three of its points. Its permutation preserves or reverses cyclic order and is determined by the image of one vertex and this choice of direction. This action on the set is faithful, so there are at most $4n$ base transformations. The kernel has at most $m$ elements by the degree of the projection. The visible group attains $4mn$ and hence is the full group
$$
 \operatorname{Aut}(C_{p,q})=N\rtimes V_4\simeq D_p\times D_q,
 \qquad |D_j|=2j.
$$

## Minimum positive quotient genus

If $J\le\operatorname{Aut}(C_{p,q})$ meets $N$ nontrivially, it contains the entire $p$- or $q$-rotation group, since the two primes are distinct. Its quotient is dominated by the rational quotient by that group and has genus zero.

Otherwise $J$ injects into $V_4$, and each nonidentity element is an involution. Every involution $nv$ over $v\in\{a,b,ab\}$ with $n\in N$ is conjugate to $v$. Indeed $v(n)=n^{-1}$, so its unique square root $s$ in the odd-order $N$ satisfies $v(s)=s^{-1}$ and $svs^{-1}=nv$.

Each of these involutions has exactly two fixed points on the smooth projective model.

- For $a$ the fixed points are $(0,-1),(\infty,1)$.
- For $b$ they are $(1,0),(-1,\infty)$.
- For $ab:(x,y)\mapsto(-1/x,-1/y)$, both coordinates must lie in $\{i,-i\}$, where $i^2=-1$. The map $(t-1)/(t+1)$ fixes each of $i,-i$. For each of the two choices of $x$, exactly one $y$ satisfies $y^q=x^p$, since odd powers permute this pair.

In characteristic zero the total ramification contribution for the $J$-quotient is the sum of the fixed-point counts over its nonidentity elements. Thus
$$
 2g-2=|J|(2g_J-2)+2(|J|-1),\qquad g_J=\frac{g}{|J|}.
$$
The positive genera are exactly $g,g/2,g/4$, attained by the identity group, an involution, and $V_4$. In particular the minimum grows with the two primes, on every geometric twist. Restricting to quotients defined over the coefficient field cannot lower this geometric minimum. The calculation leaves arbitrary maps to other curves, Jacobian factors and the arithmetic of the original integer point open. No counterexample or exponent range is excluded.

Lean checks the cleared conic identities, homogeneous branch symmetries and the last genus calculation. The exact homogeneous-coordinate replay checks the two ratios and every candidate fixed point over $\mathbb Q(i)$ for all odd exponent residues modulo four. The full group and quotient classification have the written proof above. [Lean checks](../lean/FourConicFactorQuotients.lean) · [Exact replay](../scripts/verify_four_conic_factor_quotients.py)
