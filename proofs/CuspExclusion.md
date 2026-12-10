# Excluding the $(3,5,11)$ branch with $3\mid BC$ and $5\mid AC$

Let $K=\mathbb Q(w)$ with $w^2=5$ and $\phi=(1+w)/2$. Let $X$ be the smooth projective curve

$$
v^2=(120-15\phi)u+(428\phi-388)u^2+(428\phi-410)u^3
       +(84\phi-56)u^4+(13\phi+3)u^5.
$$

**There is no solution in positive integers to $A^3+B^5=C^{11}$ with $\gcd(A,B)=1$, $3\mid BC$ and $5\mid AC$.** The geometric statement used below is stronger than the required denominator test. For the degree-12 map to $s$, there is no point of $X(K)$ whose $s$ is finite and has negative valuation at both places above each of $19,31,59$. This statement has no height bound. [Equation and map](HyperellipticModel.md) · [Identification with the Frey line cover](IsogenyCover.md#identifying-the-explicit-curve-with-the-frey-line-cover)

## From the equation to the six places

Suppose $A,B,C>0$, $\gcd(A,B)=1$, $3\mid BC$, $5\mid AC$ and $A^3+B^5=C^{11}$. The level-$(45)$ calculation and the local Frobenius tests give two consequences.

1. Each of the two residual representations of the Frey Jacobian above 11 has a Galois-stable line over $K$. Over the ordinary parameter $t=-B^5/A^3$, this gives a $K$-point on each of the two covers parametrizing those lines. Exact ramification and simultaneous branch permutations identify $X$ with one of them over $K$. [Level lowering and exclusion of the irreducible case](Signature3511.md) · [Identification of the covers over $K$](IsogenyCover.md#identifying-the-explicit-curve-with-the-frey-line-cover)
2. The split primes $19,31,59$ divide $C$. Since $\gcd(B,C)=1$, at each of their six places we have $v_{\mathfrak p}(s)=-11v_p(C)<0$ for $s=t/(t-1)=B^5/C^{11}$. This $s$ belongs to $(0,1)$. [Trace tests at the split primes](Signature3511.md#further-forced-prime-divisors)

## Which residue classes can contain a point?

The fibre at $s=\infty$ consists of two $K$-rational cusps. In the order of ramification indices 1 and 11 they are

$$
O=\left(\frac{-31-17w}{110},\frac{15440-8832w}{15125}\right),
\qquad P=(\phi-1,-16).
$$

At the six places, the two charts of the explicit map show that a point with $v_{\mathfrak p}(s)<0$ must reduce to $O$ or $P$. Here is the calculation on the sextic $z^2=f(x)$. When $x$ is integral and a unit, $s=(Dz-B)/(8100x)$ is integral. At $x=0$, the branch $z=-1$ has integral $s=-2C_0/(Dz+B)$, where $C_0(x)$ denotes the polynomial named $C$ in the model. On the reciprocal chart $r=1/x$, replace $z,B,C_0,D$ by $r^3z,r^{12}B,r^{12}C_0,r^9D$ in this second expression. At $r=0$ one sign of $r^3z$ gives denominator $2B_{12}$, a unit. The two remaining branches are exactly the indicated reductions of $O,P$. The coordinate change and the relevant leading coefficients are units at all six places. The Weierstrass points $u=0,\infty$ have nonrational finite $s$ integral at 19. [Local charts and sign checks](../scripts/verify_cusp_classes.py) · [Weierstrass point images](CuspClasses.md#small-points-and-their-images)

For another point, the 2-descent bounds its $u$-squareclass by

$$
[u]=[(\phi-1)(-3\phi(3+\phi))^i(3w(3+\phi))^j(-11)^k],
\qquad i,j,k\in\{0,1\}.
$$

Testing the quadratic characters at both places over 31 and 59 forces $i=j=0$. At the two places over 19, ordered by $w\bmod19=9,10$, the signs of $u(O)$ are $(-,+)$ and those of $u(P)$ are $(+,-)$. The class $[\phi]$ therefore forces reduction to $P$ at both places and $[-11\phi]$ forces reduction to $O$ at both. Thus the only remaining pairs of residue disks are $(O,O)$ and $(P,P)$. A second squareclass calculation obtains the same conclusion for a Beal candidate using the additional information at 3. [Descent and norm image](JacobianDescent.md) · [Lean squareclass enumeration](../lean/IsogenyCover.lean) · [Independent squareclass sieve](CuspClasses.md)

## Rank and the two disks above 19

Write $J_X$ for the Jacobian of $X$, $W$ for the Weierstrass point at infinity, and $D_Q=[Q-W]$. A 2-descent gives $\dim_{\mathbb F_2}\operatorname{Sel}_2(J_X/K)\le3$. The rational 2-torsion has dimension 1, so $\operatorname{rank}J_X(K)\le2$. The calculation uses a certified class and unit group for an octic field and twelve independent local Hilbert-symbol conditions. [Descent proof](JacobianDescent.md) · [SageMath certificate](../scripts/rank_certificate.py)

Put $c=13\phi+3$, $X_1=cu$, $Y_1=c^2v$. This makes the quintic monic. At each place above 19 the model is smooth. Use the regular differentials $dX_1/(2Y_1)$ and $X_1\,dX_1/(2Y_1)$ as logarithm coordinates. Entries in the last two columns below are $\log(D_Q)/19$ reduced modulo 19.

| $w\bmod19$ | $\#X(\mathbb F_{19})$ | $\#X(\mathbb F_{19^2})$ | $\#J_X(\mathbb F_{19})$ | $X_1(O),X_1(P)$ | $D_O$ | $D_P$ |
| ---: | ---: | ---: | ---: | --- | --- | --- |
| 9 | 24 | 422 | 480 | $12,6$ | $(7,1)$ | $(16,17)$ |
| 10 | 22 | 366 | 406 | $3,17$ | $(4,13)$ | $(15,9)$ |

The point counts give $\#J_X(\mathbb F_p)=(N_1^2+N_2)/2-p$ by the map from the symmetric square to the Jacobian. Good reduction over $\mathbb Q_{19}$ injects rational torsion at each place, and $\gcd(480,406)=2$. The nonzero class $[(0,0)-W]$ has order two. Hence $J_X(K)_{\rm tors}\cong\mathbb Z/2$. [Katz, Appendix](https://doi.org/10.1007/BF01394256) · [Point counts and logarithms](../scripts/chabauty_certificate.py)

The logarithm entries can be checked entirely in $\mathbb Z/19^2$. Multiply $D_Q$ by the order $n$ of the reduction, which is a unit modulo 19. Write $nD_Q=A-B$ in a common squarefree degree-two Mumford chart using translations and Cantor composition. The reductions coincide, with coordinates $(h,j)$ and $\gcd(2jh',h)=1$. Put $\delta h=(h_A-h_B)/19\bmod19$. The root displacements of the two divisors divided by 19 are $-\delta h/h'$ at the roots of $h$. Evaluating the two differentials gives entries

$$
n^{-1}\operatorname{Tr}_{\mathbb F_{19}[x]/h}
    \left(\frac{-x^i\delta h}{2jh'}\right),\qquad i=0,1 .
$$

All divisions here are by verified units. Coleman integration from $W$ to the cusps over each completion gives the same four pairs. [Finite-ring calculation](../scripts/chabauty_certificate.py) · [Coleman cross-check](../scripts/verify_coleman.py) · [Cantor's composition algorithm](https://www.ams.org/mcom/1987-48-177/S0025-5718-1987-0866101-0/S0025-5718-1987-0866101-0.pdf)

At either cusp $Q$ the local curve tangent is spanned by $(1,X_1(Q))$, since $2Y_1(Q)$ is a unit. Apply the linear form $(a,b)\mapsto b-X_1(Q)a$ at each of the two embeddings to the columns $\log(D_O)/19,\log(D_P)/19$. The two resulting matrices and determinants modulo 19 are

$$
M_O=\begin{pmatrix}12&15\\1&2\end{pmatrix},\quad \det M_O=9,\qquad
M_P=\begin{pmatrix}16&16\\2&1\end{pmatrix},\quad \det M_P=3.
$$

In particular the two logarithm columns are independent. Together with the upper bound this proves **$\operatorname{rank} J_X(K)=2$**. The $\mathbb Q_{19}$-span of the columns contains the logarithm of every global point of the Jacobian. The columns divided by 19 are independent modulo 19, so they span the intersection of that plane with $\mathbb Z_{19}^4$ over $\mathbb Z_{19}$. This follows by solving for the coefficients using a unit $2\times2$ minor. [Lean normal-space computation](../lean/IsogenyCover.lean) · [Chabauty over number fields](https://arxiv.org/abs/1010.2603)

Suppose $R\ne Q$ is a $K$-point in the pair of disks of $Q$, for $Q=O$ or $P$. At each embedding $X_1-X_1(Q)$ is a disk parameter. Let $m\ge1$ be the smaller of the valuations of the two displacements of $R$. In each disk, integrating the two regular differentials shows that the first digit of $19^{-m}\log([R-Q])$ lies in the corresponding tangent. At least one digit is nonzero, since $2Y_1(Q)$ is a unit. Explicitly all terms in the local integral of degree $j\ge2$ have valuation at least $jm-v_{19}(j)>m$. By the preceding integral-span calculation this digit vector is a linear combination of the two reduced global columns. Its coefficients lie in the kernel of $M_Q$. The determinant is nonzero in both cases, a contradiction.

The two pairs of disks therefore contain just $O$ and $P$, respectively. Both have $s=\infty$. This proves the asserted exclusion on $X(K)$ and contradicts $s=B^5/C^{11}\in(0,1)$ for the hypothesized Beal solution.
