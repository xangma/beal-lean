# Divisors on the pointed level-19 covers

Let $K=\mathbb Q(w)$ with $w^2=5$, $\varphi=(1+w)/2$, and $g=(L_1/L_2)/(L_1/L_2)(O)$ on the genus-four curve $X$. Write $\widetilde X_d$ for the smooth curve $y^2=g/d$, with $d=1$ at the width-one cusp $O$ and $d=-19$ at the width-19 cusp $R$. Let $\mathcal P_d=(1-\iota)\operatorname{Jac}(\widetilde X_d)$, where $\iota(y)=-y$. **The three boundary fibres and all the bounded fibres below supply just the known cusp direction on the Prym.** Every rational class supported there has split Kummer coordinate at the marked prime over 23. [Pointed covers and marked coordinate](JointPoints19.md#the-pointed-prym-2-selmer-group)

## The three boundary fibres

In the coordinate $s=t/(t-1)$ write $Z_0$ for the degree-four point above $0$ and $Z_1,U_1$ for the ramified degree-six and unramified degree-two points above $1$. The fibre at infinity consists of $O,R$. Put $D=[O-R]$, $H=[E_1-3O]$ for the first tritangent contact divisor, and $T=[E_1-E_2]$. Their independent scalar squareclasses under $\delta_T$ are $-19,-3,\tau$ with $\tau=3w(9+w)/2$. [Boundary fields](Level19.md#the-equation-and-its-identification) · [Scalar classes](Descent19.md#a-second-independent-class)

The divisors of $s,s-1,ds$ give
\[
5Z_0\sim19R+O,\qquad 3Z_1+U_1\sim19R+O,\qquad
2E_1\sim4Z_0+2Z_1-20R-2O.
\]
The two halves in the last relation differ by $\epsilon T$ because $J(K)[2]=\langle T\rangle$. Thus $\delta_T([Z_1-6O])=-3\tau^\epsilon$. At $(31,w-6)$ the sextic support of $Z_1$ has monic polynomial with ascending coefficients $(13,29,15,27,9,11,1)$ in $Y/253125$. The resultants of this polynomial with the two tritangents evaluated in canonical coordinates are $2,19$. Their product is $7=10^2\bmod31$, so the norm of $g$ is square there. Here $-3=11^2\bmod31$ and $\tau=11\bmod31$ is nonsquare. Consequently $\epsilon=0$ and $E_1\sim2Z_0+Z_1-10R-O$. [Canonical map](Canonical19.md#equivalence-of-the-models) · [Resultant check](../scripts/verify_prym_boundary19.py)

Applying $\delta_T$ to the three relations gives the following squareclasses. Each support has even degree, so dividing $g$ by $-19$ preserves its norm squareclass.

| Support on $X$ | Degree | $N(g)$ modulo squares | Residue degree upstairs, on either cover |
|---|---:|---:|---:|
| $Z_0$ | 4 | $-19$ | 8 |
| $Z_1$ | 6 | $-3$ | 12 |
| $U_1$ | 2 | $57$ | 4 |

Each nonsquare norm forces a single closed point upstairs. The cusp chosen for pointing has two rational lifts $C_0,C_1$ and the other cusp has one degree-two lift, since $g(R)$ has class $-19$. On the base Jacobian the rational degree-zero boundary divisors generate the free group on $A_0=[Z_0-4R]$ and $H$. Indeed $D=5A_0$, $[Z_1-6R]=H+18A_0$ and $[U_1-2R]=-3H-49A_0$. Independence follows from that of $D,H$. [Cusp scalar](Descent19.md) · [Independence](CuspLog19.md)

## A bounded search in the degree-six map

For each $d=1,-19$, take every nonzero $c=(a+b\varphi)/n$ with $|a|,|b|\le64$, $1\le n\le64$ and $\gcd(a,b,n)=1$. The involution exchanges $c$ and $-c$. Choosing $a>0$ or $a=0,b>0$ gives **442,584 parameters per cover**. Every fibre $y=c$ is one degree-six closed point, with precisely these exceptions up to sign.

| $d$ | $c$ | Residue degrees | Rational image on $X$ |
|---:|---|---|---|
| $1$ | $1$ | $1,5$ | $O$ |
| $-19$ | $(5+8\varphi)/19=(9+4w)/19$ | $1,5$ | $R$ |

For finite $c\ne0$ projection identifies the fibre with the plane $L_1L_2(O)-vL_2L_1(O)=0$ on $X$, where $v=dc^2$. The two tritangents have disjoint contacts. In the chart $x_0=1$, eliminate $x_3$ and then $x_2$ to obtain a sextic in $x=x_1/x_0$. The raw eliminant has degree at most 16 in $v$ by its formula. At 17 distinct integers, the verifier checks that it equals $(v-1)^{12}$ times the reconstructed polynomial of degree at most four in $v$. For $v\ne1$ the eliminated quadratic has nonzero constant coefficient of $x_2^2$. A squarefree sextic of full degree therefore recovers all six points by the linear remainder. [Elimination formulas](../scripts/verify_tritangent19.py) · [Bounded certificate](../scripts/verify_prym_boundary19.py)

At split primes $29\le p\le191$ both embeddings are used. An unusable denominator, $v=1$ in the residue field, a degree drop, or a repeated root supplies no restriction. Otherwise a proper factor over $K$ must have a degree in $\{1,2,3\}$ obtainable as a subset sum of the residue factor degrees. Intersecting these possibilities leaves exactly the two parameters in the table. For $O$, interchange $x_0,x_3$ to include the cusp in the affine chart. At $(89,w-70)$ the sextic factors as $x(x^5+30x^4+35x^3+37x^2+35x+9)$. For $R$ the original chart at $(29,w-18)$ gives $(x+8)(x^5+8x^4+3x^3+25x^2+11x+26)$. Both quintics are irreducible and both cusps lie on the indicated planes.

At $y=0,\infty$ the projected supports are the cubic contacts $E_1,E_2$. Each contact has even order in $g$, so the two geometric lifts are distinguished by the square root of its leading unit. The norms of these units have respective squareclasses $-3d$ and $-3\tau d$, by evaluating on $E_i-3O$ and using $d^3\equiv d$ modulo squares. All four classes are nonsquare. Each of the two fibres is therefore a single degree-six point on either cover. [Contact evaluations](Descent19.md#a-second-independent-class)

## Rational classes from geometric divisors

Set $e=[C_0-C_1]$ and $D_{\mathcal P}=2e$ on each orientation. For the whole fibre $F_c$ the function $(y-c)/(y+c)$ gives $F_c-\iota F_c\sim0$. At an exceptional fibre the residual quintic therefore has anti-invariant difference $\pm e$. The other closed boundary points are fixed by $\iota$ and the cusp lifts have differences $\pm e$. A rational degree-zero divisor on the stated supports has anti-invariant image in $\mathbb Z D_{\mathcal P}$, since the signs of the coefficients of $e$ agree modulo two with the degrees of those supports. The cusp difference realizes the generator.

More generally, suppose a $K$-rational Prym point is represented by a **geometric** divisor on these supports. Trace that divisor from a finite field of definition of degree $m$. Applying $1-\iota$ to its rational trace gives $2m$ times the original point, so the point belongs to the saturation of the cusp direction. The original pointed Prym is torsion-free and $D_{\mathcal P}$ has nonzero Kummer image $\beta$. Its saturation has rank one and has image $\langle\beta\rangle$ modulo two. This class splits at the marked prime. [Cusp Kummer class](JointPoints19.md#selecting-the-global-lift-at-71) · [Marked prime](MiddleReciprocity19.md)

The signed-line isogeny also identifies the two rational cusp directions. With signed representatives $(1,0)$ and $(z,1)$, the 19 square-determinant neighbours of $(1,0)$ form a single unipotent orbit at $R$. Thus the correspondence sends the two lifts of $O$ to 19 times the respective lifts of $R$, with sign depending on the labelling. Its twisted composite is $[-19]$, so the reverse isogeny carries the $R$ cusp class to the $O$ cusp class up to sign. Its odd degree identifies their Kummer classes. The bounded search leaves open the existence of a second independent global point outside these supports. [Signed-line correspondence](JointPoints19.md#an-isogeny-to-the-twist-pointed-over-the-other-cusp)

Run the focused check from the repository root.

~~~sh
uv run --python 3.12 verify_prym_boundary19.py
~~~
