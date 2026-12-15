# A linear unit cost in the cubic exponent bound

[Exponent record](../research/results/cubic-units.md#linear-unit-cost-for-the-cubic-exponent) · [Checks](../scripts/verify_cubic_unit_lattice.py) · [Including targets divisible by three](CubicRadicalCutoff.md)

Let $N,V,Z>1$ be pairwise coprime integers with
$$
 V^3-\varepsilon N=\delta Z^m,\qquad m\ge5\text{ prime},\quad
 \varepsilon,\delta\in\{1,-1\}.
$$
Take **any** prime $q$ with $3\nmid v_q(N)$. Define
$$
 F=\mathbb Q(\sqrt[3]N),\quad R=\log\epsilon,\quad
 H=\tfrac13\log\max(N,V^3),\quad X=\tfrac13\log N,\quad
 T=10+\log m,\quad \lambda=v_q(N)\log q/\log N ,
$$
where $\epsilon>1$ is the positive fundamental unit of $F$. Here $R$ is the ordinary regulator, since the signature is $(1,1)$. Write $h_F$ for the class number and $h$ for absolute logarithmic height.

**Theorem.** If $3\nmid Z$ and $m\nmid h_F$, then
$$
                 \boxed{m\le 4\cdot10^7\,R\,T^2/\lambda.}              \tag{1}
$$
One can replace $R$ by $\log|g|$ for any ordinary unit of real absolute value greater than one. The [earlier estimate](CubicRamifiedPrimeBound.md) has a smaller numerical constant but pays a quadratic cost in the largest of $1,R/3,\log q$. We will control the product of two heights by changing the generators together. The argument does not require a new small fundamental unit.

## A basis in at most three dimensions

We give the geometric detail also used in the [three-generator argument](CubicRadicalCutoff.md). Let a full Euclidean lattice have rank $n=2$ or $3$. There is a basis $b_i$ with Gram–Schmidt vectors $b_i^*$ of lengths $r_i$ such that
$$
 b_i=b_i^*+\sum_{j<i}\mu_{ij} b_j^*,\qquad
 |\mu_{ij}|\le1/2,\quad r_{i+1}\ge r_i/\sqrt 2 .
$$
Indeed take a shortest nonzero vector. It is primitive and extends to a basis by integer elimination. Project to its orthogonal complement, which gives a lattice by projecting that basis. Continue recursively and adjust lifts by integer multiples of earlier vectors in reverse order. In each projection a lift of the next shortest vector with parallel component at most $r_i/2$ has length at least $r_i$. This gives even $r_{i+1}^2\ge3r_i^2/4$.

Consequently $\prod\|b_i\|\le 2\det L$ for lattice $L$, since the squared ratios to the orthogonal lengths are bounded in order by $1,1+2/4,1+(2+4)/4$. In rank two the factor is at most $1.25$. If final coordinates lie in $w\mathbb Z$ with $w>0$ and $v=(0,\ldots,0,mw)$ belongs to the lattice, the coefficients in $v=\sum c_i b_i$ satisfy
$$
                         |c_i|\le5m .                                  \tag{2}
$$
At the first nonzero final coordinate, the orthogonal length is at least $w$ because previous vectors have zero final coordinate. Subsequent lengths are at least $w/2$. All coefficients of $v$ in the orthogonal basis are bounded by $2m$ and earlier ones vanish. Back substitution gives bounds $2m,3m,4.5m$ in reverse order. This controls the logarithmic coefficient cost even when $H$ is enormous.

## Applying the basis to the norm

Put $\alpha=\varepsilon\sqrt[3]N$, $f=V-\alpha$ and $W=f^3/(\delta Z^m)$. We use the [norm identity and ideal calculation](CubicRamifiedPrimeBound.md#one-identity-at-two-places), which give
$$
 W=\epsilon^t y^m,\qquad \mathrm N y=1,\quad y\in F^\times,\qquad
 h(W)\le2(H+\log2)\le 4H .
$$
Here $H\ge (m-1)\log2/3$ and $w=H/m>1/6$. The finite valuations above $Z$ make $y,\epsilon$ independent. For $a,b\in\mathbb Z$ represent $\epsilon^a y^b$ by the lattice vector
$$
               (R(a-bt/m),\, wb).
$$
The determinant is $Rw$. Raising the represented number to $m$ gives $\epsilon^{ma-bt} W^b$. Thus its height is at most $(1/3)|R(a-bt/m)|+4|wb|$, hence at most five times the vector length. Every nonzero vector has length at least $1/6$ since $R\ge0.2$ by [Bérczes et al., Lemma 3.1](https://arxiv.org/pdf/2310.09704#page=7).

Take the basis above. The corresponding independent numbers $z_1,z_2$ have norm one and are positive at the real place. Write $W=z_1^{c_1}z_2^{c_2}$ and put $A_i=20\|b_i\|$. Then
$$
 |c_i|\le5m,\qquad A_i\ge\max(3,h(z_i)),\qquad
 A_1A_2\le500 RH/m .                                                    \tag{3}
$$
At the unique place above $q$ they are units reducing to cube roots of unity because $q$ is totally ramified and their norms equal one. Moreover for $\ell=\log q$,
$$
 \ell/3\le h(z_i^3-1)\le3h(z_i)+\log2\le A_i .
$$
Indeed $z_i^3\ne1$ and the depth is at least $1/3$ with local weight one. The last inequality uses $5\|b_i\|$ for the height and $\|b_i\|\ge1/6$.

## Two local estimates

We retain the [comparison at the two places](CubicRamifiedPrimeBound.md#bounds-independent-of-the-unknown-phases), with the following changes for the new basis. Write $D=H-X$. Then $\lambda H\le D+v_q(W-1)\ell$ by $f^3-\delta Z^m=-3V\alpha f$. At $D>4$ we have $0<|\log W|\le8e^{-D}$.

If both coefficients are nonzero the parameter $b'=|c_1|/(3A_2)+|c_2|/(3A_1)$ is at most $2m$. For opposite real logarithmic contributions use [Laurent's estimate, Lemma 3.1](https://www.numdam.org/item/10.5802/jtnb.1055.pdf#page=9), inverting bases as needed. The numbers generate the cubic field, and $A_i$ dominate the absolute real logarithms divided by three. Thus $D\le5+17.9\cdot3^4 A_1 A_2 T^2$. For contributions of the same sign or a single term, any active $z_i$ satisfies $|\log z_i|\le|\log W|$. At $D>4$ this gives $|1-z_i|\le24e^{-D}$ and $D\le\log24+3(A_i+\log2)$, which suffices too.

At $q$, [Bugeaud–Laurent, Théorème 3](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4) applies with residue order at most three and degree divided by residue degree equal to three. Use the two absolute exponents, inverting bases and multiplying by a local unit to write the difference. The maximum of $\log b'+\log\ell+0.4$, $10\ell/3$ and $10$ is at most $T\max(1,\ell)$. Hence
$$
 v_q(W-1)\ell\le24\cdot2\cdot3\cdot3^4 A_1 A_2 T^2
              \max(1,\ell)^2/\ell^3
 \le 24\cdot2\cdot3\cdot3^4\cdot3.1 A_1 A_2 T^2.
$$
If a coefficient vanishes, the other has absolute value $1$ or $m$ because the coordinate gcd is preserved under a basis change and the original pair was $(t,m)$ with $m$ prime. Thus the active base reduces to one and the binomial argument of the earlier proof gives $v_q(W-1)\ell\le3(A_i+\log2)+\ell$.

Together $\lambda H\le40000 A_1A_2T^2$, which proves (1) with room in the constant. The [extension](CubicRadicalCutoff.md) handles class number divisors, arbitrary cube factors and $3\mid Z$ at a higher numerical cost.
