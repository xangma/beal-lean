# A hyperelliptic model for the genus-two isogeny cover

Let $K=\mathbb Q(\sqrt5)$ and $\phi=(1+\sqrt5)/2$. The degree-12 cover from the $(3,5,11)$ argument has the following genus-two model over $K$.

$$
v^2=(120-15\phi)u+(428\phi-388)u^2+(428\phi-410)u^3
       +(84\phi-56)u^4+(13\phi+3)u^5.
$$

The points at $u=0$ and $u=\infty$ are $K$-rational Weierstrass points. The remaining quartic is irreducible over $K$. Its monic reduction at $\sqrt5=9\bmod19$ is $u^4+2u^3+7u^2+9u+11$, which is irreducible over $\mathbb F_{19}$. [Model coefficients](../data/HyperellipticModel.json) · [Exact verification](../scripts/verify_hyperelliptic.py)

## Map to the Beal parameter

Write $w=\sqrt5$ and put
$$
a=(37+16w)/979,\quad b=-(565+100w)/10769,\quad
g=\phi u,\quad \mu=-90-234w/5.
$$
Set
$$
x=\frac{bg-a}{g-1},\qquad z=\frac{v(b-a)\mu}{(g-1)^3}.
$$
Then $z^2=f(x)$, where the file gives $f$ as a sextic over $K$. In these coordinates the map to the base is
$$
s=\frac{D(x)z-B(x)}{8100x},\qquad t=\frac{s}{s-1}.
$$
The two polynomials $B,D$ have degrees 12 and 9. Each coefficient pair $[a_i,b_i]$ in the model file represents $(a_i+b_iw)/m$, where $m$ is the listed denominator and the index $i$ is the exponent of $x$. These rational functions extend to maps to the projective line on the smooth curve. At $x=0$, the branch $z=1$ has $s=\infty$, and at $z=-1$ the quadratic equation below gives $s=C(0)$. [Coefficients for $f,B,C,D$](../data/HyperellipticModel.json)

## Certificate of birationality

Let $G(s,Y)$ denote the original plane equation. The certificate gives $x=N(s,Y)/E(s,Y)$. In each of $N,E$ an entry $[i,j,a,b]$ represents $(a+bw)s^iY^j$. Define
$$
P(x,s)=4050x s^2+B(x)s+C(x).
$$
The exact polynomial identities used by the verifier are
$$
B(x)^2-16200xC(x)=f(x)D(x)^2,\qquad
G(s,Y)\ \bigm|\ E(s,Y)^{12}P(N/E,s).
$$
For the latter test the verifier multiplies the right-hand polynomial by the conjugate $G^\sigma$ and divides both rational components by the primitive part of $GG^\sigma$. All operations use integer polynomial arithmetic after clearing constant denominators. It also checks the sextic-to-quintic identity after clearing $(g-1)^6$. [Canonical coordinate on the original cover](../data/HyperellipticMap.json) · [Original plane equation](../data/IsogenyCover.json)

The sextic has degree 6 and squarefree reduction at $1009$ with $w=244$, so the discriminant of $P$ in $s$ is a nonsquare in $\overline K(x)$. Its leading coefficient in $s$ is $4050x$ and $B(0)=-1$, so $P$ is primitive and absolutely irreducible. As a polynomial in $x$ over $K(s)$, its degree is 12. The verifier checks that $G$ is separable of $Y$-degree 12 by specialization and that $E\ne0$ has smaller $Y$-degree. Choose a root of $G$ where $E$ does not vanish. Its field over $K(s)$ contains the root $N/E$ of $P$, and thus has degree at least 12. The degrees force $G$ to be irreducible and the two function fields to be equal. This identifies the smooth projective curves and their maps to $s$. The identification with the Frey line cover follows separately from the matched monodromy of $P$. [Ramification and monodromy](IsogenyCover.md#identifying-the-explicit-curve-with-the-frey-line-cover)

The coordinate was obtained from the ratio of two regular differentials. In the reduction at $1009$, adjoint polynomials of bidegree $(22,10)$ acquire 218 conditions from the ordinary double points away from $s=0,1,\infty$, two at the colliding unramified branches above $s=0$, and 31 at infinity. The resulting two-dimensional space gives the canonical map. The cusp of ramification index 1 and the cusp of index 11 above $s=\infty$ fix the zero and pole of the coordinate. Rational reconstruction across split primes produced the characteristic-zero certificate checked above.

Run the verifier from the repository root.

```sh
uv run --python 3.12 verify_hyperelliptic.py
```
