# The two degree-11 isogenies for $A^3+B^5=C^{11}$

Suppose $A,B,C$ are positive, $\gcd(A,B)=1$, $3\mid BC$, and $5\mid AC$. The parameter $t=-B^5/A^3$ of a solution must lift to a point over $K=\mathbb Q(\sqrt5)$ on both genus-two covers of invariant lines. The arithmetic of one explicit cover rules out every finite $s=t/(t-1)$ having poles at the places above $19,31,59$. [Local exclusions](Signature3511.md) · [Genus-two model](HyperellipticModel.md) · [Descent and Chabauty](CuspExclusion.md)

## Why 11 divides $C$

Both residual factors of the Frey Jacobian $J$ have semisimplification $\theta\oplus\theta\omega$, where $\omega$ is the mod-11 cyclotomic character and $\theta=\eta_3\eta_5$. Here $\eta_q$ cuts out $K(\zeta_q)/K$. There is a $K$-isogenous surface $J'$ whose 11-torsion contains two independent lines with character $\theta$. To see this, choose a stable lattice $L$ in each rank-two factor. If $\theta$ occurs as the quotient of $L/11L$, let $L'$ be the inverse image of the other line. Then $11L/11L'\subset L'/11L'$ is isomorphic to $L/L'$ with character $\theta$. If a $\theta$-line already exists, retain $L$. Scale the direct sum of the chosen lattices to contain $T_{11}J$. Its quotient by $T_{11}J$ is a finite Galois-stable subgroup of $J[11^\infty]$. Quotienting $J$ by this subgroup realizes the desired lattice. [Residual character calculation](Signature3511.md#identifying-the-quadratic-character)

Suppose $11\nmid C$. The monic sextic in the local argument is smooth modulo 11, so $J$ and $J'$ have good reduction at both primes above 11. Each completion is $\mathbb Q_{11}$. The unramified character $\theta$ takes value $-1$ on Frobenius since $11\equiv-1\bmod 3$ and $11\equiv1\bmod 5$. The two lines become rational over the unramified quadratic extension. Its absolute ramification index is $1<11-1$, so torsion reduction is injective. Frobenius $\pi$ acts by $-1$ on the reduced subgroup of order 121. [Smoothness certificate](../lean/Signature3511.lean) · [Serre–Tate, good reduction](https://doi.org/10.2307/1970722) · [Katz, Appendix](https://doi.org/10.1007/BF01394256)

Write the common Frobenius polynomial of the reductions of $J$ and $J'$ as $P(T)=T^4-uT^3+vT^2-11uT+121$. The isogenies $[-1]-\pi$ and $[10]-\pi$ both kill the reduced subgroup, and their degrees are $P(-1)$ and $P(10)$. Consequently

$$
121\mid 122+12u+v,\qquad 121\mid 10121-1110u+100v.
$$

These congruences force $u\equiv-2$ and $v\equiv1\bmod11$. Thus the traces of $\pi$ and $\pi^2$ must be $-2$ and $2\bmod11$. Exact point counts over $\mathbb F_{11}$ and $\mathbb F_{121}$ exclude this pair for all 110 residue pairs with $A^3+B^5\ne0\bmod11$, in 15 scaling orbits. Hence $11\mid C$. [Milne, Theorem 9.9 and Proposition 9.20](https://www.jmilne.org/math/CourseNotes/AV110.pdf#page=46) · [Lean congruences](../lean/Signature3511.lean) · [Lean point counts](../lean/SplitPrimeSieve.lean) · [Independent enumeration](../scripts/verify_signature3511.py)

## The curves parametrizing invariant lines

Over $U=\mathbb P^1_K\setminus\{0,1,\infty\}$ take the finite étale scheme of lines in each of the two actual prime-torsion factors of the Frey Jacobian. PVT's new quotient carries $\mathcal O_K$ over $K$, and in this signature the new part is the whole genus-two Jacobian. Since $\mathcal O_K\otimes\mathbb Z_{11}=\mathbb Z_{11}\times\mathbb Z_{11}$, these factors are defined integrally. Each fibre has twelve lines. A $K$-rational line in a specialization gives a $K$-point of this finite étale cover, hence of its smooth projective completion. Changing a stable lattice preserves the residual semisimplification, and scalar twists preserve the projective action. Reducibility in the local argument therefore supplies a line in each actual factor. The integral lattice change used in the separate argument at 11 also has a matrix proof in Lean. [PVT, §2.2](https://arxiv.org/html/2512.17845v1#S2.SS2) · [PVT, §7.1](https://arxiv.org/html/2512.17845v1#S7.SS1) · [Lattice change](../lean/LatticeSwitch.lean)

The two geometric monodromies have determinant 1 and traces $(u,2,-1)$ around $(t=0,1,\infty)$, with $u=3,7$ the roots of $u^2+u-1$ modulo 11. [PVT, §2.1](https://arxiv.org/html/2512.17845v1#S2.SS1)

Write $D=M_0$, $U_1=M_1$. Since $\mathrm{tr}(DU_1)=-1\ne u$, the unipotent $U_1$ is nonidentity. For a fixed vector $e$ of $U_1$, the vectors $e,De$ are independent. Otherwise both matrices would preserve the line of $e$ and $\mathrm{tr}(DU_1)$ would equal $\mathrm{tr}(D)$. In this basis the three matrices are

$$
D=\begin{pmatrix}0&-1\\1&u\end{pmatrix},\qquad
U_1=\begin{pmatrix}1&-1-u\\0&1\end{pmatrix},\qquad
M_\infty=(DU_1)^{-1}.
$$

Each line cover is transitive. On pairs of lines the word $DDU_1DU_1U_1DD$, applied left to right, takes $(\infty,\infty)$ to $(\infty,1)$. Powers of $U_1$ supply the whole row with first coordinate $\infty$. Applying $D$ to that row and then powers of $U_1$ supplies the other eleven rows. Thus the simultaneous cover is geometrically connected. The cycle counts give $2g-2=d-c_0-c_1-c_\infty$ by Riemann–Hurwitz. [Lean branch cycles, transitivity and genera](../lean/IsogenyCover.lean)

| Cover | Degree $d$ | Cycles at $0$ | Cycles at $1$ | Cycles at $\infty$ | Genus |
| --- | ---: | ---: | ---: | ---: | ---: |
| Either single line | 12 | 4 | 2 | 4 | 2 |
| Both lines | 144 | 32 | 14 | 48 | 26 |

## Identifying the explicit curve with the Frey line cover

Use $s=t/(t-1)$. The compact genus-two model gives the degree-12 extension in $x$ defined by $4050xs^2+B(x)s+C(x)=0$, with $z^2=f(x)$ and $s=(D(x)z-B(x))/(8100x)$. At $x=0$ and $x=\infty$ it has one pole each, of orders 1 and 11. On the other sign of $z$ at these points the norm $s\,s^\iota=C(x)/(4050x)$ gives a unit. Exact factorization of the fibres $s=0,1$ gives ramification indices $(1,1,5,5)$ and $(3,3,3,3)$. At these roots $xfD\ne0$, so the multiplicities are the indices on the smooth curve. Their contributions and those of the two poles sum to 26, all the ramification allowed by Riemann–Hurwitz. [Quintic and map](HyperellipticModel.md) · [Ramification certificate](../scripts/verify_belyi_ramification.py)

Choose the base point $s=1/2$ and two counterclockwise diamond-shaped loops around 0 and 1, with disjoint interiors and this common vertex. In the positive embedding of $K$, the following are the resulting permutations of the twelve sheets, labeled $0,\ldots,11$ by increasing $\Re(x)+\Im(x)/8$ at the base point.

$$
\begin{aligned}
s=0:\;&(2\,5\,4\,3\,6)(7\,10\,11\,8\,9),\\
s=1:\;&(0\,2\,1)(3\,7\,5)(4\,6\,8)(9\,11\,10).
\end{aligned}
$$

For each segment the verifier isolates all twelve roots at its midpoint $m$ in complex balls. On a circle $|x-c|=r$ it bounds the midpoint polynomial below using its twelve linear factors and leading coefficient. If $h$ is the segment half-length and $b_k$ are the coefficients of $B(c+X)+8100m(c+X)$, the change along the entire segment is bounded above by $h\sum_k|b_k|r^k+4050h^2(|c|+r)$. A strict inequality between these bounds implies by Rouché's theorem that one root stays in the disk throughout the segment. Endpoint enclosures determine its continuation. The two loops require 822 accepted segments in this embedding and 846 in the conjugate embedding. [Rigorous continuation and simultaneous relabeling](../scripts/verify_monodromy.py) · [FLINT root isolation](https://python-flint.readthedocs.io/en/latest/acb_poly.html#flint.acb_poly.roots)

For the Frey representation, let $A_0,B_1$ denote the positive loops in this same $s$ ordering. Their traces are $u,-1$, respectively, and $T=(B_1 A_0)^{-1}$ has trace 2, since it is conjugate to the monodromy at $s=\infty$, or $t=1$. Here all determinants are 1. We have $A_0T=B_1^{-1}$. Thus the fixed-vector basis argument above puts $A_0=D$, $T=U_1$ and $B_1=(DU_1)^{-1}$. On slopes the latter sends $z$ to $1-1/z$. With the projective line labeled $0,\ldots,10,\infty$, the relabeling

$$
(6,2,10,3,4,5,9,8,7,1,\infty,0)
$$

intertwines **both** computed permutations with this pair for $u=3$. The conjugate real embedding gives the pair with $u=7$. Lean checks the two explicit bijections and both intertwining equations. [Finite permutation proof](../lean/IsogenyCover.lean) · [PVT geometric monodromy](https://arxiv.org/html/2512.17845v1#S2.SS1)

The two loops generate the fundamental group of the three-punctured sphere. Riemann existence therefore identifies the explicit cover with the indicated Frey line cover over $\mathbb C$. The identification is unique. A permutation commuting with monodromy fixes the unique fixed sheet of the order-11 generator, and transitivity forces it to fix every sheet. The isomorphism over the base is algebraic, is defined over $\overline K$ by the finite isomorphism scheme of the covers, and is fixed by every element of $\operatorname{Gal}(\overline K/K)$ by uniqueness. It therefore descends to $K$ and extends to the smooth projective normalizations. A stable line over any ordinary $t\in K$ consequently gives a point on the explicit $K$-curve even at a collision of plane coordinates. This argument certifies the identification directly from the small model. [Riemann existence, Corollary 2.1.2](https://www2.math.upenn.edu/~harbater/patch35a.pdf) · [Exclusion of the Beal parameters](CuspExclusion.md)

## Reconstruction from the Hilbert modular polynomial

Put $s=t/(t-1)=B^5/C^{11}$. The Igusa invariants of the Frey family give the Elkies–Kumar coordinates $g=-3/10$, $h=27/(3125s)$ on the Humbert surface of discriminant 5. The Igusa–Clebsch coordinates agree with their Corollary 15 after scaling in weights $(1,2,3,5)$ by $8000t^2$. The two lifts to the Hilbert surface have $z=\pm54\sqrt5/(125t)$. The conversion $g=-x/(6y^2)$, $h=x^2/y^5$ then gives the symmetric Gundlach coordinates $x=253125s^2$, $y=375s$. [Frey invariants, proof of Proposition 7.4](https://arxiv.org/html/2512.17845v1#S7.Thmprop4) · [Booker et al., equation (4.1.2)](https://arxiv.org/abs/1602.03715) · [Elkies–Kumar, Corollary 15 and Theorem 16](https://msp.org/ant/2014/8-10/ant-v8-n10-s.pdf#page=27) · [Milio–Robert, equation (27)](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/modular_hilbert.pdf) · [Lean coordinate identities](../lean/IsogenyCover.lean)

Milio’s published symmetric level-11 polynomial gives a candidate equation for the first quotient invariant $Y$ of the isogenies at the two primes over 11. Substituting $x,y$ gives a polynomial of degree 24 in $Y$. Its two conjugate factors have degree 12. The 24 coordinates are generically distinct, as witnessed at $s=1/2$. The stored factor $G(s,Y)$ has degree 24 in $s$. The coefficient entry `coefficients[j][i] = [a,b]` gives the term $(a+b\sqrt5)s^iY^j$. Its smooth projective normalization is the genus-two curve above. Milio and Robert describe recovering the archive coefficients by numerical interpolation. The ramification and monodromy certificates above independently identify this particular specialization. [Coefficient file](../data/IsogenyCover.json) · [Published level-11 data](https://members.loria.fr/EMilio/files/PolQ5Gundlach-11.tar.gz) · [Milio–Robert, §3.3](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/modular_hilbert.pdf#page=18)

The verifier compares all 25 coefficients of $GG^\sigma$ with the published specialization after making both monic in $Y$. It checks that the norm has no parameter-only factor and that its leading coefficient has no rational zero, using reduction modulo 31. As an independent test it factors both degree-12 polynomials at every separable degree-24 fibre over the six split primes from 19 through 61. In all 207 fibres the factor degrees agree with the Frobenius orbit lengths allowed by point counts on the original Frey curve. [Exact verification](../scripts/isogeny_cover.py)

## Bounded search in the base parameter

For rational $t<0$, a $K$-root of $G$ gives one of $G^\sigma$ by conjugation. At a separable fibre a root corresponds to a line. At a collision a root is still necessary. For $t=-a/b$ in lowest terms, the search tests $s=a/(a+b)$ at both embeddings above each split prime $13\le p\le200$. A global point gives a projective root in each reduction. The sieve retains a residue whenever the leading coefficient vanishes, and skips a prime if $p\mid a+b$.

Every one of the **608,383** negative fractions with $\max(a,b)\le1000$ fails a local test. For a primitive solution the height of $t$ is $\max(B^5,A^3)\ge C^{11}/2$. On the explicit quintic, 2-descent and a calculation at both primes over 19 exclude every candidate having the forced poles at 19, 31 and 59. This leaves open the broader problem of describing all $K$-points with rational $0<s<1$ and unrestricted denominators. [Quintic model](HyperellipticModel.md) · [Proof at all heights](CuspExclusion.md)

Run from the repository root to rebuild the Lean certificates, compare the published coefficients, and reproduce the bounded search.

```sh
lake build
curl -fL https://members.loria.fr/EMilio/files/PolQ5Gundlach-11.tar.gz -o /tmp/PolQ5Gundlach-11.tar.gz
uv run --python 3.12 isogeny_cover.py --archive /tmp/PolQ5Gundlach-11.tar.gz --t=-1 --height 1000
```
