# Rational descent on cube-free partitions

**No primitive equality in three nonunit powers has cube-free product part $2540=2^2\cdot5\cdot127$.** This holds at every height with the three reduced labels independently 4 or odd primes. The marked curve has rank one. All four nonconstant unordered partitions of these primes give plane cubics soluble over every completion of $\mathbb Q$. The obstruction is in the rational descent image.

## The image criterion

Take $X+Y=H$ primitive and positive, write $XYH=nt^3$ with $n>1$ cube-free, and put $S=\{q:q\mid n,\ q\text{ prime}\}$. Use the rational model
$$
 J_n:\ v(v+n)=u^3,\qquad (x,y)=(4u,8v+4n)\ \text{on }E'_n:\ y^2=x^3+16n^2.
$$
The rational 3-isogeny descent homomorphism $\alpha:J_n(\mathbb Q)\to\mathbb Q^\times/\mathbb Q^{\times3}$ sends an affine point with $v\ne0$ to $[v]$, the origin to 1 and $T=(0,0)$ to $[1/n]$. Indeed $y-4n=8v$. Removing a cube from $4n$ by Weierstrass scaling in Cohen–Pazuki's normalization changes $y-4n$ by a cube factor. The point $-T=(0,-n)$ maps to $[n]$. At $q\nmid n$, if $v_q(v)>0$ then $v+n$ is a unit, and if $v_q(v)<0$ then $v_q(v+n)=v_q(v)$. The equation gives $3\mid v_q(v)$ in either case. Thus the image is supported on $S$. Signs are cubes in $\mathbb Q$. [Cohen–Pazuki, Definition 1.3, Proposition 1.4 and Theorem 3.1](https://arxiv.org/pdf/0903.4963#page=4)

On this support the vector $(v_q(\alpha)/v_q(n))_{q\in S}$ over $\mathbb F_3$ determines the class. The quotient by constant vectors corresponds exactly to the quotient by $\langle[n]\rangle$. The marked point is $(-XY/t^2,-XY^2/t^3)$. Its vector assigns $1,2,0$ to the primes occupying $X,Y,H$ respectively, since each $q\mid n$ occupies just one term and $v_q(XYH)\equiv v_q(n)\bmod3$. Translation by $T$ subtracts one and negation reverses signs. These operations give all six permutations of the terms. [Marked-point proof](CubicSupport.md)

More precisely, let $a,b,c$ be the three assigned positive coefficients, with $abc=n$. A nonconstant assignment has a rational point on $a h^3+b k^3=c$ exactly when $[ab^2]$ belongs to $\operatorname{im}\alpha$. The forward map sends $(h,k)$ to
$$
 u=-ab h k,\qquad v=-ab^2 k^3,\qquad v+n=a^2 b h^3 .
$$
Conversely, choose $k\in\mathbb Q$ with $k^3=-v/(ab^2)$ and put $h=-u/(abk)$. The curve equation gives the displayed value of $v+n$ and hence the diagonal equation. A nonconstant vector excludes $O,\pm T$. Also no two of the three pairwise coprime cube-free coefficients have cube ratio in a nonconstant partition, so its projective cubic has no rational point on a coordinate axis. This accounts for signs by taking signed cube roots. [Homogeneous descent criterion](https://arxiv.org/pdf/0903.4963#page=7)

Clearing denominators to primitive projective coordinates gives pairwise coprime integer terms. A prime dividing two terms divides all three. Outside $abc$ it then divides all coordinates. At a prime of $abc$ both unit-coefficient terms would be divisible by the prime cubed, forcing the same on the remaining term. Its coefficient has valuation 1 or 2, so again all coordinates would share the prime. Thus a rational nonconstant class gives a primitive additive triple up to signs and permutations. The original power labels impose further conditions on these integers.

The full image can be computed from any subgroup of certified finite index prime to 3, since the target has exponent three. If its projection is zero, every prime of $n$ belongs to one term and the other two terms are integer cubes, with unrestricted cube factors. For even $n$ the occupied term is even. Isolating it gives a primitive signed sum of two nonzero cubes equal to a positive even $Z^e$. When it is a summand, use $H-Y=X$ or $H-X=Y$, absorbing the minus sign in a cube root. Its actual label $e$ cannot be 3 since $n>1$. Chen–Siksek's Theorem 2 covers $e=4,5,7,11,13$. At every prime $e\ge17$ their Proposition 2.1(i) requires $Z$ odd. Its normalization holds because the product of the first cube root and $Z$ is even. This proves the exclusion. [Signed two-cube theorem](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3)

## A rank-one criterion from a sum of two cubes

Suppose $r^3+s^3=n$ with $r,s\in\mathbb Q^\times$, and a certified upper bound for the rank of $J_n(\mathbb Q)$ is one. Set $G=(-rs,-r^3)$, so $\alpha(G)=1$. It suffices to find one prime $\ell\nmid3n$, $\ell\equiv8\bmod9$, with $[(\ell+1)/3]\bar G\ne O$. The displayed model has discriminant $-27n^4$. This criterion requires arithmetic of $n$ beyond the marked point supplied by the equality.

In fact $\#J_n(\mathbb F_\ell)=\ell+1$, since each $v$ gives exactly one cube root $u$. The rational 3-primary torsion is $\langle T\rangle$. The Weil pairing precludes two independent rational 3-torsion points, and $\alpha(T)\ne1$ precludes $3Q=\pm T$ over $\mathbb Q$. Every rational point of order coprime to 3 is three times another such point. If $G$ were three times a rational point modulo torsion, it would have the form $3Q+jT$. Reducing and multiplying by $(\ell+1)/3$ kills both terms, since $9\mid\ell+1$. Thus $G$ has infinite order and its class generates a subgroup of index prime to 3 in the free rank-one quotient. With torsion it computes the full image, which is exactly $\langle[n]\rangle$. This proves the criterion for every $n>1$ satisfying its hypotheses, and excludes each even such $n$.

## The certificate at 2540

Here $7^3+13^3=2540$, giving $G=(-91,-343)$. PARI's algebraic two-descent on $[0,0,2540,0,0]$, with $G$ supplied, returns rank bounds $[1,1]$. Only the unconditional upper bound is needed. At the good prime 17, the reduced curve has 18 points and $3\bar G=(0,0)$, $6\bar G=(0,10)\ne O$. Thus $G$ and torsion suffice at 3. In particular the entire rational image is $\{1,[2540],[2540]^2\}$. The primitive sum that gives $G$ has two actual cubes. Its third term has $v_5(2540)=1$. [PARI's rank algorithm](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank) · [Exact replay](../scripts/verify_rational_cube_partitions.py)

In the earlier character matrix the only row is at 127. Both $2^{42}$ and $5^{42}$ are 1 modulo 127. The row is zero and the nullity is three. For **every** assignment of the three blocks $4,5,127$, the diagonal cubic has local points as follows. [Local matrix](FixedCubeHeight.md#the-coefficient-assignment-as-a-linear-equation)

- At 2 and 5 the ratio of the two unit coefficients, with either sign, is a unit cube by simple-root lifting. At 127 the other coefficients are products of 4 and 5, both cubes modulo 127. The same lifting applies.
- At 3 the unsigned coefficient residues modulo 9 are either $2,1,1$ or $4,5,1$, up to permutation, since $127\equiv1\bmod9$. In each case a pair agrees up to sign. Their signed ratio is a cube in $\mathbb Z_3^\times$, whose unit cubes are precisely the residues $\pm1\bmod9$. Setting the third coordinate to zero gives a local point at each of these four primes.
- At all remaining finite places the reduction is a smooth plane cubic. The Weil bound gives a point and Hensel lifting applies. A smooth local point can be perturbed off the three axes, which meet the cubic in finitely many points. At infinity positive real coordinates solve $a h^3+b k^3=c$ after a common positive rescaling of $h,k$. [Cohen–Pazuki, Lemma 5.3](https://arxiv.org/pdf/0903.4963#page=18)

Of the 27 assignments, three are constant and the other 24 form four orbits of size six. For example, $20h^3+127k^3=w^3$ would give the rational vector $(1,1,2)$ in columns $2,5,127$. Each of the four nonconstant cubics fails over $\mathbb Q$ by the same image computation. The test at 17 certifies saturation of a **global** rank-one group.

For $n=1$ all three terms are cubes and Fermat's theorem applies. For odd $n>1$ a zero projected image still permits an odd perfect-power target in the signed two-cube equation, subject to the other two-cube restrictions. A nonconstant rational class at any $n$ still requires a point realizing all three integer powers. The certificate establishes one strict input. Infinitude of such positive-rank inputs would require further arithmetic.

Run `uv run --python 3.13 --with cypari==2.5.7 python -B verify_rational_cube_partitions.py` from the repository root. The script checks the rank bounds with PARI 2.15.4, the reduction at 17, the matrix, and Hensel seeds at $2,3,5,127$ for all 27 assignments. Solubility at the remaining places and the all-height implication are written proofs.
