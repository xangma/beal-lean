# Inertia and abelian quotients of the four-factor conic curve

Let $p<q$ be distinct odd primes. On the smooth projective curve
$$
 C:\qquad \eta y^q=\frac{\epsilon x^p-1}{\epsilon x^p+1}
$$
over a number field $K$, suppose $\epsilon,\eta$ are units at a place above $p$. Let $F/K$ be finite and suppose some place $w$ above that place has absolute ramification index prime to $q$. **Every abelian quotient $J(C)_F\twoheadrightarrow A$ satisfies $(q-1)\mid 2\dim A$.** Every nonconstant $F$-map from $C_F$ to a smooth projective curve of positive genus has target genus a positive multiple of $(q-1)/2$.

For a primitive three-power equality, choose any two terms with the indicated whole labels. Their square classes and that of the third term give a field $K$ of degree at most four, unramified away from $2D$ for $D=\operatorname{sf}(XYH)$. The ordered factor ratios give $t=\epsilon\xi^p$ and $(t-1)/(t+1)=\eta\upsilon^q$, with $\epsilon,\eta$ units away from the fixed set $S$ of the conic construction. Thus $(\xi,\upsilon)\in C(K)$. If $p$ is outside the rational primes below the finite places of $S$, then **every** $[F:K]<q$ qualifies, in every sign and parity placement. More generally, $q\nmid[F:K]$ suffices, since at a fixed place of $K$ above $p$ the sum of the local ramification indices times the residue degrees is $[F:K]$. [Conic transfer and the choice of $S$](FourConicFactorQuotients.md#the-twist-from-the-actual-terms)

## The local field and the two components

Work in a fixed algebraic closure of $F_w$. A finite unramified extension contains both $\mu_q$ and a $q$th root of $\eta$ by splitting the two residue polynomials and lifting their simple roots. Next adjoin $\zeta_p$ and then a $p$th root of $\epsilon$. These two degrees divide $p-1$ and $p$, respectively, the latter because the $p$th roots of unity are now present. The resulting local field $L$ still has $q\nmid e(L/\mathbb Q_p)$, even when adjoining $\epsilon^{1/p}$ is wildly ramified. Over $L$ put $X=\epsilon^{1/p}x$, $Y=\eta^{1/q}y$, and $f(X)=(X^p-1)/(X^p+1)$, so $Y^q=f(X)$.

Put $\pi=\zeta_p-1$ and use an integer-normalized valuation on $L$. Then $a=v_L(\pi)=e(L/\mathbb Q_p)/(p-1)$ is prime to $q$. The valuation of $\rho$ with $\rho^q=\pi$ requires a ramification index divisible by $q$. Since $\mu_q\subset L$, the extension $M=L(\rho)$ is cyclic and totally tamely ramified of degree $q$. Write $\tau(\rho)=\zeta_q\rho$ for a generator. The residue action of $\tau$ is trivial.

The zeros $X=\zeta_p^i$ and poles $X=-\zeta_p^i$ form two clusters. On the base use the two projective coordinates
$$
 u=(X-1)/\pi,\qquad v=(-X-1)/\pi .
$$
The closure of $\pi(u+v)=-2$ in $\mathbb P^1\times\mathbb P^1$ over $\mathcal O_L$ has special fibre the two lines $u=\infty$ and $v=\infty$. At their intersection, $s=1/u$ and $t'=1/v$ give $(2s+\pi)(2t'+\pi)=\pi^2$. Thus this is a nodal model, allowing thickness greater than one. On each affine line the $p$ branch sections have distinct reductions $(\zeta_p^i-1)/\pi\equiv i$ for $0\le i<p$, by expansion of $(1+\pi)^i$. Each line carries $p$ marks and the node. This is the stable marked base, also after base change to $M$.

The normalization in the degree-$q$ cover is semistable over $M$. To check the precise Kummer criterion, use the polynomial radicand $(X^p-1)(X^p+1)^{q-1}$ obtained by multiplying $Y$ by $X^p+1$. It has split branch points, exponents $1,q-1$, unramified infinity, covering degree prime to the residue characteristic, and generic genus $g=(p-1)(q-1)\ge2$. Its two component valuations over $L$ are $pa,(q-1)pa$. Both are multiples of $q$ over $M$. These are all the vertices of the stable marked base. [Bouw–Wewers, Theorem 3.4 and Proposition 4.5](https://arxiv.org/pdf/1211.4459#page=18)

On the $u$-line use $z_+=Y/\rho^p$. The monic polynomial
$$
 \frac{(1+\pi u)^p-1}{\pi^p}
   =\prod_{i=0}^{p-1}\left(u-\frac{\zeta_p^i-1}{\pi}\right)
$$
reduces to $u^p-u$, and the denominator $(1+\pi u)^p+1$ reduces to $2$. On the $v$-line use $z_-=1/(\rho^pY)$, since $f(-X)=1/f(X)$. The two normalized geometric components consequently have equations
$$
 \bar z_+^q=(u^p-u)/2,\qquad \bar z_-^q=(v^p-v)/2 .
$$
Each is connected by a simple zero of its radicand. Its $p$ simple zeros and its pole of order $p$ at the node are all totally ramified, so Riemann–Hurwitz gives genus $(p-1)(q-1)/2$ on each. There is one point above infinity on each component. Their genera sum to the generic genus. The genus formula for a connected semistable fibre therefore gives a tree with one edge and no graph cohomology. In the expanded model retaining the original $X$-line, its residual cover $\bar Y^q=((X-1)/(X+1))^p$ has rational normalization: write $(X-1)/(X+1)=z^q$, $\bar Y=z^p$ and use $\gcd(p,q)=1$. This central component is a rational bridge. [Generic genus](FourConicFactorQuotients.md#the-full-geometric-automorphism-group) · [Kummer components](https://arxiv.org/pdf/1211.4459#page=18)

## Inertia on the full cohomology

Take the **$q$-adic** coefficient field and let $V=H^1_{\mathrm{\acute et}}(C_{\overline{F_w}},\mathbb Q_q)$. This auxiliary Tate prime differs from the residue characteristic $p$. For the semistable model over $M$, cospecialization identifies the first cohomology of the geometric special fibre with $V^{I_M}$. The normalization sequence identifies that cohomology with the direct sum from the two components, since the graph is a tree. Its dimension is $2g$, so $I_M$ acts trivially on the whole $V$. The marked base descends to $L$, its normalization is functorial, and cospecialization commutes with the resulting $\operatorname{Gal}(M/L)$-action. [Bouw–Wewers, Proposition 2.8 and proof of Theorem 2.4](https://arxiv.org/pdf/1211.4459#page=10) · [Normalization sequence in Lemma 2.7](https://arxiv.org/pdf/1211.4459#page=9)

On the two component function fields $\tau$ fixes $u,v$ and multiplies **each** of $\bar z_+,\bar z_-$ by $\bar\zeta_q^{-p}$. If the second coordinate is taken as $\rho^pY$ instead, it has the inverse multiplier and the reciprocal radicand. Each action generates the full deck group, whose quotient is its projective coordinate line. On the component Jacobian the sum of the deck operators is pullback after norm to that line, hence zero. Over $\mathbb Q_q$ a fixed vector would therefore satisfy $qv=0$ and vanish. Both summands have zero fixed space.

Because $M/L$ is totally ramified, a lift of $\tau$ in $I_L\subseteq I_{F_w}$ acts on $V$ with exact order $q$ and no fixed vector. The image of $I_L$ is precisely this cyclic group. Its generator satisfies $\Phi_q$, irreducible over $\mathbb Q_q$ by Eisenstein applied to $\Phi_q(1+T)$. The full characteristic polynomial is
$$
                   \Phi_q(T)^{\,2(p-1)} .
$$
This calculation exhibits the required subgroup of the inertia image of the original twist over $F_w$.

More explicitly, $L/F_w$ is Galois by construction. For any $\sigma$ over $F_w$ write $\sigma(\zeta_p)=\zeta_p^h$ with $1\le h<p$. The unit $\sigma(\pi)/\pi$ reduces to $h$, a $q$th power in $\mathbb F_p^*$ since $\gcd(p-1,q)=1$. Hensel's lemma and $\mu_q\subset L$ give all its $q$th roots in $L$. Thus $M/F_w$ is also Galois. For $\sigma$ in inertia put $\sigma(\epsilon^{1/p})/\epsilon^{1/p}=\zeta_p^k$ and $\lambda=\overline{\sigma(\rho)/\rho}$, so $\lambda^q=h$ in the residue field. Inertia fixes $\eta^{1/q}$. On each tail, writing $a_0$ for $u$ or $v$, the action on its functions is
$$
             a_0\longmapsto (a_0+k)/h,\qquad
             \bar z_\pm\longmapsto\lambda^{-p}\bar z_\pm .
$$
Indeed the new numerator of $a_0$ is $\zeta_p^k\pi a_0+\zeta_p^k-1$ on both charts. Together with the direct sum above this describes the inertia action on all $H^1$. The possible translations depend on the $p$th root twist. The element over $L$ has $h=1$, $k=0$ and $\lambda=\bar\zeta_q$ on every twist.

## Dimensions over the field of definition

For a surjection $J(C)_F\twoheadrightarrow A$, pullback on rational $q$-adic first cohomology embeds $H^1(A)$ equivariantly into $H^1(J(C))\simeq V$. Its restriction to the displayed inertia element is a vector space over $\mathbb Q_q[T]/(\Phi_q)$. Thus $q-1$ divides $2\dim A$. For a nonconstant $F$-map to a smooth projective curve $B$, pushforward onto $J(B)$ is surjective because its composite with pullback is multiplication by the degree. This proves the asserted genus divisibility for arbitrary such maps.

At fixed $D$, the finitely many choices of $S$ exclude only finitely many smaller labels. A target of independently bounded positive dimension $h$ over an allowed field would force $q\le 2h+1$. The marked point supplies no such target. Its third whole-power condition is on the primitive coordinate recovered from $t^2+1=2tW/U$ in the conic chart. The inertia calculation applies to every indicated unit twist without that condition. It excludes small targets in the stated fields and leaves the existence of three-power equalities open. Fields ramified to a multiple of $q$ at every eligible place require a separate argument. [Third coordinate on the original point](FourConicFactorQuotients.md#the-twist-from-the-actual-terms)
