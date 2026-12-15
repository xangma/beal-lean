# A fourth power when the multiplicities above three are even

**Theorem.** Consider all positive primitive $X+Y=H$ in three nonunit integer powers, with reduced labels independently $4$ or odd primes. Suppose every prime above three dividing $XYH$ has even multiplicity and some whole term is a fourth power. Up to exchanging summands, the primitive triples in this branch are exactly

$$
       z^4+\bigl(6(mn)^2\bigr)^3=C^{2s},\qquad
       z^2=27n^6-2m^6,\quad C^s=27n^6+2m^6,
$$

with $m,n$ positive odd, $\gcd(m,3n)=1$, $z,C>1$ and $s$ a prime at least $11$. The square-class and sign argument gives $s\ge5$ directly. Previously established results for $(3,4,5)$ and $(3,4,7)$ give the last restriction. Thus the fourth power must be the odd summand, the even cube has valuation exactly three at two, and the odd height is a square. The fourth-power base $z$ is neither a square nor a cube. In particular this branch admits no whole eighth or twelfth power, at any height.

## The even exponent

Write $c^2-a^2=B^e$, $c>a>1$ odd coprime. To see the placement, the even power is divisible by eight, so the product of the two odd terms is $1$ or $-1\bmod8$. Its squarefree part divides three. It cannot be three since $3$ times an odd square is $3\bmod8$. Coprimality makes each odd term a square, and two odd squares cannot sum to a multiple of eight. Both $a$ and $c$ are nonunit powers. If an odd square carries an odd prime label then so does its root, while the root of a fourth power is square.

The all-square descent excludes a fourth power in any position when $B^e$ is square. Otherwise write $B=dv_0^2$ with $d=2,3,6$ and $e$ an odd prime. The fourth power occurs on an odd term. The existing $e\ge7$ exclusion covers both signs, including $B=2$. These inputs use no minimality. [Split descent](SquareProductDescent.md#the-split-descent) · [Label restrictions and the characteristic-seven check](SquareProductDescent.md#which-labels-remain)

For $e=5$ use Bruin's Theorem 1.2. All coordinates are nonzero and pairwise coprime, as roots of three pairwise coprime terms. If $a=y^2$, then $c^2-y^4=B^5$. The only positive fifth-power base in the nonzero list is $3$, whereas $B$ is even. If $c=y^2$, then $a^2-y^4=(-B)^5$. The only negative base is $-2$, with $a=7$, $y=3$. The resulting $49+32=81$ fails the original power condition on $49$. Bruin obtains the signed list by recovering the parameters of Lemmas 3.5, 3.7 and 3.8 from Proposition 5.1. [Bruin, Theorem 1.2](https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf#page=2) · [Proof](https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf#page=22)

## The signed halves for an even cube

For $e=3$ the positive coprime halves $(c+a)/2,(c-a)/2$ in some order are $O=v^3$ and $D=2u^3$, with $B=2uv$, $v$ odd and $\gcd(2u,v)=1$. Thus $c=O+D$, $a=|O-D|$. If $3\nmid uv$, then $O\equiv\pm1$ and $D\equiv\pm2\bmod9$, so one of the two roots has valuation one at three. Both are proper powers, hence $3\mid uv$. [Half-factorization and cube test](OddSquareNeighbors.md#descent-and-the-exceptional-even-halves)

Write $u=\alpha m^2$, $v=\beta n^2$ with $\alpha,\beta$ positive and squarefree. They are coprime, $\beta$ and $n$ are odd, and $\alpha\beta$ is the squarefree part of $2d$. This gives all the assignments, including arbitrary extra multiplicities at two and three.

| $d$ | $(\alpha,\beta)$ |
|---|---|
| $2$ | $(1,1)$ |
| $3$ | $(6,1),(2,3)$ |
| $6$ | $(3,1),(1,3)$ |

Choose the square root $z$ of whichever of $a,c$ is square. Then $z^2=\epsilon O+\delta D>1$ with $(\epsilon,\delta)$ among $(+,+),(+,-),(-,+)$.

- For $\beta=1$, the sign $\epsilon=-1$ would give $z^2=2u^3-v^3$. If $3\mid u$, the right side is $-1\bmod3$ since $v=n^2$ is a unit. If $3\mid v$, then $3\nmid u$ forces $\alpha=1$ among these three rows, and the right side is $2\bmod3$. Thus $\epsilon=1$, and $(2\delta\alpha m^2/n^2,\,2z/n^3)$ is a rational point of nonzero abscissa on $Y^2=X^3+4$.
- For $(\alpha,\beta)=(2,3)$ we have $z^2=27\epsilon n^6+16\delta m^6$. Reduction modulo three forces $\delta=1$. Now $(3\epsilon n^2/m^2,\,z/m^3)$ is a rational point of nonzero abscissa on $Y^2=X^3+16$.

Both elliptic groups over $\mathbb Q$ have order three, and their two affine points have abscissa zero. This excludes the three assignments with $\beta=1$ and the assignment $(2,3)$. The last model is carried from $y^2+y=x^3$ by $(x,y)\mapsto(4x,8y+4)$. The replay also certifies rank zero and torsion directly on both displayed models. [Curve of conductor 108](https://www.lmfdb.org/EllipticCurve/Q/108/a/2) · [Curve of conductor 27](https://www.lmfdb.org/EllipticCurve/Q/27/a/4)

For $(\alpha,\beta)=(1,3)$ the input is $z^2=27\epsilon n^6+2\delta m^6$ with $3\nmid m$. Modulo three this forces $\delta=-1$, and positivity forces $\epsilon=1$. Modulo eight the square requires $m$ odd. Thus $O>D$, $a=z^2$, $B=6(mn)^2$, and $c=27n^6+2m^6$. Since $c\equiv5\bmod8$ and $c\equiv2\bmod9$, its required whole power has a prime label $s\ge5$. At $s=5$, the primitive signed solution $(B,z,-C^2)$ would contradict Siksek–Stoll's $(3,4,5)$ theorem. At $s=7$, $(z^2,B,C^2)$ would solve $x^2+y^3=t^7$, and none of the nonzero primitive solutions with all bases nonunit in Poonen–Schaefer–Stoll has $|x|$ square. [Siksek–Stoll, Theorem 1.1](https://arxiv.org/pdf/1103.1979#page=2) · [Poonen–Schaefer–Stoll, Theorem 1.1](https://arxiv.org/pdf/math/0508174#page=1)

## Converse and the remaining rational points

Let $\mathcal C$ be the smooth projective genus-two curve $y^2=27-2x^6$. The sextic is separable. Its leading coefficient $-2$ gives no rational point at infinity, and $x=0$ would give $y^2=27$. For every rational point, write $|x|=m/n$ in lowest positive terms. Then $z=|y|n^3$ is an integer since its square is the integer $27n^6-2m^6$. An even $m$ or $n$ gives respectively $3$ or $6\bmod8$ for that square. If $3\mid m$, the square has valuation exactly three at $3$. Thus $m,n$ are odd, $\gcd(m,3n)=1$, and $z^2\equiv7\bmod9$ gives $z>1$. The formula $v_3(B^3)=3+6v_3(n)$ includes $3\mid n$. Indeed, for any $3$-adic unit $m$ and any $3\mid n$, the difference is $1\bmod3$ and the sum is $-1\bmod3$. For prime $s\ge11$ the roots $z=1$ and $C=-1$ modulo three both lift by Hensel. This checks local admissibility at three.

In these primitive coordinates the sole extra test is whether $c=27n^6+2m^6$ is a proper integer power. Indeed $O=27n^6$, $D=2m^6$ are coprime with opposite parity. Their odd sum and difference are coprime to one another and to $6mn$, since a common odd prime would divide both $O$ and $D$. Consequently

$$
 c^2-z^4=(O+D)^2-(O-D)^2=4OD=\bigl(6(mn)^2\bigr)^3
$$

is primitive with three nonunit terms. If $c$ is a proper power the three terms have the asserted labels. Every multiplicity above three is even and some prime above three divides $z$ since $z>1$ and $\gcd(z,6)=1$. The collective gcd is exactly two by the all-height theorem. The signs of $x,y$ leave the triple unchanged. [Multiplicity gcd theorem](../research/results/division.md#common-exponent-of-multiplicities-outside-two-and-three)

Even without requiring $c$ to be a power, $z^2\equiv7\bmod9$ precludes $z$ being a cube. If $z=t^2$, the reconstructed relation gives a primitive $t^8+B^3=c^2$. Bruin's Theorem 1.3 lists just one positive solution with $t>1$, with $t=43$ and $B=96222$. But $96222/6=16037$ lies strictly between $126^2$ and $127^2$, whereas $B/6=(mn)^2$. Thus $z$ is also nonsquare at every rational point. [Bruin, Theorem 1.3](https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf#page=2)

The maps $(x,y)\mapsto(-2x^2,2y)$ and $(x,y)\mapsto(3/x^2,y/x^3)$ land on $Y^2=X^3+108$ and $Y^2=X^3-2$. Pullback of $dX/Y$ gives respectively $-2x\,dx/y$ and $-6\,dx/y$. These form a basis of the differentials, so the induced map from the Jacobian to the product is an isogeny over $\mathbb Q$. On these two curves the point $(1,5)$ maps to $(-2,10)$ and $(3,5)$. Both elliptic groups have rank one and trivial torsion. The four elliptic rank calculations use equal lower and upper bounds from PARI's algebraic descent, after certification of its actual cubic number field in each case. The Jacobian therefore has rank two and misses the rank-strictly-less-than-genus hypothesis of classical Chabauty. [PARI, ellrank](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank)

Bianchi–Padurariu's Theorem 1.2 determines rational points on a specified database. Its 411 curves from the small-discriminant dataset have absolute minimal discriminant at most $10^6$. For $\mathcal C$ the minimal discriminant is $2^{19}3^{21}$. The two supplementary models have minimal discriminants $-2176782336$ and $28880000$, respectively for the palindromic sextic and the Shimura quotient. The theorem supplies no point list for $\mathcal C$. A separate calculation on this curve using their Theorem 2.3 now gives its rational points. [Bianchi–Padurariu, Theorems 1.2 and 2.3](https://arxiv.org/pdf/2212.11635#page=4) · [Database discriminant range](https://math.mit.edu/~drew/genus2curves.html) · [Shimura quotient model](https://raw.githubusercontent.com/ciaran-schembri/Shimura/7dc3ca59dc8286992497043d6c88c02ffb85eec2/ShimDB-v1/Shim-X%2810%2C19%29-g2-%5B1%2C190%5D.m)

Quadratic Chabauty at seven and a Mordell–Weil sieve on the two elliptic quotients at 31 prove that $(\pm1,\pm5)$ exhaust the rational points. Every sign gives $m=n=1$ and $5^4+6^3=29^2$. Since 29 is prime, the required nonunit proper power on the companion never occurs. This excludes every whole fourth power on the $G=2$ branch. [Complete point certificate](SquareBranchRationalPoints.md) · [Fourth-power record](../research/results/squares.md#fourth-power-on-the-square-branch-at-any-height) · [Reduction record](../research/results/squares.md#genus-two-reduction-for-a-square-branch-fourth-power)

Replay the residue tests, certified rank bounds, discriminants and finite box with `uv run --python 3.13 --with cypari==2.5.7 python -B verify_fourth_power_square_branch.py`. The full-file check `lean FourthPowerSquareBranch.lean` verifies the two cleared elliptic identities and the reconstruction over the integers. [Arithmetic replay](../scripts/verify_fourth_power_square_branch.py) · [Lean declarations](../lean/FourthPowerSquareBranch.lean)
