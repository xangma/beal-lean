# The two degree-11 isogenies for $A^3+B^5=C^{11}$

Suppose $A,B,C$ are positive, $\gcd(A,B)=1$, $3\mid BC$, and $5\mid AC$. A solution must satisfy **$831{,}750{,}242{,}070\mid C$**. Its parameter $t=-B^5/A^3$ must also lift to a point over $K=\mathbb Q(\sqrt5)$ on an explicit genus-two curve. No negative rational $t$ of height at most 1,000 lifts. The set of lifts at larger heights remains undetermined. [Earlier local exclusions](Signature3511.md) · [Genus-two equation](IsogenyCover.json)

## Why 11 divides $C$

Both residual factors of the Frey Jacobian $J$ have semisimplification $\theta\oplus\theta\omega$, where $\omega$ is the mod-11 cyclotomic character and $\theta=\eta_3\eta_5$. Here $\eta_q$ cuts out $K(\zeta_q)/K$. There is a $K$-isogenous surface $J'$ whose 11-torsion contains two independent lines with character $\theta$. To see this, choose a stable lattice $L$ in each rank-two factor. If $\theta$ occurs as the quotient of $L/11L$, let $L'$ be the inverse image of the other line. Then $11L/11L'\subset L'/11L'$ is isomorphic to $L/L'$ with character $\theta$. If a $\theta$-line already exists, retain $L$. Scale the direct sum of the chosen lattices to contain $T_{11}J$. Its quotient by $T_{11}J$ is a finite Galois-stable subgroup of $J[11^\infty]$. Quotienting $J$ by this subgroup realizes the desired lattice. [Residual character calculation](Signature3511.md#identifying-the-quadratic-character)

Suppose $11\nmid C$. The monic sextic in the local argument is smooth modulo 11, so $J$ and $J'$ have good reduction at both primes above 11. Each completion is $\mathbb Q_{11}$. The unramified character $\theta$ takes value $-1$ on Frobenius since $11\equiv-1\bmod 3$ and $11\equiv1\bmod 5$. The two lines become rational over the unramified quadratic extension. Its absolute ramification index is $1<11-1$, so torsion reduction is injective. Frobenius $\pi$ acts by $-1$ on the reduced subgroup of order 121. [Smoothness certificate](Signature3511.lean) · [Serre–Tate, good reduction](https://doi.org/10.2307/1970722) · [Katz, Appendix](https://doi.org/10.1007/BF01394256)

Write the common Frobenius polynomial of the reductions of $J$ and $J'$ as $P(T)=T^4-uT^3+vT^2-11uT+121$. The isogenies $[-1]-\pi$ and $[10]-\pi$ both kill the reduced subgroup, and their degrees are $P(-1)$ and $P(10)$. Consequently

$$
121\mid 122+12u+v,\qquad 121\mid 10121-1110u+100v.
$$

These congruences force $u\equiv-2$ and $v\equiv1\bmod11$. Thus the traces of $\pi$ and $\pi^2$ must be $-2$ and $2\bmod11$. Exact point counts over $\mathbb F_{11}$ and $\mathbb F_{121}$ exclude this pair for all 110 residue pairs with $A^3+B^5\ne0\bmod11$, in 15 scaling orbits. Hence $11\mid C$. Multiplying the previous divisor by 11 gives the stated result. [Milne, Theorem 9.9 and Proposition 9.20](https://www.jmilne.org/math/CourseNotes/AV110.pdf#page=46) · [Lean congruences](Signature3511.lean) · [Lean point counts](SplitPrimeSieve.lean) · [Independent enumeration](verify_signature3511.py)

## The curves parametrizing invariant lines

Over $U=\mathbb P^1_K\setminus\{0,1,\infty\}$ each rank-two factor defines a degree-12 cover whose fibre consists of the lines in $\mathbb F_{11}^2$. A $K$-point over $t$ is a Galois-stable line in the specialized factor. The two geometric monodromies have determinant 1 and traces $(u,2,-1)$ around $(0,1,\infty)$, with $u=3,7$ the roots of $u^2+u-1$ modulo 11. [Pacetti–Villagra Torcomian, §2.1 and §7.1](https://arxiv.org/html/2512.17845v1#S2.SS1)

Write $D=M_0$, $U_1=M_1$. Since $\mathrm{tr}(DU_1)=-1\ne u$, the unipotent $U_1$ is nonidentity. For a fixed vector $e$ of $U_1$, the vectors $e,De$ are independent. Otherwise both matrices would preserve the line of $e$ and $\mathrm{tr}(DU_1)$ would equal $\mathrm{tr}(D)$. In this basis the three matrices are

$$
D=\begin{pmatrix}0&-1\\1&u\end{pmatrix},\qquad
U_1=\begin{pmatrix}1&-1-u\\0&1\end{pmatrix},\qquad
M_\infty=(DU_1)^{-1}.
$$

Each line cover is transitive. On pairs of lines the word $DDU_1DU_1U_1DD$, applied left to right, takes $(\infty,\infty)$ to $(\infty,1)$. Powers of $U_1$ supply the whole row with first coordinate $\infty$. Applying $D$ to that row and then powers of $U_1$ supplies the other eleven rows. Thus the simultaneous cover is geometrically connected. The cycle counts give $2g-2=d-c_0-c_1-c_\infty$ by Riemann–Hurwitz. [Lean branch cycles, transitivity and genera](IsogenyCover.lean)

| Cover | Degree $d$ | Cycles at $0$ | Cycles at $1$ | Cycles at $\infty$ | Genus |
| --- | ---: | ---: | ---: | ---: | ---: |
| Either single line | 12 | 4 | 2 | 4 | 2 |
| Both lines | 144 | 32 | 14 | 48 | 26 |

## An equation over $\mathbb Q(\sqrt5)$

Put $s=t/(t-1)=B^5/C^{11}$. The Igusa invariants of the Frey family give the Elkies–Kumar coordinates $g=-3/10$, $h=27/(3125s)$ on the Humbert surface of discriminant 5. The Igusa–Clebsch coordinates agree with their Corollary 15 after scaling in weights $(1,2,3,5)$ by $8000t^2$. The two lifts to the Hilbert surface have $z=\pm54\sqrt5/(125t)$. The conversion $g=-x/(6y^2)$, $h=x^2/y^5$ then gives the symmetric Gundlach coordinates $x=253125s^2$, $y=375s$. [Frey invariants, proof of Proposition 7.4](https://arxiv.org/html/2512.17845v1#S7.Thmprop4) · [Booker et al., equation (4.1.2)](https://arxiv.org/abs/1602.03715) · [Elkies–Kumar, Corollary 15 and Theorem 16](https://msp.org/ant/2014/8-10/ant-v8-n10-s.pdf#page=27) · [Milio–Robert, equation (27)](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/articles/modular_hilbert.pdf) · [Lean coordinate identities](IsogenyCover.lean)

Milio’s symmetric level-11 polynomial records the first quotient invariant $Y$ for the isogenies at the two conjugate primes over 11. Substituting $x,y$ gives a polynomial of degree 24 in $Y$. Its two conjugate degree-12 factors are the individual line covers. Indeed, the 24 quotient coordinates are generically distinct, as witnessed at $s=1/2$, and geometric monodromy is transitive on each set of 12 lines. The stored factor $G(s,Y)$ has degree 24 in $s$. The coefficient entry `coefficients[j][i] = [a,b]` gives the term $(a+b\sqrt5)s^iY^j$. Its smooth projective normalization is the genus-two curve above. The equation $G^\sigma=0$ with $\sigma(\sqrt5)=-\sqrt5$ gives the other cover. [Coefficient file](IsogenyCover.json) · [Published level-11 data](https://members.loria.fr/EMilio/files/PolQ5Gundlach-11.tar.gz) · [Archive format](https://members.loria.fr/EMilio/files/README-Gundlach-Q5-Split)

The verifier compares all 25 coefficients of $GG^\sigma$ with the published specialization after making both monic in $Y$. It checks that the norm has no parameter-only factor and that its leading coefficient has no rational zero, using reduction modulo 31. As an independent test it factors both degree-12 polynomials at every separable degree-24 fibre over the six split primes from 19 through 61. In all 207 fibres the factor degrees agree with the Frobenius orbit lengths allowed by point counts on the original Frey curve. [Exact verification](isogeny_cover.py)

## Rational parameters and the remaining question

For rational $t<0$, a $K$-root of $G$ gives one of $G^\sigma$ by conjugation. At a separable fibre a root corresponds to a line. At a collision a root is still necessary. For $t=-a/b$ in lowest terms, the search tests $s=a/(a+b)$ at both embeddings above each split prime $13\le p\le200$. A global point gives a projective root in each reduction. The sieve retains a residue whenever the leading coefficient vanishes, and skips a prime if $p\mid a+b$.

Every one of the **608,383** negative fractions with $\max(a,b)\le1000$ fails a local test. For a primitive solution, however, the height of $t$ is $\max(B^5,A^3)\ge C^{11}/2$. The remaining geometric question is which $K$-points on the genus-two normalization map to rational $0<s<1$. The next step for a Jacobian descent or Mordell–Weil sieve is to obtain a small hyperelliptic equation and its map to $s$.

Run from the repository root to rebuild the Lean certificates, compare the published coefficients, and reproduce the bounded search.

```sh
lake build
curl -fL https://members.loria.fr/EMilio/files/PolQ5Gundlach-11.tar.gz -o /tmp/PolQ5Gundlach-11.tar.gz
uv run --python 3.12 isogeny_cover.py --archive /tmp/PolQ5Gundlach-11.tar.gz --t=-1 --height 1000
```
