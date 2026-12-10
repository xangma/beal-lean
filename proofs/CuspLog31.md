# A primitive solution at exponent 31 would force rank at least four

Let $X/K$ be the first Frey line cover, $K=\mathbf Q(\sqrt5)$, and $J=\operatorname{Jac}(X)$. Write $O,R$ for the cusps of widths 1 and 31, $U_5$ for the sum of the two unramified points above $s=0$, and $K_X$ for the canonical class. The three global classes
$$
D=[O-R],\qquad H=[K_X-10O],\qquad U=[2O-U_5]
$$
are independent modulo torsion. **If $P\in X(K)$ is distinct from $O$ and reduces to $O$ at either place above 11, then $D,H,U,[P-O]$ are independent modulo torsion.** This proves that rank three suffices to exclude every positive primitive solution of $A^3+B^5=C^{31}$ with $3\mid BC$ and $5\mid AC$. Such a solution gives a point in both disks and has nonzero $\tau=1/s=C^{31}/B^5$. [Frey identification and forced disk](Level31.md) · [Logarithm verifier](../scripts/verify_logs31.py)

## The tangent calculation

Use the Abel map near $6O$ on $\operatorname{Sym}^6 X$. The first six Taylor coefficients of the six regular differentials at $O$ form an invertible matrix modulo 11 at both places. Thus $H^0(K_X-6O)=0$ on the special fibre. The Abel map is étale there by the cotangent evaluation map, and $h^0(6O)=1$ by Riemann–Roch. For a divisor near $6O$ use the coefficients of its monic polynomial in the parameter $\tau$, in increasing order below the leading term. These are integral local coordinates at the origin of $J$. For $5O+P$ the polynomial is $T^5(T-\tau(P))$, so the normalized tangent for a unit displacement has coordinates $(0,0,0,0,0,-1)$. [Abel map and tangent spaces, Milne, *Jacobian Varieties*](https://www.jmilne.org/math/xnotes/JVs.pdf)

Let $n=\#J(\mathbf F_{11})$ at the indicated place. Each entry below is the first digit of $\log(nD)/11$, $\log(nH)/11$ or $\log(nU)/11$ in these coordinates.

| $\sqrt5\bmod11$ | $n$ | $D$ | $H$ | $U$ | Four-row determinant |
|---:|---:|---|---|---|---:|
| 4 | 2,108,160 | $(4,0,10,4,6,0)$ | $(3,3,8,8,4,9)$ | $(3,0,4,10,2,0)$ | 9 |
| 7 | 1,527,712 | $(7,7,1,8,2,0)$ | $(7,4,3,9,0,0)$ | $(4,6,6,5,2,3)$ | 10 |

The determinant uses those three rows and the cusp tangent in coordinates $0,1,2,5$. If $v_{11}(\tau(P))=m\ge1$, dividing $\log([P-O])$ by $11^m$ multiplies the displayed tangent modulo 11 by the unit $\tau(P)/11^m$. All higher terms in the integral of a regular differential have valuation at least $jm-v_{11}(j)>m$ for $j\ge2$. Thus either nonzero determinant proves the stated independence over $\mathbf Q_{11}$ and hence over $\mathbf Q$ modulo torsion. The signed-line descent gives $\operatorname{rank}J(K)\le2+m_\lambda$, where $m_\lambda$ is the middle Selmer dimension. All four scalar classes are attained by global points. **It suffices to show $m_\lambda=1$.** The known boundary already accounts for one dimension. [Lean determinant checks](../lean/IsogenyCover.lean) · [Selmer bound](Descent31.md#the-fourth-scalar-class)

## Exact regular differentials

Use $F(s,Z)=G(s,64\cdot253125Z)/253125^{32}$ from the certified Frey equation. Its Newton polygon has vertices $(0,2),(4,0),(64,0),(54,31),(44,32),(0,32)$. The toric compactification has arithmetic genus 1,806, the number of interior lattice points. This follows from the difference of the polygon’s Ehrhart polynomials in consecutive degrees and Pick’s theorem. The curve avoids the toric fixed points since all vertex coefficients are nonzero. Its geometric genus is six. All 1,799 off-branch double crossings lie in the torus by the coprimality test on the leading and constant coefficients. The point $(1,1/64)$ is one further ordinary node. Both partials vanish there and its Hessian determinant reduces to 883 at $\sqrt5=244\bmod1009$. These 1,800 nodes exhaust the genus defect. [Toric adjunction and residue formula, Castryck](https://homes.esat.kuleuven.be/~wcastryc/preface.pdf) · [Node checks](../scripts/verify_canonical31.py)

For each stored numerator $N$, the exponent $(i+1,j+1)$ of its toric residue monomial is interior. The verifier proves an exact polynomial identity over $K$
$$
124000\,s(s-1)N^2 = V F_Z + W(32F-ZF_Z),
$$
and checks $N(1,1/64)=0$. Hence $N$ vanishes at every node. The residue $N\,ds/F_Z$ is a section of the dualizing sheaf by toric adjunction. At a node a vanishing numerator removes the simple poles on both normalized branches. Six independent pivot coefficients give a basis of holomorphic differentials. The archive contains their quadratic-field coefficients with a common denominator. [Coefficient data](../data/Canonical31Adjoints.json.xz) · [Exact arithmetic](../scripts/verify_canonical31.py)

## Divisor arithmetic modulo 121

The three charts used for $O,R,U_5$ have $(s,Z)=(u^{-1},Wu^{-10}),\ (W^3u^{-31},Wu^{-10}),\ (u,Wu^2)$, respectively. At $O,R$ the nonzero simple root lifts uniquely, and at $U_5$ the two roots lift separately. In each chart a unit trivializes the residue differential. The jet determinant at $O$ is a unit, so the six global differentials give an integral basis on the smooth model. Indeed their integral expressions at $O$ exclude any vertical pole along the irreducible good fibre, and their reductions are independent. Products span $H^0(jK_X)$ in the ranks checked by the verifier. The first 101 coefficients at $O$ determine all sections used, the largest degree being $\deg(10K_X)=100$. [Local coordinates and ring checks](../scripts/verify_logs31.py)

Put $D_0=2K_X$. Represent an effective degree-20 divisor $A$ by $H^0(2D_0-A)$. The product and division operations on section spaces give representatives of the negative of a sum. Each step checks the ranks and both inclusions of the free row spaces over $\mathbf Z/121$. To initialize $R-O$ and $U_5-2O$, replace $O$ or $2O$ in the zeros of a section of $D_0$ by $R$ or $U_5$. For $10O-K_X$, use $10O$ plus a canonical divisor disjoint from $O$. Scalar multiplication by $n$ puts all three representatives in the formal group. [Khuri-Makdisi’s divisor algorithms](https://arxiv.org/abs/math/0105182) · [Signed group operations](../scripts/verify_logs31.py)

To read the digit of a class $P'$, take a divisor $A$ representing $-P'$, disjoint from $O$ on reduction. Choose a section of $D_0$ with divisor $6O+B_0$. The space of sections of $2D_0$ vanishing on both $A$ and $B_0$ has checked dimension one on reduction. Any overlap of length $e$ would give dimension at least $1+e$ by Riemann–Roch, so the divisors are disjoint. A generator has residual divisor $G$ satisfying $[G-6O]=P'$. Its reduction is $6O$ since $h^0(6O)=1$. For the generator’s expansion $h(u)$, the first six coefficients are divisible by 11 and $[u^6]h$ is a unit. Divide the first six coefficients by 11, then multiply modulo $(11,u^6)$ by the inverse of the series of coefficients starting at degree six. Weierstrass preparation gives exactly the six digits of the monic polynomial of $G$. The verifier also recovers the digit of a displacement by 11 at $O$ and checks addition of two independently computed formal classes. [Reproducible calculation](../scripts/verify_logs31.py)

## A degree-two point and its quadratic twist

Write $S_5$ for the sum of the six points of ramification index five over $s=0$. **The system $|2S_5-10R|$ has a unique effective divisor $E_2$, a closed point with residue field $K(i)$.** Since $U_5+5S_5\sim O+31R$, its Jacobian class satisfies
$$
5[E_2-2O]=12[R-O]-2[U_5-2O].
$$
Thus its trace contributes no fourth rank direction. Its two points over $K(i)$ also give a global quadratic-twist class whose failure at 2 can be certified. [Divisor and local verifier](../scripts/secant31.gp)

For the computation put $U_j=H^0(jK_X-2S_5)$ and $V_j=H^0(jK_X-10R)$. Their dimensions in degrees two and three are $(3,5)$ and $(13,15)$, respectively, in the order $(U_j,V_j)$. The simple roots of the degree-six factor at $s=0$ give $S_5$. There $s$ vanishes to order five and the plane differential in the $Z$ direction is a local frame. Reduction modulo the square of the degree-six factor imposes $2S_5$. The width-31 cusp chart gives the ten jets at $R$. Fix $0\ne b\in U_2$. The verifier finds a one-dimensional subspace of $a\in V_2$ satisfying $aU_3\subset bV_3$. Since $3K_X-2S_5$ has degree 18, its sections have no common base point after removing $2S_5$. Thus these ratios give exactly $L(2S_5-10R)$. The multiplication identities are checked in characteristic zero with 51 jets at $O$, more than $\deg(5K_X)=50$.

Write $f=a/b$, normalized to $f(O)=1$, so $\operatorname{div}(f)=E_2+10R-2S_5$. Restriction to $E_2$ identifies $V_j/(fU_j)$ with the sections of the restricted line bundle for $j=2,3$, by the checked dimensions. Multiplication by the first canonical coordinate gives an invertible map between these two-dimensional spaces. Dividing the map for the second coordinate by the first gives an endomorphism of discriminant in $-K^{\times2}$. Its quadratic algebra embeds in $H^0(E_2,\mathcal O)$, also of dimension two. This identifies the residue field.

The base parameter $s=t/(t-1)$ on $E_2$ satisfies
$$
375s^2-(1145+141\sqrt5)s+945+216\sqrt5=0.
$$
To compute it, take a section $h$ of $4K_X$ vanishing on the pole divisor $O+31R$ of $s$. The first 41 jets determine $sh$ from $h/\tau$. The restrictions to $E_2$ give an invertible denominator and a multiplication matrix with the indicated trace and determinant. The discriminant of the displayed quadratic is nonzero. At the prime reducing $\sqrt5$ to 546 and $s$ to 209 modulo 661, the degree-32 Frey equation has squarefree factor degrees $1,31$. The point over $K(i)$ supplies the fixed line, so Frobenius is transitive on all the other lines in that fibre. Over $K$ the entire inverse image of the quadratic parameter therefore consists of closed points of degrees **2 and 62**. Their sum is linearly equivalent to $2(O+31R)$. Every $K$-rational divisor supported there gives a class in the known rational span after subtracting its degree times $O$. [Fibre certificate](../scripts/verify_pole_chart31.py)

Let $P,\sigma P$ be the two geometric points, with $\sigma$ conjugation of $K(i)/K$. The point $Q=[P+5R-S_5]$ satisfies $\sigma Q=-Q$ and gives a rational point on the quadratic twist $J^{(-1)}$. Under the identification of the two groups of 2-torsion points its Kummer class gives a candidate in $H^1(K,J[2])$. Its image in $H^1(K,J)$ is represented, up to sign, by the cocycle taking $\sigma$ to $Q$. Indeed for a half of $Q$ the twisted and ordinary Galois actions differ by sign outside $K(i)$. Local triviality at 2 would require $Q=(1-\sigma)Z$ for some $Z\in J(K_2(i))$. Every such difference reduces to zero, since $K_2(i)/K_2$ is totally ramified and $J$ has good reduction. [Morgan, quadratic twists and local Kummer maps](https://eprints.gla.ac.uk/179911/7/179911.pdf)

In fact $\bar Q\ne0$. The width-one cusp has integral parameter $\tau=1/s$ on the smooth dyadic model and is disjoint from $S_5$. The valuations of the first thirteen coefficients of $f$ at $O$, starting at degree zero, are
$$
0,2,1,0,0,0,0,1,0,0,0,0,0.
$$
After removing its vertical order, $f$ gives a nonzero section of $\mathcal O(2\bar S_5)$ of degree twelve. It cannot vanish to order thirteen at $\bar O$, so the minimum of the displayed valuations gives its vertical order, zero. Its reduction has a nonzero coefficient at $\tau^3$ and is therefore nonsquare. The two points above $E_2$ specialize to the same point, giving $\operatorname{div}(\bar f)=2(\bar P+5\bar R-\bar S_5)$. If $\bar Q=0$, then $\bar f$ would be a square times a constant in $\mathbf F_4^\times$, whose elements are all squares. This excludes the candidate from the full 2-Selmer group. To reproduce the certificate, run the pole-chart verifier with the level-31 archive and the option `--secant`. [Dyadic model](Descent31.md#local-images-and-the-two-isogeny-selmer-groups) · [Verification command](../scripts/verify_pole_chart31.py)
