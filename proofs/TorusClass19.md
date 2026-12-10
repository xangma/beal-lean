# Class number one and the restricted exponent-19 branch

The six-dimensional incidence torus $T$ over $K=\mathbf Q(\sqrt5)$ has ordinary class number **one**. Its class group after inverting the primes above $2,3,5,19$ is a quotient of the ordinary one. The injection $Q^\vee\hookrightarrow\mathrm{Cl}_\Sigma(T)[2]$ therefore gives **$q=0$**. There are zero eligible quartics over the degree-18 field $F$. The dyadic exclusion now rules out positive coprime solutions of $A^3+B^5=C^{19}$ with $3\mid BC$ and $5\mid AC$. The proof uses Wang's 2026 automorphy theorem for a three-dimensional Artin representation. [Injection](RelativeClasses19.md#both-norms-equal-to-one-on-a-six-dimensional-torus) · [Quartic correspondence](StrictClasses19.md#counting-the-strict-characters-by-quartic-fields) · [Dyadic exclusion](JointPoints19.md#a-dyadic-tangent-test-on-the-pointed-prym) · [Wang, Theorem 1.1, version 2](https://arxiv.org/html/2609.38231v2#S1.SS1)

## The unit regulator

Write $\Lambda=\ker(A:\mathbf Z^{27}\to\mathbf Z^{45})$ for the cocharacter lattice, where $A$ sums the entries on each triple. The degree-54 bitangent field $E$ contains $F$, with $[E:F]=3$. Let $H$ be the previously exhibited subgroup of torus units saturated at two. Six new integral vectors generate a subgroup $H'$ containing $H$ with index $3^7=2187$. Exact multiplication in $E$ checks all six change-of-basis identities. At each embedding of $K$, complex balls place every triple product within distance one of $1$. The difference is an algebraic integer whose conjugates all have absolute value less than one, so its integer norm is zero. The triple products are exactly one, and the other two entries on any triple give the inverse of the third. [Unit coordinates](../data/TorusUnits19.json) · [Exact powers, triple norms and regulator](../scripts/verify_torus_units19.py)

At each real place, complex conjugation $s$ on $M=\Lambda^\vee$ has $(1+s)M=M^s$. Indeed $1+s$ has three nonzero Smith factors, all one. Thus every real point-coordinate character is $\eta+s\eta$, and it takes the positive value $|\eta(u)|^2$ on a torus unit $u$. Every torus unit is totally positive. The existing enumeration of all $\alpha\in\mathcal O_E$ with $T_2(\alpha)=\sum_\sigma|\sigma\alpha|^2\le400$ gives 21 vectors up to sign. Ten lie in $F$, including zero, and the other eleven have mixed real signs. A torus unit in $F$ has cubic norm $u^3=1$, hence equals one. Therefore $T_2(u)>400$ for every nonidentity torus unit. [Height-400 enumeration](../scripts/verify_hunter_lattice19.py) · [Real lattices](../scripts/verify_torus_units19.py)

For one of the two 27-coordinate log vectors $x$, the orthogonal projector onto $\Lambda_\mathbf R$ has diagonal $2/9$. Thus $x_i^2\le 2\|x\|^2/9$. On an integral basis of $\Lambda$, polarization verifies $\sum_i x_i^4=\|x\|^4/12$. If the complete log vector had norm at most $r=31/5$, put $b=r\sqrt{2/9}$. The two fourth moments sum to at most $r^4/12$. The positive Taylor series of $(\cosh(2t)-1-2t^2)/t^4$ bounds each term by its value at $b$. Hence
$$
\min(T_2(u),T_2(u^{-1}))\le\sum_\sigma\cosh(2\log|\sigma u|)
 \le54+2r^2+\frac{27}{16}(\cosh(2b)-1-2b^2)<392.005.
$$
The shortest nonzero vector of the full log lattice has length $\lambda>6.2$. For a six-dimensional lattice of minimum $\lambda$, the sum of the translates of $f(x)=\max(0,1-2\|x\|^2/\lambda^2)$ is at most one. Indeed, at a point where $k$ terms are positive, the sum of the squared distances to those $k$ centers is at least $(k-1)\lambda^2/2$, by the pairwise distance identity. Integrating $f$ over a fundamental domain with its translates gives covolume at least $\pi^3\lambda^6/192$. Dividing the certified covolume $1{,}495{,}071{,}025.587111\ldots$ of $H'$ by this bound gives $[U_T:H']\le162990$. [Fourth moment and index bound](../scripts/verify_torus_index19.py)

For each of the 14,932 primes $\ell\le162990$, reduction at simple roots of the defining polynomial of $E$ modulo primes $p\equiv1\bmod\ell$ gives six independent residue characters on the six generators. The verifier raises each residue to $(p-1)/\ell$, takes discrete logarithms in the order-$\ell$ subgroup and checks rank six over $\mathbf F_\ell$. Hence no nonzero product modulo $\ell$ is an $\ell$-th power in $U_T$. This excludes every possible prime divisor of the index. The torus has trivial torsion, so $H'=U_T$. In primitive invariant-character coordinates the regulator satisfies
$$
18{,}457{,}666.98255692 < R_T < 18{,}457{,}666.98255694 .
$$
The two fixed cocharacter lattices each have Gram determinant 5184. The fixed character pairing has determinant eight at each real place, so the character regulator equals the Euclidean covolume times $8^2/5184=1/81$. [Prime-by-prime certificate](../scripts/verify_torus_index19.py) · [Regulator normalization](RelativeClasses19.md#six-explicit-torus-units-and-their-saturation-at-two)

## The class-number formula

Let $\rho=M\otimes\mathbf C$, viewed over $K$, and write $L(s)$ for its Artin $L$-function, equivalently that of its degree-12 induction to $\mathbf Q$. Put $D=5^6 2^{16}3^8 19^{10}$ and $X=\sqrt D/(2\pi)^6$. The completed function is $X^s\Gamma(s)^6L(s)$ up to a constant independent of $s$. [Conductor and archimedean parameters](RelativeClasses19.md#both-norms-equal-to-one-on-a-six-dimensional-torus)

The normal block kernel $Z$ of order three in the splitting group $G$ of order 1,296 has $M^Z=0$. After inverting three, averaging over $Z$ makes all cohomology of $G$ with these coefficients vanish. At three, a cocycle on the three chosen generators has 18 ternary coordinates. Following the edges of the Cayley graph gives 12 independent linear conditions, and the coboundaries have rank six. Thus $(M/3)^G=0$ and $H^1(G,M/3)=0$. The multiplication-by-three exact sequence gives $H^1(G,M)=H^2(G,M)=0$. Inflation gives $H^1(K,M)=0$, since a profinite group has no nonzero continuous homomorphism to a free abelian group with trivial action. Tate duality identifies $\Sha^1(K,T)^\vee$ with a subgroup of $H^2(G,M)$, so it too is trivial. At each real place the Smith factors of $s-1$ show $(s-1)M=\ker(1+s)$, giving $H^1(K_v,M)=0$. [Cayley graph and lattice verifier](../scripts/verify_torus_local19.py) · [Tate's theorem, Macedo and Newton, Theorem 2.3](https://arxiv.org/abs/1906.03730)

At a finite place $v$, $H^1(I_v,M)$ is dual to the torsion of the inertia coinvariants $\Lambda_{I_v}$. The verifier forms these integral coinvariants and checks that Frobenius fixes their torsion. The following Euler denominators use $Y=(Nv)^{-s}$. All other finite component factors are one. [Local decomposition groups](MiddleValuations19.md) · [Dyadic inertia](DyadicMiddle19.md) · [Smith forms and Frobenius](../scripts/verify_torus_local19.py)

| Place of $K$ | $Nv$ | Euler denominator | Component factor |
|---|---:|---|---:|
| Above 2 | 4 | $(1-Y)^2$ | 1 |
| Above 3 | 9 | $(1-Y)^2$ | 4 |
| Above 5 | 5 | $1+Y^3+Y^6$ | 1 |
| $19^+$ | 19 | $1-Y$ | 1 |
| $19^-$ | 19 | $1-Y$ | 3 |

Tran's formula gives $|L^*(0)|=12hR_T$ for the ordinary class number $h=|\mathrm{Cl}(T)|$. The functional equation gives $|L^*(0)|=XL(1)$. Here $L(1)>0$ by the nonzero leading term and positivity of the Euler product for real $s>1$. Consequently
$$
h=cL(1),\qquad c=\frac{X}{12R_T}<0.470941 .
$$
An upper bound below two therefore suffices. [Tran, Theorem 5.7](https://arxiv.org/pdf/1611.01720#page=21)

## Holomorphy and the Euler factors

Let $H$ be the normal Heisenberg subgroup of order 27, $Z=[H,H]=\langle z\rangle$, and $G^+=C_G(z)$. Its fixed field is $K'=K(\sqrt{-19})$. Indeed $G$ has abelianization of order two, $G^+$ has index two, and the cubic discriminant is $-19$ times a square in $F$. The six-dimensional character on $H$ takes values $6,-3,0$ at the identity, nontrivial elements of $Z$, and $H\setminus Z$, respectively. The two nontrivial $z$-eigenspaces have dimension three. The character of either on $H$ has inner product one with itself, and the representation is faithful on $H$. An element of $G^+$ acting by a scalar on an eigenspace must therefore centralize $H$. The verifier gives $C_G(H)=Z$. Identifying the nine blocks with $H/Z=\mathbf F_3^2$ gives exactly the 216 affine maps with determinant-one linear part. This identifies the projective image on either eigenspace with $\mathbf F_3^2\rtimes\mathrm{SL}_2(3)$. The other coset exchanges the eigenspaces, so $\rho$ is induced from this degree-three constituent over $K'$. [Finite representation certificate](../scripts/torus_euler19.py) · [Cubic discriminant](CubicTower19.md)

Wang's Theorem 1.1 applies over $K'$. It gives a cuspidal automorphic representation of $\mathrm{GL}_3$ whose Euler factors agree with those of the constituent outside finitely many places. On $\Re s>0$, the finitely many omitted Artin factors have no poles, since the eigenvalues have absolute value one. The archimedean Artin factors have poles only at nonpositive real parts, and the reciprocals of the corresponding automorphic local factors are entire. The automorphic completed standard $L$-function is entire. The Artin functional equation therefore gives holomorphy on the entire plane for $B(s)=X^s\Gamma(s)^6L(s)$. Brauer induction expresses $B(s)$ as a quotient of completed Hecke $L$-functions of order at most one, with possible poles cleared by polynomials. Its entireness then gives order at most one by the characteristic bound for a quotient of meromorphic functions. The Euler product and functional equation put all its zeros in $0\le\Re s\le1$. [Wang, Theorem 1.1 and the remark on local matching](https://arxiv.org/html/2609.38231v2#S4)

At every good prime the two degree-9, degree-27 and degree-36 integral models come from the two generators of the bitangent field and their sums on the two orbits of triples. The cycle lengths of the three permutations determine the traces of the first six powers of Frobenius in all 17 cases. Factoring a separable model over the residue field recovers each cycle partition. At 13 and 29 some models have repeated roots, but the remaining partitions still determine all six traces. Newton's identities give the Euler denominator. [Bitangent incidence](MiddleIncidence19.md) · [Euler factors](../scripts/torus_euler19.py) · [Integral matrices and exceptional-model checks](../scripts/torus_euler19.py)

## Bounding the class number across the critical strip

Take $e=1/2$, $s_0=1+e$, and the rational polynomial
$$
P(w)=\frac{10}{11}w+\frac13w^2+\frac1{16}w^3+\frac14w^4=\sum_{k=1}^4 a_k w^k.
$$
Pair a zero $\rho$ with $1-\bar\rho$ and put $w=e/(s_0-\rho)$, $v=e/(s_0-1+\bar\rho)$. The following inequality holds throughout $0\le\Re\rho\le1$.
$$
-\log|(1-w)(1-v)|\ \ge\ \Re\big(P(w)+P(v)\big).
$$
The difference is harmonic in the open strip, invariant under reflection and tends uniformly to zero as $|\Im\rho|\to\infty$. At the two boundary singularities it tends to $+\infty$. On $\Re\rho=1$ set $x=\Re w=|w|^2$, $d=e^2+(1+2e)x$, $b=e^2+(1-e^2)x$. The left side is $\operatorname{atanh} t$, where $t=(d-(1-x)b)/(d+(1-x)b)\in[0,1]$. The first eight positive terms $t+t^3/3+\cdots+t^{15}/15$ bound it from below. Also $\Re v=e(1+e)x/d$ and $|v|^2=e^2x/d$. The verifier computes $\Re w^k,\Re v^k$ by their quadratic recurrences. Subtracting the right side from the truncated series and clearing positive denominators and a factor $x$ gives a degree-37 polynomial. On each quarter of $[0,1]$, substitute $x=(j+(j+1)y)/(4(1+y))$ for $j=0,1,2,3$. Every coefficient after multiplication by $(1+y)^{37}$ is nonnegative. The Lean kernel independently expands the Taylor lower bound on all four quarters before dividing out $x$. With the denominators cleared, the four degree-38 polynomials have 39 nonnegative integer coefficients each. The minimum principle gives the strip inequality. [Exact rational check](../scripts/verify_torus_class19.py) · [Lean coefficient proof](../lean/TorusZero19.lean)

For a real analytic $f$, write
$$
Jf=f(s_0)+\sum_{k=1}^4(-1)^k a_k e^k\,f^{(k)}(s_0)/(k-1)! .
$$
The functional equation and real self-duality make $B(1/2+t)$ even or odd in $t$. Its order-one Hadamard product can therefore pair the zeros about $1/2$, retaining any central zero with its multiplicity. The possible linear exponential in the paired product is constant by symmetry. The real first logarithmic derivatives converge under pairing, and the higher derivatives converge absolutely. Summing the strip inequality gives $\log B(1)\le J\log B$.

Each prime-power term $q^{-ms_0}/m$ in the logarithmic Euler series gets the positive weight $1+\sum_{k=1}^4 a_k(em\log q)^k/(k-1)!$. For the index-two character $\pi=\operatorname{Ind}_{K'}^K\mathbf1$, one has $\chi(g)\le3\pi(g)$ throughout $G$. Outside $G^+$ both traces vanish, and inside $G^+$ the right side is six. Averaging this inequality over the coset $I_v\operatorname{Frob}_v^m$ gives the corresponding bounds even at ramified places. Thus $3\log\zeta_{K'}$ majorizes the entire weighted series term by term. Use the true Euler traces through norm $100{,}000$ and retain this majorant on the tail. The calculation uses $\zeta_{K'}=\zeta L_5 L_{-19} L_{-95}$, enclosing the quadratic Dirichlet factors and derivatives at $3/2$ by finite sums of Hurwitz zeta Taylor series. [Series and interval verifier](../scripts/verify_torus_class19.py)

| Contribution to the upper bound for $\log L(1)$ | Certified value, rounded |
|---|---:|
| $J\log(X^s\Gamma(s)^6)-\log X$ | $0.523853024813$ |
| $J\log\zeta_{K'}$, used with multiplier 3 | $2.043904674900$ |
| Correction to the majorant at 9,680 prime-ideal powers | $-5.307661998849$ |

Using the regulator lower bound in $c=X/(12R_T)$, directed interval arithmetic gives **$h<1.81282$**. Since $h$ is a positive integer, $h=1$.

## Reproduction

Run from the repository root. The height enumeration uses a C++17 compiler. The standalone Lean theorem checks the four polynomial expansions. The optional Lean argument to the index verifier checks all $3^6$ products against the computed cubic residue characters. Python, FLINT and Arb verify the remaining arithmetic certificates. The global deductions are given above.

~~~sh
uv run --python 3.12 verify_hunter_lattice19.py
uv run --python 3.12 verify_torus_units19.py
uv run --python 3.12 verify_torus_index19.py --jobs 16 --lean /opt/lean/bin/lean
uv run --python 3.12 verify_torus_class19.py
/opt/lean/bin/lean -j1 TorusZero19.lean
~~~
