# Global points in the cusp disk at level 31

Consider a positive primitive solution of $A^3+B^5=C^{31}$ with $3\mid BC$ and $5\mid AC$. Its parameter is $t=-B^5/A^3$. Let $X/K$ be either first projective line cover at 31, with $K=\mathbf Q(\sqrt5)$. Its genus is six. Above $t=1$ the unique points of widths 1 and 31 are both $K$-rational. Write them as $O,R$, respectively. Any further $K$-point in its residue disk at either place above 11 would force Mordell–Weil rank at least four. [Cusp logarithms](CuspLog31.md) [Genus and monodromy](Level19.md#which-exponent-gives-the-smallest-next-curve)

**The first Frey curve has an explicit equation over $K$. Its Jacobian has torsion group $\mathbf Z/2$, the cusp difference $[O-R]$ has infinite order, and three independent global divisor classes give Mordell–Weil rank at least three.** The intrinsic calculation at 2 also gives absolute simplicity and geometric endomorphism ring $\mathbf Z$. [Cover certificate](verify_cover31.py) · [Independent classes](CuspLog31.md) · [Signed-line descent](Descent31.md) · [Endomorphism calculation](Dyadic31.md#the-two-ordinary-factors-and-the-global-group)

## Identifying the global curve

Set $s=t/(t-1)$ and substitute the plus Frey coordinates $(253125s^2,375s)$ into Milio’s level-31 Gundlach equation. Its primitive integral specialization $P$ has degree 64 in $Y$. Factoring at split primes and reconstructing the coefficients gives $G$ of bidegree $(64,32)$ in $(s,Y)$. Exact multiplication verifies $G G^\sigma=4P$ for all 65 coefficient polynomials. The coefficient-recovery command below writes $G$ in the basis $1,\sqrt5$. [Frey coordinates](CompanionPrym.md#equations-for-the-paired-fibre-at-19) · [Published modular polynomials](https://members.loria.fr/EMilio/modular-polynomials/) · [Exact recovery](recover_cover19.py)

For $F(s,Y)=G(s,253125Y)/253125^{32}$ the binary $Y$-discriminant is
$$
c\,s^{28}(s-1)^{22}H(s)^2,\qquad \deg H=1799,\quad c\in K^\times.
$$
The verifier computes this discriminant modulo 925 split primes in both embeddings. For an exact coefficient bound, first substitute $Y\mapsto2^6Y$. If $M$ bounds the row coefficient sums in both real embeddings, the Sylvester determinant of the two binary partials is bounded coefficientwise by $62!(32M)^{62}$. Undoing the substitution divides the discriminant by $2^{6\cdot32\cdot31}$. The resulting 56,384-bit bound covers every coefficient, including all degrees above 3,648. The modulus has 56,425 bits and exceeds twice the bound. The residual square identity is then checked over $K$. At $\sqrt5=244\bmod1009$ its half has 1,799 distinct roots away from 0 and 1. Each binary fibre there has one double root and all other roots simple. Full degree and the fibre rank test lift these assertions to characteristic zero. The double factor has discriminant of valuation two, so its two branches are unramified over the strictly henselian base. This leaves only $0,1,\infty$ as branch values. [Discriminant and fibre checks](verify_cover19_discriminant.py)

Rigorous complex root continuation along the ordered positive loops at $s=0,1$ gives the Frey pair $(D_{18},W)$ in the positive real embedding and $(D_{12},W)$ in the negative one. The checks take 1,323 and 1,517 outward segments, respectively. These two loops generate the fundamental group of the punctured sphere. The Frey permutations act transitively. A commuting permutation fixes the unique fixed sheet of the order-31 generator and hence fixes every sheet. Riemann existence gives the isomorphism of covers, and its uniqueness descends it to $K$. Thus the smooth normalization of $G$ is the actual first Frey curve. [Generators and loop convention](IsogenyCover.md#the-curves-parametrizing-invariant-lines) · [Riemann existence](https://www2.math.upenn.edu/~harbater/RETppr.pdf) · [Continuation](verify_cover31.py) · [Lean relabelings](IsogenyCover.lean)

## The two reductions above 11

At each place above 11, $G$ reduces to $(s-1)^6$ times an irreducible horizontal factor of bidegree $(58,32)$. In the coordinate $W=Y/s^{10}$ the width-one cusp has $W=3$ for $\sqrt5=4\bmod11$ and $W=4$ for $\sqrt5=7\bmod11$. These values match the two factors used in the point counts. [Reduction check](verify_cover31.py) · [Cusp certificate](verify_cusp31.py)

Over the parameter line with $0,1,\infty$ removed, the smooth genus-two Frey family at 11 has finite étale 31-torsion. The real multiplication extends over that good-reduction locus. The three sections are disjoint modulo 11, and the monodromy group has order prime to 11 since it is a subgroup of $\mathrm{GL}_2(\mathbf F_{31})$. The finite étale line cover hence has smooth tame compactification over each local ring. Indeed at a marked section the ramification is removed by a prime-to-11 root of the local parameter, after which purity gives an étale cover. Over a strictly henselian neighborhood its branches descend to smooth tame charts. The normalized horizontal curves give the good fibres. Each has genus six by the following branch calculation, so it is the positive-genus component on a regular model dominating the plane model and the smooth model. The exceptional components of blowups at closed points are geometrically rational.

Independently, resolving the three marked fibres in each plane equation gives the partitions $1^2 5^6,\ 1^2 3^{10},\ 1\cdot31$ over $s=0,1,\infty$. For each remaining irreducible divisor of the binary discriminant, the discriminant has order two and the binary fibre has a single double root. Over the strictly henselian base, the quadratic factor therefore has two unramified branches. The rational smooth cusp on each irreducible normalization implies geometric irreducibility. Riemann–Hurwitz now gives genus six for both computed curves. [Good reduction of three-point covers](https://www.numdam.org/article/JTNB_2005__17_1_405_0.pdf#page=2)

Write $\tau=1/s$ and $W=\tau^{10}Y$. The two reductions are labeled by the nonzero residue of $W$ at $O$. In each case the chart at $\tau=0$ has a simple nonzero root and a root of multiplicity 31 at zero. A putative Beal solution in this branch selects the toric line at both places above 11, since the two Frobenius eigenvalues are $11$ and $1$ modulo 31. The toric line is the unique direction fixed by the local geometric unipotent, so it specializes to $O$. The same rational parameter $\tau=C^{31}/B^5$ at the two places has $v_{11}(\tau)=31v_{11}(C)\ge31$. [The prescribed line at 11](EvenRightBase.md#the-line-that-remains)

| $W(O)$ | $\#X(\mathbf F_{11^n})$ for $n=1,\ldots,6$ | $\#J(\mathbf F_{11})$ |
| --- | --- | ---: |
| 3 | 14, 126, 1208, 14906, 162274, 1778094 | 2108160 |
| 4 | 10, 138, 1192, 14742, 161500, 1775214 | 1527712 |

The verifier counts normalized branches, including singular plane points and points at infinity. Newton’s identities and reciprocity determine the full degree-12 Frobenius polynomials from these counts. Both are irreducible over $\mathbf Q$. In the resultant whose roots are the ratios of eigenvalues, the only cyclotomic factor in each case is $(X-1)^{12}$. Thus the powers of Frobenius still have twelve distinct conjugate eigenvalues over every finite residue extension. The reduced Jacobians are absolutely simple. A geometric isogeny decomposition in characteristic zero would specialize to one after a finite residue extension. The intrinsic calculation at 2 proves geometric simplicity of $J$ independently. At both places the ramification index is $1<11-1$, so torsion injects under good reduction. The order of the global torsion subgroup therefore divides $\gcd(2108160,1527712)=32$. [Katz, Appendix](https://doi.org/10.1007/BF01394256)

## Why the cusp difference has infinite order

On the $W(O)=3$ reduction, write $f(s,Y)=0$ for the horizontal plane model and $X_0$ for its smooth normalization. The divisor sequence in $\mathbf P^1\times\mathbf P^1$ identifies the plane curve’s $H^1(\mathcal O)$ with $H^2(\mathcal O(-58,-32))$. In its Čech basis $s^{-i}Y^{-j}$, $1\le i<58,\ 1\le j<32$, Frobenius raises to the eleventh power and multiplies by $f^{10}$. Its matrix entry in row $(u,v)$, column $(i,j)$ is $[s^{11i-u}Y^{11j-v}]f^{10}$. The dual residue basis is $s^{i-1}Y^{j-1}ds/f_Y$. Serre duality makes the transpose the Cartier operator on the dualizing space. Normalization gives a surjection on $H^1(\mathcal O)$, hence a Cartier-equivariant injection of the six holomorphic differentials of $X_0$ into that space.

The Hasse–Witt congruence applied to the smooth counts gives the characteristic polynomial $(x^2+9)(x^4+2x^3+6x^2+x+2)$ on those six differentials. On the full 1,767-dimensional dualizing space the two coprime factors of Cartier have kernels of dimensions two and four. Their direct sum is therefore exactly the space of holomorphic differentials. This obtains six explicit regular sections from the plane model. [Hasse–Witt congruence and Cartier duality](https://antsmath.org/ANTSXV/papers/ANTS-XV_costa-harvey-sutherland.pdf)

At $O$ use $s=u^{-1},\ Y=W/u^{10}$. At $R$ use $u=Y^3/s,\ W=Y^{31}/s^{10}$, so $s=W^3/u^{31},\ Y=W/u^{10}$. Multiplication of $f$ by $u^{358}$ or $u^{1798}$, respectively, gives a simple nonzero root $W=3$ or $4$. Hensel expansion gives all sections in each local frame. More explicitly, if $s=W^b/u^a$, $F=u^d f(s,Y)$, the determinant of the coordinate change is $-W^b/u^{a+11}$. A numerator monomial $s^iY^j$ in $s^iY^jds/f_Y$ contributes $u^{d-a-11-ai-10j}W^{bi+j}$ after omitting the common unit $-W^b/F_W$. The first six coefficients at $O$ have rank six.

Let $\omega$ be the canonical bundle of $X_0$ and set $V_O=H^0(\omega^5(-32O)),\ V_R=H^0(\omega^5(-32R))$. Products of five canonical sections span a space of dimension 45, the entire $H^0(\omega^5)$ by Riemann–Roch. Imposing order 32 at each cusp separately gives $\dim V_O=\dim V_R=13$. If $32[O-R]=0$, multiplication by a rational function $h$ with divisor $32R-32O$ would send $V_O$ onto $V_R$. For any nonzero $a,b\in V_O$, both $aV_R$ and $bV_R$ would contain the nonzero section $hab$.

For two computed sections $a,b$, the 26 products with a basis of $V_R$ are independent. Their Taylor coefficients of orders 0 through 100 at $O$ have a 26-by-26 minor of determinant $3\bmod11$. These expansions determine sections of $\omega^{10}$, which has degree 100. Consequently $32[O-R]\ne0$ on the special fibre. The torsion bound therefore proves that the global class $D=[O-R]$ has infinite order. Both the final matrix inverse and the torsion implication can be checked in Lean. [Arithmetic and minor](verify_cusp31.py) · [Torsion implication](IsogenyCover.lean)

## The exact torsion group

At $\sqrt5=59\bmod79$, the width-one cusp has $W=45$ and the reduced Jacobian has order **228,213,032,354**. Its greatest common divisor with the bound 32 from the two places above 11 is two. The signed cover provides a rational class $T$ of order two, hence $J(K)_{\mathrm{tors}}=\langle T\rangle$. The three independent marked classes in $J(K)/2J(K)$ now imply Mordell–Weil rank at least two. [Signed-line descent](Descent31.md#the-signed-lines-and-three-divisor-classes) · [Point counts at 79](verify_torsion31.py)

There are two irreducible horizontal components of bidegree $(64,32)$ in $(s,Y)$. We use the one where the simple nonzero root of the cusp chart $\tau^{364}f(1/\tau,W/\tau^{10})$ is $W=45$. It is geometrically irreducible, as it has a smooth rational cusp. The verifier resolves the three marked fibres and checks the remaining discriminant zeros are unramified double collisions, giving genus six. The same tame good-reduction argument applies to the Frey cover at 79.

To count points, the verifier constructs functions $u,v$ of degrees ten and nine on the normalized curve. For $u=g_0/g_2$ the degree in $s$ of the primitive part of $\operatorname{Res}_Y(f,g_0-Zg_2)$ equals the degree of $u$. The primitive eliminant is the irreducible relation between $s$ and $u$, raised to their function-field index. Interpolation at 33 distinct values of $Z$ recovers its coefficient span since the resultant has degree at most 32 in $Z$. The same argument works for $v$. A recorded irreducible relation $H(u,v)$ of bidegree $(9,10)$ vanishes at 192 distinct smooth geometric points with nonzero denominator. Its pole degree is at most $9\cdot10+10\cdot9=180$, so it vanishes identically. Its $v$-degree proves the projection birational.

For $q=79^r$, $1\le r\le6$, the verifier counts points of the decic on the affine torus modulo $79^4$ using the trace formula. On Teichmüller coordinates put $z=\prod_{j=0}^{r-1}H(x^{79^j},y^{79^j})^{78}$. Then $(1-z)^4$ is the zero indicator modulo $79^4$. Summing its binomial expansion over coordinate roots of unity gives the matrix traces of the powers of $H$ used in the verifier. Adding the boundary and replacing singular rational points by their rational branches gives a unique lift in the genus-six Weil interval. The resulting normalized counts are $74,6384,495092,38956372,3077112614,243087232542$. [Harvey’s trace formula, Theorem 2.1](https://doi.org/10.1007/s40993-022-00398-7)

## A place for computing the descent field

For the chosen factor $G$, at $\sqrt5=9\bmod19$ the first six normalized point counts are
$$22,\ 394,\ 6781,\ 130462,\ 2477172,\ 47080459.$$
The horizontal component is irreducible of degree 32 with the same tame branch partitions. They give genus at least six by Riemann–Hurwitz, and the genus of the good generic curve gives the reverse bound. The verifier constructs a separable map to an irreducible plane decic by polynomial substitution and a nonzero differential at a smooth point. Its normalization has genus at most six. Counting it modulo $19^5$ with boundary and normalization corrections gives the displayed counts. Its fourth Newton coefficient is $143$, a unit modulo 19. In genus at most three the functional equation would make that coefficient divisible by 19 (or zero). Riemann–Hurwitz forces a separable map from genus six to genus at least four to have degree one. Direct counting on the original curve also recovers the first three entries. [Map, counts and Frobenius polynomial](verify_cover31.py)

Write $L=K(\sqrt{-31})$ and let $E/L$ be the degree-31 field of a nonzero covector in the five-dimensional descent module. The chosen place splits in $L$. Frobenius on $J[2]$ has characteristic polynomial
$$
(X+1)^2 h(X)h^*(X),\qquad h=X^5+X^2+1,\quad h^*=X^5+X^3+1.
$$
The two distinct irreducible quintics distinguish the dual summands. Each acts through an element of order 31, so $E/L$ is unramified and inert at each place over this chosen place of $K$. Moreover $v_2(\#J(\mathbf F_{19}))=3$ and $v_2(\#J(\mathbf F_{19^{31}}))=13$. The latter follows from the resultant of the integral Frobenius polynomial with $X^{31}-1$. Since 31 is odd, the 2-primary subgroup over the degree-31 extension splits into its Frobenius-fixed part and its complement. The complement has order $2^{10}$, already accounted for by the two five-dimensional spaces of points of order two. Thus a single nonzero point in either quintic space gives all 31 of its nonzero points by Frobenius. The following construction produces a generator on the quotient by the rational two-torsion point $T$. [Descent module](Descent31.md#the-five-dimensional-module) · [Global ray quotient](Dyadic31.md#the-global-norm-and-ray-class-group)

### A generator on the quotient by $T$

Over $\mathbf F_{19^{31}}=\mathbf F_{19}[a]/(a^{31}+17a^2+5a+17)$ the certificate exhibits a point $W$ on the Jacobian with $W\ne0$, $2W=0$ and $(F^5+F^2+1)W=0$ for Frobenius $F$. The verifier works with the eight sections of $2K_X-7O$ evaluated at 66 points. For the submitted eight-dimensional subspace, its square is a nonzero section times the complete space of twice the base divisor. The equality can be tested by evaluations since the degree is at most 52. The common zero divisor therefore has degree 13 and its doubled class is principal after subtracting twice the base divisor. The class is nonzero by a Riemann–Roch dimension test. The group law verifies the Frobenius relation, giving its full orbit of length 31. [Finite-field certificate](SingerPoint31.json.xz) · [Stock PARI/GP replay](verify_singer_point31.py) · [Khuri–Makdisi's group law](https://arxiv.org/abs/math/0105182)

The prime is good and odd, so the points of order two lift uniquely over the unramified local ring. The image $\overline W$ in $J/\langle T\rangle$ belongs to one of the two five-dimensional summands of $T^\perp/\langle T\rangle$. Indeed Frobenius acts trivially on the scalar quotient and has distinct quintic factors on the two summands. The global point $T$ is singled out locally by its Tate pairings. [Selection of $T$](Descent31.md#the-fourth-scalar-class)

There is an explicit rational function $u$ on this quotient. In the canonical basis of $H^0(2K_X-7O)$ specified by the verifier let $D_0$ be the zero divisor of the first section. For $[D-D_0]\in J$ let $C_D$ be the unique effective divisor in $|2D_0-D-7O|$ wherever this space is a point. On the chart used here $H^0(2D_0-7O-7R-C_D)$ is a line. The ratio of its second coordinate to its first in the fixed product basis of $H^0(2D_0)$ is a $K$-rational function $\alpha$. Set $u(P)=\alpha(P)+\alpha(P+T)$. Its translation invariance makes it a function on the quotient. Both chart denominators are units at the two lifts used. [Riemann–Roch evaluation method, Mascot](https://arxiv.org/abs/1808.03939)

The reduction of $u(\overline W)$ is outside $\mathbf F_{19}$ and has 31 distinct Frobenius conjugates. The entire global summand has exactly 31 nonzero elements. Thus $u(\overline W)$ generates the degree-31 descent field over $L$, up to interchanging the conjugate summands. The verifier computes all 32 coefficients of its monic polynomial modulo $19^4=130321$. The high and low coefficients are
$$X^{31}+52690X^{30}+15338X^{29}+\cdots+109195X+99504.$$
The coefficient field has degree four over $\mathbf Q$. For instance at $\sqrt5=69036$, $\sqrt{-31}=45285$ modulo $19^4$, the nonzero element $-11-2\sqrt5+\sqrt{-31}+9\sqrt{-155}$ reduces to zero, with $\sqrt{-155}=\sqrt5\sqrt{-31}$. The congruence leaves ambiguity even between small coefficients in this basis. The exact polynomial for the pole-coordinate generator is given below. The global Selmer bound remains open. [All coefficients and witnesses](QuotientScalar31.json.xz) · [Quotient verifier](verify_quotient_scalar31.py)

### Exact equations for the signed cover and the descent field

Write $L(D)=H^0(X,\mathcal O_X(D))$. With $\tau=1/s$ at $O$, let $f_i\in L(iO)$ for $7\le i\le13$ have leading term $\tau^{-i}$ and zero coefficients at every other nongap among $0,-7,\ldots,-13$. Put $x=f_7$. Exact linear algebra on the six adjoint differentials computes these functions over $K$. The first six canonical jet orders are $0,\ldots,5$, so the gaps at $O$ are $1,\ldots,6$. The pole orders show that $1,f_8,\ldots,f_{13}$ form a free $K[x]$-basis of the functions regular off $O$. Indeed their powers of $x$ give each nongap exactly once. [Adjoint certificate](CuspLog31.md#exact-regular-differentials)

For the computation, take sections $g,h$ of $2K_X,3K_X$ of order 13 at $O$. The intersection $hL(2K_X)\cap gL(3K_X)$ contains $ghL(13O)$ and has verified dimension eight, equal to $\ell(13O)$. Jets through degree 50 decide equality of its sections since $\deg(5K_X)=50$. Division by $gh$ gives the normalized functions. Their 21 pairwise products for indices $8,\ldots,13$ are computed by matching principal parts and the constant at $O$. Denote by $M_v(x)$ the resulting $7\times7$ matrix of multiplication by $v$.

For six coefficients $c=(c_0,c_7,c_8,c_9,c_{10},c_{11})$ set
$$
v_c=f_{12}+c_0+\sum_{i=7}^{11}c_i f_i,\qquad N_c(x)=\det M_{v_c}(x).
$$
Its only pole is $12O$. Since $x$ has its only pole at $O$ of order seven and both leading terms are one, $N_c$ is monic of degree 12. Determine the monic sextic $h_c$ by matching the coefficients of $N_c$ and $h_c^2$ down to degree six. The six coefficients of $N_c-h_c^2$ are equations over $K$. At a solution with $h_c$ squarefree and $M_{v_c}$ of corank one at each root of $h_c$, the zero divisor of $v_c$ is twice a reduced degree-six divisor $D_c$. Indeed the total length over each root is two, and the fibre of the cokernel has dimension one. Thus there is a single point above it with multiplicity two. It is unramified for $x$, since the quotient by $v_c,x-\alpha$ has length one there.

**The pointed signed cover is the normalization of $y^2=v_{c_T}$ over $K$.** The six exact coefficient triples in the verifier represent $(a+b\sqrt5)/d$. The determinant is checked over $K$ at 13 distinct values of $x$, proving its square identity. At $\sqrt5=9\bmod19$ the coefficient vector reduces to $(3,8,0,6,0,14)$ and
$$h_{c_T}=x^6+12x^5+12x^4+7x^3+10x^2+x+13\pmod{19}.$$
This sextic is squarefree. The Jacobian determinant of the six equations is $9\bmod19$. Indeed the derivative in direction $j$ is the remainder of $\operatorname{tr}(\operatorname{adj}(M_{v_c})\partial_j M_{v_c})$ modulo $h_c$. If the matrix lost two ranks at a root, all six derivatives would vanish there. Invertibility therefore proves the corank condition, also in characteristic zero by specialization. The double cover is étale and has a rational fibre over $O$ by the leading coefficient one. A square root on $X$ would have its sole pole of order six at $O$, a gap. Thus its class is the unique nonzero rational two-torsion point $T$. [Exact coefficients and arithmetic](pole_chart31.gp) · [Verifier](verify_pole_chart31.py)

For the two certified residue classes $P=W,W+T$ above, the same six equations have nonsingular Jacobian and squarefree $h_c$. Their normalized functions are recovered from the existing divisor representatives. If $A\sim D_0+P$, take a section $b$ of $D_0$ with zeros $6O+B$ and the section $f$ with zeros $2A$. The line of sections of $2D_0$ vanishing on $A$ and $B$ gives $g$ with residual divisor $D_c$. Dimension one forces $A,B$ disjoint by Riemann–Roch. The normalized function is $g^2/(fb^2)$. The six-variable polynomial system consequently gives the unique lifts by Hensel's lemma. [Residue classes and translation](verify_quotient_scalar31.py)

Translation by $T$ is also explicit over the field of a single such $P$. Write $B(x)$ for the seven basis coordinates of the 13 monomials of pole orders $0,7,\ldots,18$. A function with coefficient vector $u$ in that space vanishes on $D_c$ precisely when
$$\operatorname{adj}(M_{v_c}) B(x)u=0\pmod {h_c}.$$
At every root the corank-one condition identifies the quotient with evaluation at its point. Impose the same conditions for $T$. At the chosen residue point the sextics have disjoint roots, the combined constraints have rank 12, and the kernel generator has nonzero coefficient of pole order 18. These tests persist on the global lift. The normalized generator $g_P$ has zeros $D_c+D_T+D'$, where $[D'-6O]=P+T$. Thus $v_{P+T}=g_P^2/(v_Pv_T)$, and the verifier checks the full multiplication identity independently on the special fibre. In particular
$$z=c_{11}(P)+c_{11}(P+T)=2[\tau^{-17}]g_P-c_{11}(T)$$
is a rational function of the six coefficients of $P$. Its reduction has degree 31. Translation preserves it, and there are exactly 31 nonzero elements of the selected global summand, so $L(z)=E$ up to the conjugate choice of summand.

This gives an **exact presentation with a specified prime** even before computing a univariate defining polynomial. In the ring over $\mathcal O_{L,\mathfrak p}$ defined by the six equations, localize at the maximal ideal given by the residue coefficients of $W$, with $\mathfrak p$ over $(19,\sqrt5-9)$. The Jacobian criterion makes the local ring étale at the point and regular of dimension one. Its fraction field is the field of the chosen lift. The element $z$ above generates $E$ inside it. In particular a candidate monic degree-31 polynomial $P_0$ is certified by an exact ideal identity. Clear unit denominators and exhibit a multiplier nonzero at the residue point whose product with $P_0(z)$ belongs to the ideal of the six equations. Reduction has degree 31, so any such identity proves minimality. The following certificate extracts the number field. Its localized ray classes determine the outstanding Selmer bound. [Descent conditions on its ideals](Dyadic31.md#the-global-norm-and-ray-class-group)

### The global degree-31 polynomial

**The field $E$ now has an exact univariate defining polynomial over $L=\mathbf Q(\sqrt5,\sqrt{-31})$.** The certificate stores its leading coefficient and 31 remaining coefficients in descending order in the integral basis of the order $\mathbf Z[\sqrt5,\sqrt{-31}]$. Divide by the leading coefficient to obtain the monic polynomial $P$. In that same order, each auxiliary polynomial of degree at most 30 is stored as a common denominator and its 31 numerators in descending order. The lift at 19 suggested the coefficients. The following global identity proves them. [Polynomial and witnesses](DescentField31.json.xz) · [Exact verifier](verify_descent_field31.py)

Let $z$ be a root of $P$. At $(19,\sqrt5-9,\sqrt{-31}-8)$ the polynomial is irreducible and $z$ reduces to the sum of the two $c_{11}$ coordinates above. Each auxiliary polynomial $A$ represents $A(z)/P'(z)$. The witnesses specify $w$, a function $S$ with leading term $2f_{12}$, a function $U$ with leading term $zf_{12}$, and a monic $g\in L(18O)$. In $S$ the $f_{11}$ coefficient is $z$, and in $U$ it is $2w$. On the selected residue fibre, write $a,b$ for the two $c_{11}$ values and $v_1,v_2$ for the two normalized functions. Evaluation gives $a\ne b$, $w=ab$, $S=v_1+v_2$ and $U=bv_1+av_2$. The two zero divisors have disjoint images on the $x$-line.

The verifier proves over $L(z)$ that
$$
(z^2-4w)g^2=v_{c_T}(zSU-U^2-wS^2).
$$
Adjoin the roots $a,b$ of $Y^2-zY+w$ and set $v_1=(aS-U)/(a-b)$ and $v_2=S-v_1$. They are monic of pole order 12, their $f_{11}$ coefficients are $a,b$, and the identity gives $g^2=v_{c_T}v_1v_2$. Their norm polynomials are coprime by the residue check. Since $v_{c_T}$ has even divisor, both $v_i$ have even divisors. Their classes sum to $T$. Under good reduction these two-torsion points specialize to the checked Singer point and its translate. The degree-31 orbit on the quotient thus identifies $L(z)$ with the required descent field.

For the exact identity, evaluate the seven basis coefficients at $x=0,\ldots,5$. Both sides have pole order at most 36 at $O$, so their coefficients as polynomials in $x$ have degree at most five. Clear denominators using a common integral multiple of the derivative of the stored field polynomial $P_0$. Each of the resulting 42 differences is represented by an integral polynomial $H(Z)$ of degree at most 93 over the coefficient order. Let $C$ bound the sum of absolute coefficients of $P_0$ at each complex embedding and $B$ the same sums for every $H$. The verifier obtains a **63,832-bit bound for $C^3B$** by integer arithmetic. For each of the four embeddings of $L$ at 19, $P_0$ has unit leading coefficient and every $H$ vanishes in the quotient by $P_0$ modulo $19^{15959}$.

The Sylvester determinant gives $|\operatorname{Res}(P_0,H)|\le C^{93}B^{31}$ at every complex embedding. At each place over 19, multiplication by $H$ in the rank-31 quotient has all entries divisible by $19^{15959}$, so its determinant has at least 31 times that valuation. Since $19^{15959}>C^3B$, the absolute field norm of this algebraic-integer resultant must be zero. Irreducibility gives $P_0\mid H$ in characteristic zero. This argument certifies all recovered coordinates needed for the field identification independently of any assumption on their heights. The absolute field has degree 124 and its local discriminants at all four bad primes are certified. [Local decompositions and the dyadic modulus](Dyadic31.md#the-absolute-discriminant-and-the-dyadic-modulus)

## A restriction on the bases modulo 31

For an eligible primitive solution, $31\mid C$. Set $e=(-1)^{(A-1)/2}$. At a place above 31 the normalized companion has toric semisimplification $\eta_{eA}\oplus\eta_{eA}\omega_{31}$. The sign is unramified since $31\nmid A$. The prescribed global semisimplification is $1\oplus\omega_{31}$, and $\omega_{31}$ is nontrivial on inertia at this split place. Matching the unramified constituent forces $eA$ to be a square modulo 31. Together with $A^3+B^5=0\bmod31$ this gives
$$
eA\bmod31\in\{1,5,25\},\qquad B^5\equiv-e\pmod{31}.
$$
For each fixed sign this excludes 15 of the 30 nonzero pairs allowed by the power equation. [Local torus sign](EvenRightBase.md#toric-splitting-at-a-common-parameter) · [Lean residue check](IsogenyCover.lean)

## An alternative uniqueness criterion

The tangent calculation for the three independent marked classes already proves uniqueness throughout either cusp disk if the rank is three. A larger Mordell–Weil group would require controlling its additional logarithms. [Explicit rank-three criterion](CuspLog31.md)

At one place above 11 an integral regular differential annihilating $\log J(K)$ and nonvanishing modulo 11 at $O$ would isolate $O$ in its whole residue disk. The Beal application permits a weaker certificate. In integral bases at both places, let $w\in\mathbf Z_{11}^{12}$ be the two Abel–Jacobi tangent vectors in the common coordinate $\tau$. Let $L$ be the $\mathbf Q_{11}$-span of the paired logarithms of $J(K)$, intersected with $\mathbf Z_{11}^{12}$. For a second global point $P$ with the same nonzero rational $\tau$ at both places and $v_{11}(\tau)=n\ge1$, termwise integration gives

$$\log([P-O])/\tau\ \equiv\ w\pmod{11^n}.$$

Indeed all later terms contain $\tau^{k-1}/k$ for $k\ge2$, of valuation at least $n$. Thus $w\notin L+11^{31}\mathbf Z_{11}^{12}$ would exclude every eligible primitive parameter. Equivalently, one integral linear functional vanishing on every global logarithm and taking a value on $w$ of valuation below 31 would suffice. A unit value excludes a second rational parameter throughout the paired residue disk. [Chabauty with a rational parameter over a number field, Mourão](https://arxiv.org/abs/1111.5506)

A concrete route is to bound the Mordell–Weil rank by descent. If the bound matches the rank of known divisor classes, their paired logarithms span the global space. One can then test its position against $w$ to the required precision. A rank bound of eleven guarantees that some annihilator exists in the twelve-dimensional space. Its value on $w$ still needs to be checked. The signed-line descent bounds the rank by $2+\dim\ker\Lambda$, where $\Lambda$ tests local conditions on classes in one degree-31 field over $K(\sqrt{-31})$. Before localization their dimension is at least ten. The condition at 2 is now a ray-class conductor test. Bounding the kernel by nine and testing the tangent remain open. All four scalar classes are attained, and a one-dimensional kernel gives the rank-three criterion directly. [Ray class group](Dyadic31.md#the-global-norm-and-ray-class-group) · [Fourth scalar class](Descent31.md#the-fourth-scalar-class) Finiteness of $X(K)$ gives isolation in some sufficiently small disk without specifying its depth. [Remaining global descent](Descent31.md#why-the-remaining-descent-needs-local-conditions)

## Reproduce

Download the published level-31 Gundlach archive for $\sqrt5$. [Milio’s data page](https://members.loria.fr/EMilio/modular-polynomials/)

The verifier checks its SHA-256, regenerates the horizontal equations, resolves their ramification, counts their normalized points and checks the canonical sections and product minor. The quotient-scalar check also requires PARI/GP on the path, or its executable supplied with `--gp`. From the repository root run the following commands with the downloaded archive.

~~~sh
uv run --python 3.12 verify_cover31.py /tmp/PolQ5Gundlach-31.tar.gz --workers 6
uv run --python 3.12 recover_cover19.py /tmp/PolQ5Gundlach-31.tar.gz --level 31 > /tmp/IsogenyCover31.json
uv run --python 3.12 verify_cusp31.py /tmp/PolQ5Gundlach-31.tar.gz --lean-minor /tmp/CuspMinor31.lean
uv run --python 3.12 verify_torsion31.py /tmp/PolQ5Gundlach-31.tar.gz
uv run --python 3.12 verify_canonical31.py /tmp/PolQ5Gundlach-31.tar.gz
uv run --python 3.12 verify_logs31.py /tmp/PolQ5Gundlach-31.tar.gz
uv run --python 3.12 verify_signed_torsion31.py /tmp/PolQ5Gundlach-31.tar.gz
uv run --python 3.12 verify_quotient_scalar31.py /tmp/PolQ5Gundlach-31.tar.gz
uv run --python 3.12 verify_pole_chart31.py /tmp/PolQ5Gundlach-31.tar.gz
uv run --python 3.12 verify_pole_chart31.py /tmp/PolQ5Gundlach-31.tar.gz --secant
uv run --python 3.12 verify_descent_field31.py /tmp/PolQ5Gundlach-31.tar.gz --local-fields --orders
uv run --python 3.12 verify_selmer_bound31.py
lake env lean -j1 /tmp/CuspMinor31.lean
lake env lean -j1 IsogenyCover.lean
~~~
