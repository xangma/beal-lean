# The canonical curve at exponent 19

Let $K=\mathbb Q(w)$ with $w^2=5$. The marked genus-four curve has a smooth canonical model $Q(x_0,x_1,x_2,x_3)=C(x_0,x_1,x_2,x_3)=0$ in $\mathbb P^3_K$. The quadric has eight terms and the cubic thirteen. The coefficient arrays list monomials by their nondecreasing sequences of variable indices. Each pair $[a,b]$ means $a+bw$. The data include both cusps and rational functions recovering $s$ and $X=Y/253125$ from the canonical coordinates. [Equations and inverse map](../data/Canonical19.json) · [Plane model](Level19.md)

## Equivalence of the models

The four coordinates were found from differentials $A(s,X)\,ds/F_X$, where $F=G(s,253125X)/253125^{20}$. The 670 interior lattice points of its Newton polygon give candidate monomials for $A$. At $w=244\bmod1009$, vanishing of $A$ at the 665 double crossings and the node at $(1,1)$ leaves four independent combinations. Repeating the linear algebra at split primes and reconstructing the coefficients over $K$ gives the stored forms. The identities below certify the resulting model in characteristic zero.

Let $F(s,X)=G(s,253125X)/253125^{20}$. The forward map sends $(s,X)$ to the four stored polynomials $A_i(s,X)$ as projective coordinates. Row $i$ gives the coefficients of $A_i$ in the common monomial list. The stored common denominator can be omitted in projective evaluations. The verifier checks the identities $Q(A)=C(A)=0$ by polynomial division in characteristic zero. The coefficients of $s^{27+j}X^{18}$ for $0\le j<4$ give a nonzero scalar times the identity matrix. Since every $A_i$ has $X$-degree below 20, the four coordinates are linearly independent in $K(s,X)$ and the map is nonconstant. [Forward map](../data/Canonical19Map.json) · [Verifier](../scripts/verify_canonical19.py)

At $w=244\bmod1009$ the two equations and the two-by-two minors of their Jacobian matrix generate every degree-six homogeneous monomial. This rules out geometric singularities and certifies smoothness in characteristic zero. A smooth complete intersection of degrees two and three in $\mathbb P^3$ is geometrically connected, has canonical bundle $\mathcal O(1)$, and has genus four by adjunction. The forward map extends from the normalization of the plane curve. Riemann–Hurwitz between the two genus-four curves gives degree one, hence an isomorphism. [Genus of the plane normalization](Level19.md)

At the width-one cusp $O$ and width-19 cusp $R$, the pole orders of $(s,X)$ are $(1,8)$ and $(19,8)$ respectively. The unique monomials of largest pole order in the common list are $s^{30}X^{18}$ at $O$ and $s^{36}X^6$ at $R$. Their coefficient vectors give the marked points, with $O=[0:0:0:1]$.

The inverse map expresses $s$ as a quotient of two quartics and $X$ as a quotient of two forms of degree eight. For $z=s,X$, the difference $N-zD$ is a section of $dK_X+(z)_\infty$ of degree at most $6d+\deg(z)$. The two projections of the plane curve have degrees 20 and 40. Exact division verifies vanishing at 60 and 100 distinct points, exceeding the respective bounds of 44 and 88. In each case the denominator is nonzero on the generic curve.

## Gonality and reduction

The determinant of the symmetric matrix for $2Q$ has negative norm from $K$ to $\mathbb Q$. Its nonsquare discriminant exchanges the two geometric rulings under Galois, so the quadric contains no $K$-line. A degree-three pencil over $K$ would give a $K$-line through a general rational fibre in the canonical embedding by Riemann–Roch. Three intersection points force that line to lie on the quadric. The canonical embedding also excludes hyperellipticity. Conversely, the $K$-line through $O$ and $R$ meets the quadric in exactly these two simple points. The residual intersections with the planes through this line give a basepoint-free pencil of degree four. Thus the gonality over $K$ is exactly four.

These equations give smooth reduction at $w=6\bmod31$. At the two places above 11 their direct reductions have singular points $[1:0:0:4]$ and $[1:0:0:5]$, respectively. Explicit integral equations give smooth canonical models at both places and determine the differential of the cusp parameter. [Smooth models and tangent at 11](Canonical19Local.md)

Run the combined exact check from the repository root.

~~~sh
uv run --python 3.12 verify_canonical19.py
~~~
