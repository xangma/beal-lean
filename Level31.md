# Global points in the cusp disk at level 31

Consider a positive primitive solution of $A^3+B^5=C^{31}$ with $3\mid BC$ and $5\mid AC$. Its parameter is $t=-B^5/A^3$. Let $X/K$ be either first projective line cover at 31, with $K=\mathbf Q(\sqrt5)$. Its genus is six. Above $t=1$ the unique points of widths 1 and 31 are both $K$-rational. Write them as $O,R$, respectively. Whether $O$ is the only global point in its residue disk above 11 remains open. [Genus and monodromy](Level19.md#which-exponent-gives-the-smallest-next-curve)

**On the two curves obtained from Milio’s published level-31 equation modulo 11, both Jacobians are geometrically simple and $32[O-R]$ survives on one.** These are exact computations on explicit finite-field curves. If the tabulated polynomial gives the Frey isogeny correspondence, it follows that $D=[O-R]$ has infinite order in $J(K)$ for $J=\operatorname{Jac}(X)$, and every nonzero abelian quotient over $K$ has positive rank. Milio and Robert recover the coefficients by numerical interpolation. An independent identification of the level-31 specialization with the Frey cover, such as the one at level 19, remains open here. [Arithmetic verifier](verify_cusp31.py) · [Milio–Robert, §3.3](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/modular_hilbert.pdf#page=18) · [Level-19 identification](Level19.md)

## The two reductions above 11

Use $s=t/(t-1)$. The plus Frey surface gives symmetric Gundlach coordinates $(253125s^2,375s)$. The symmetric modular equation for these invariants parametrizes cyclic isogeny kernels for both coefficient primes above 31. We specialize the published table at these coordinates. Each coefficient prime gives 32 lines in its rank-two torsion over $\mathbf F_{31}$. The primitive norm has degree 64 in $Y$. Its reduction modulo 11 has vertical factor $(s-1)^{12}$ and two distinct irreducible horizontal factors of bidegree $(58,32)$ in $(s,Y)$. The factors are distinct and separable in $Y$, which gives 64 distinct generic values. The real multiplication defines the two covers over $K$, and conjugation exchanges them. Under the modular identification, this assigns the two horizontal function fields to the two places of each cover above 11. [Frey coordinates](CompanionPrym.md#equations-for-the-paired-fibre-at-19) · [Milio–Robert, §4.1 and Proposition 4.3](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/modular_hilbert.pdf#page=23)

Over the parameter line with $0,1,\infty$ removed, the smooth genus-two Frey family at 11 has finite étale 31-torsion. The real multiplication extends over that good-reduction locus. The three sections are disjoint modulo 11, and the monodromy group has order prime to 11 since it is a subgroup of $\mathrm{GL}_2(\mathbf F_{31})$. The finite étale line cover hence has smooth tame compactification over each local ring. Indeed at a marked section the ramification is removed by a prime-to-11 root of the local parameter, after which purity gives an étale cover. Over a strictly henselian neighborhood its branches descend to smooth tame charts. With the modular identification, the normalized horizontal curves give the good fibres.

Independently, resolving the three marked fibres in each plane equation gives the partitions $1^2 5^6,\ 1^2 3^{10},\ 1\cdot31$ over $s=0,1,\infty$. For each remaining irreducible divisor of the binary discriminant, the discriminant has order two and the binary fibre has a single double root. Over the strictly henselian base, the quadratic factor therefore has two unramified branches. The rational smooth cusp on each irreducible normalization implies geometric irreducibility. Riemann–Hurwitz now gives genus six for both computed curves. [Good reduction of three-point covers](https://www.numdam.org/article/JTNB_2005__17_1_405_0.pdf#page=2)

Write $\tau=1/s$ and $W=\tau^{10}Y$. The two reductions are labeled by the nonzero residue of $W$ at $O$. In each case the chart at $\tau=0$ has a simple nonzero root and a root of multiplicity 31 at zero. A putative Beal solution in this branch selects the toric line at both places above 11, since the two Frobenius eigenvalues are $11$ and $1$ modulo 31. The toric line is the unique direction fixed by the local geometric unipotent, so it specializes to $O$. The same rational parameter $\tau=C^{31}/B^5$ at the two places has $v_{11}(\tau)=31v_{11}(C)\ge31$. [The prescribed line at 11](EvenRightBase.md#the-line-that-remains)

| $W(O)$ | $\#X(\mathbf F_{11^n})$ for $n=1,\ldots,6$ | $\#J(\mathbf F_{11})$ |
| --- | --- | ---: |
| 3 | 14, 126, 1208, 14906, 162274, 1778094 | 2108160 |
| 4 | 10, 138, 1192, 14742, 161500, 1775214 | 1527712 |

The verifier counts normalized branches, including singular plane points and points at infinity. Newton’s identities and reciprocity determine the full degree-12 Frobenius polynomials from these counts. Both are irreducible over $\mathbf Q$. In the resultant whose roots are the ratios of eigenvalues, the only cyclotomic factor in each case is $(X-1)^{12}$. Thus the powers of Frobenius still have twelve distinct conjugate eigenvalues over every finite residue extension. The reduced Jacobians are absolutely simple. A geometric isogeny decomposition in characteristic zero would specialize to one after a finite residue extension. Under the stated identification this would prove geometric simplicity of $J$. At both places the ramification index is $1<11-1$, so torsion injects under good reduction. The order of the global torsion subgroup would therefore divide $\gcd(2108160,1527712)=32$. [Katz, Appendix](https://doi.org/10.1007/BF01394256)

## Why the cusp difference has infinite order

On the $W(O)=3$ reduction, write $f(s,Y)=0$ for the horizontal plane model and $X_0$ for its smooth normalization. The divisor sequence in $\mathbf P^1\times\mathbf P^1$ identifies the plane curve’s $H^1(\mathcal O)$ with $H^2(\mathcal O(-58,-32))$. In its Čech basis $s^{-i}Y^{-j}$, $1\le i<58,\ 1\le j<32$, Frobenius raises to the eleventh power and multiplies by $f^{10}$. Its matrix entry in row $(u,v)$, column $(i,j)$ is $[s^{11i-u}Y^{11j-v}]f^{10}$. The dual residue basis is $s^{i-1}Y^{j-1}ds/f_Y$. Serre duality makes the transpose the Cartier operator on the dualizing space. Normalization gives a surjection on $H^1(\mathcal O)$, hence a Cartier-equivariant injection of the six holomorphic differentials of $X_0$ into that space.

The Hasse–Witt congruence applied to the smooth counts gives the characteristic polynomial $(x^2+9)(x^4+2x^3+6x^2+x+2)$ on those six differentials. On the full 1,767-dimensional dualizing space the two coprime factors of Cartier have kernels of dimensions two and four. Their direct sum is therefore exactly the space of holomorphic differentials. This obtains six explicit regular sections from the plane model. [Hasse–Witt congruence and Cartier duality](https://antsmath.org/ANTSXV/papers/ANTS-XV_costa-harvey-sutherland.pdf)

At $O$ use $s=u^{-1},\ Y=W/u^{10}$. At $R$ use $u=Y^3/s,\ W=Y^{31}/s^{10}$, so $s=W^3/u^{31},\ Y=W/u^{10}$. Multiplication of $f$ by $u^{358}$ or $u^{1798}$, respectively, gives a simple nonzero root $W=3$ or $4$. Hensel expansion gives all sections in each local frame. More explicitly, if $s=W^b/u^a$, $F=u^d f(s,Y)$, the determinant of the coordinate change is $-W^b/u^{a+11}$. A numerator monomial $s^iY^j$ in $s^iY^jds/f_Y$ contributes $u^{d-a-11-ai-10j}W^{bi+j}$ after omitting the common unit $-W^b/F_W$. The first six coefficients at $O$ have rank six.

Let $\omega$ be the canonical bundle of $X_0$ and set $V_O=H^0(\omega^5(-32O)),\ V_R=H^0(\omega^5(-32R))$. Products of five canonical sections span a space of dimension 45, the entire $H^0(\omega^5)$ by Riemann–Roch. Imposing order 32 at each cusp separately gives $\dim V_O=\dim V_R=13$. If $32[O-R]=0$, multiplication by a rational function $h$ with divisor $32R-32O$ would send $V_O$ onto $V_R$. For any nonzero $a,b\in V_O$, both $aV_R$ and $bV_R$ would contain the nonzero section $hab$.

For two computed sections $a,b$, the 26 products with a basis of $V_R$ are independent. Their Taylor coefficients of orders 0 through 100 at $O$ have a 26-by-26 minor of determinant $3\bmod11$. These expansions determine sections of $\omega^{10}$, which has degree 100. Consequently $32[O-R]\ne0$ on the special fibre. With the modular identification, this and the torsion bound give infinite order for the global $D$. Both the final matrix inverse and the torsion implication can be checked in Lean. [Arithmetic and minor](verify_cusp31.py) · [Torsion implication](IsogenyCover.lean)

## An alternative uniqueness criterion

At one place above 11 an integral regular differential annihilating $\log J(K)$ and nonvanishing modulo 11 at $O$ would isolate $O$ in its whole residue disk. The Beal application permits a weaker certificate. In integral bases at both places, let $w\in\mathbf Z_{11}^{12}$ be the two Abel–Jacobi tangent vectors in the common coordinate $\tau$. Let $L$ be the $\mathbf Q_{11}$-span of the paired logarithms of $J(K)$, intersected with $\mathbf Z_{11}^{12}$. For a second global point $P$ with the same nonzero rational $\tau$ at both places and $v_{11}(\tau)=n\ge1$, termwise integration gives

$$\log([P-O])/\tau\ \equiv\ w\pmod{11^n}.$$

Indeed all later terms contain $\tau^{k-1}/k$ for $k\ge2$, of valuation at least $n$. Thus $w\notin L+11^{31}\mathbf Z_{11}^{12}$ would exclude every eligible primitive parameter. Equivalently, one integral linear functional vanishing on every global logarithm and taking a value on $w$ of valuation below 31 would suffice. A unit value excludes a second rational parameter throughout the paired residue disk. [Chabauty with a rational parameter over a number field, Mourão](https://arxiv.org/abs/1111.5506)

A concrete route is to bound the Mordell–Weil rank by descent. If the bound matches the rank of known divisor classes, their paired logarithms span the global space. One can then test its position against $w$ to the required precision. A rank bound of eleven guarantees that some annihilator exists in the twelve-dimensional space. Its value on $w$ still needs to be checked. Neither the required global bound nor this last comparison is established here. Finiteness of $X(K)$ gives isolation in some sufficiently small disk without specifying its depth.

## Reproduce

Download the published level-31 Gundlach archive for $\sqrt5$. [Milio’s data page](https://members.loria.fr/EMilio/modular-polynomials/)

The verifier checks its SHA-256, regenerates the horizontal equations, resolves their ramification, counts their normalized points and checks the canonical sections and product minor. From the repository root run the following commands with the downloaded archive.

~~~sh
uv run --python 3.12 verify_cusp31.py /tmp/PolQ5Gundlach-31.tar.gz --lean-minor /tmp/CuspMinor31.lean
lake env lean -j1 /tmp/CuspMinor31.lean
lake env lean -j1 IsogenyCover.lean
~~~
