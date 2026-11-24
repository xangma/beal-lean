# 2-descent on the genus-four Jacobian

Let $J=\operatorname{Jac}(X)$ for the level-19 line cover over $K=\mathbb Q(\sqrt5)$, and let $d=\dim_{\mathbb F_2}J(K)[2]$. The two explicit $K$-rational tritangent planes give a nonzero 2-torsion class. Reduction at 31 bounds $d$ by one, so **$J(K)[2]\cong\mathbb Z/2$**. [Exact tritangent checks](verify_tritangent19.py) · [Finite-field and orbit checks](verify_descent19.py)

## The remaining rank calculation

The Kummer sequence gives

$$\operatorname{rank}J(K)=\dim\operatorname{Sel}_2(J/K)-d-\dim\Sha(J/K)[2],$$

where the dimensions are over $\mathbb F_2$. Since $d=1$, **a certified Selmer dimension at most eight suffices for rank at most seven**. Computing it requires the global Galois constraints and the local Kummer images. Its dimension remains open. The ratio of the two plane equations is an explicit function with divisor twice the difference of their contact divisors, as required for the descent component attached to this rational 2-torsion class. [Bruin–Poonen–Stoll, §§1, 5 and 6](https://math.mit.edu/~poonen/papers/genus3.pdf) · [The 11-adic tangent test](Level19.md#the-remaining-one-parameter-test)

Write $f=L_1/L_2$ for the ratio of the two tritangent planes in the order used by the verifier. Evaluation on disjoint degree-zero divisors gives a homomorphism $J(K)/2J(K)\to K^\times/K^{\times2}$. Indeed Weil reciprocity sends principal divisors to squares, since $\operatorname{div}(f)$ is even, and the rational cusp supplies divisor representatives. At the two marked cusps the value is

$$f(R)/f(O)=-\frac{161+72\sqrt5}{19}=-\frac{(9+4\sqrt5)^2}{19}.$$

Its squareclass is $-19$, which is negative in both real embeddings. Thus the infinite-order class $[R-O]$ is nonzero in $J(K)/2J(K)$. [Tritangent and cusp evaluation](verify_tritangent19.py) · [Weil pairing and explicit descent, §4](https://math.mit.edu/~poonen/papers/genus3.pdf)

## Frobenius on the tritangent planes

To find the first plane, use $ds$ on the degree-20 cover. Its divisor is $4Z_0+2Z_1-20R-2O$, where $Z_0$ consists of the four points of ramification index five and $Z_1$ of the six points of index three. At good split primes, solve for $g$ with $\operatorname{div}(g)+\tfrac12\operatorname{div}(ds)\ge0$ and express $g^2ds$ in canonical coordinates. Lifting the resulting hyperplane coefficients gives the first candidate. The characteristic-zero check eliminates one coordinate from the canonical quadric and cubic. The degree-six resultant is a square of a separable cubic, and the linear remainder recovers a unique point above each of its roots. Bézout’s theorem then accounts for all six intersections with multiplicity. [Exact plane checks](verify_tritangent19.py)

At $v=(31,\sqrt5-6)$ the normalized point counts over residue extensions of degrees one through four are $22,942,30028,923170$. The resulting Frobenius polynomial satisfies $P_v(T)\bmod 2=(T+1)^8$ and $P_v(1)=663558\equiv2\bmod4$. Consequently $J(\mathbb F_{31})[2]$ has order two. Good reduction identifies the geometric 2-torsion with that of the special fibre, with unramified Galois action. Frobenius on $J[2]$ is unipotent with one fixed dimension and hence a single Jordan block of size eight. In particular the global 2-torsion injects into a group of order two. [Point-count certificate](verify_cover19_reduction.py) · [Serre–Tate, good reduction](https://annals.math.princeton.edu/1968/88-3/p05)

Let $T$ be the line bundle obtained by halving the canonical divisor cut out by the known tritangent. It has degree three. Its effective divisor gives a section, and two independent sections would give a $K$-map of degree at most three. Since the $K$-gonality is four, $h^0(T)=1$. Equivalently, $T$ is an odd theta characteristic. Each other odd theta characteristic also has precisely one effective divisor by Clifford’s theorem, and gives a unique plane cutting out twice that divisor. These correspondences commute with Galois. The quadratic refinement $q_T(x)=h^0(T+x)-h^0(T)\bmod2$ on $J[2]$ has 120 zeros, each corresponding to an odd theta characteristic. [Canonical quadric](Canonical19.md) · [Mumford, *Theta characteristics of an algebraic curve*](https://www.numdam.org/articles/10.24033/asens.1209/)

The verifier enumerates every quadratic form preserved by the size-eight Jordan block. Of the 32 invariant forms, eight have 120 zeros. Each gives the same orbit lengths on the 119 nonzero zeros,

$$1,\quad 2,\quad 4,\quad \underbrace{8,\ldots,8}_{14}.$$

The étale algebra of the other odd thetas has these local residue degrees at $v$. The only nonzero Frobenius-fixed 2-torsion vector translates $T$ to the second locally rational odd theta. To find its global counterpart, the two planes at each of the primes above 71 were distinguished by reduction of $T$. The remaining planes were lifted and reconstructed in $K$. Direct intersection with the canonical curve verifies both global tritangents. Their contact cubics are irreducible at $(29,\sqrt5-18)$ and $(41,\sqrt5-13)$, respectively. The two planes reduce to distinct planes at $(71,\sqrt5-17)$. Each odd theta has only one effective divisor, so their difference is nonzero, and doubling it gives zero. Together with the bound from 31, this proves the claimed 2-torsion group. [Tritangent certificates](verify_tritangent19.py) · [Orbit enumeration](verify_descent19.py)

## Geometric endomorphisms

At the two primes over 11, let $\pi_+$ and $\pi_-$ be Frobenius and $P_+,P_-$ their degree-eight characteristic polynomials. At each place the eigenvalues of every positive Frobenius power are distinct. The prime-to-11 Tate-module centralizer of each power therefore has dimension eight. It contains the degree-eight Frobenius algebra. Every geometric endomorphism of a reduction is defined over a finite residue extension, so its endomorphism algebra is exactly $\mathbb Q(\pi_\pm)$. The resultant $\operatorname{Res}_y(P_+(y),P_-(Z-y))$ is irreducible of degree 64. Hence the tensor product of these fields is a field, and they cannot both contain a copy of a number field of degree greater than one. Geometric endomorphisms of $J$ specialize injectively at both good primes. It follows that **$\operatorname{End}_{\overline K}(J)=\mathbb Z$**. [Frobenius fields](verify_descent19.py) · [Good reductions and absolute simplicity](Level19.md#the-jacobian-of-the-line-cover) · [Tate, *Endomorphisms of abelian varieties over finite fields*](https://doi.org/10.1007/BF01404549)

Run the descent checks with the same python-flint version as the point-count certificates.

~~~sh
uv run --python 3.12 verify_descent19.py
~~~
