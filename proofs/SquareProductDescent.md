# Descent when all three terms are squares

Let $X+Y=H$ be primitive and positive, with three nonunit integer powers and independent reduced labels $4$ or odd primes. Write $T=XYH$. If all $v_\ell(T)$ for $\ell\ge5$ are even, the two odd terms must be coprime squares. Indeed, their product is $1$ or $7\bmod8$ since the even term is divisible by eight. Its only possible nonsquare class would be three times an odd square, which is $3\bmod8$. Two odd squares cannot sum to a multiple of eight. Consequently
$$
                  H=c^2,\qquad c^2-a^2=B^e=d b^2,\qquad
                  d\in\{1,2,3,6\},
$$
where $c>a>1$ are odd, $b$ is positive and even, and $\gcd(ac,db)=\gcd(a,c)=1$. Each of $a,c$ is a nonunit power. The square root of an original fourth power is a square, and an odd prime label survives taking a square root. At least one of $a,c$ is a nonsquare, by the theorem on differences of coprime fourth powers. [Odd-term reduction](FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms) · [Fourth-power difference theorem](https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1)

## The split descent

**Theorem.** At no height can all three terms be squares if any term is a fourth power. In every other all-square equality, write $a=A_0^r$, $b=B_0^t$, $c=C_0^s$ with odd prime root labels. The equality gives a strictly smaller primitive positive three-power equality with labels $r,r,t$ and height at most $\sqrt{2(c+a)}<2H^{1/4}$. Thus **a least counterexample has nonsquare product**, with no support restriction or common exponent required. [Research record](../research/results/squares.md#descent-from-a-primitive-equality-in-three-squares)

Here $d=1$. Choose root label $2$ for any of $a,b,c$ that is a square, retaining an odd prime label otherwise. In particular $b$ is a proper power since $b^2=B^e$. The positive integers $c+b,c-b$ are odd and coprime, and their product is $a^2=A_0^{2r}$. Thus
$$
                 c+b=h^{2r},\qquad c-b=j^{2r}
$$
for coprime positive odd $h>j$. If $j=1$, the consecutive nonunit powers $b,c$ would be $8,9$. This gives $a^2=17$. Hence $j>1$. [Mihăilescu, theorem on consecutive powers](https://doi.org/10.1515/crll.2004.048)

Put $U=h^r$, $V=j^r$. The factors $U+V,U-V$ have gcd two and product $2b$. Exactly one is $2\bmod4$. Divide **that** factor by two. The two resulting integers are coprime with product $b=B_0^t$, so each is a $t$th power. The untouched even factor gives
$$
                     h^r+j^r=w^t\quad\text{or}\quad h^r-j^r=w^t
$$
with $w$ even. For $r,t\ge3$ all three bases exceed one. Coprimality follows from $\gcd(h,j)=1$. Put the largest term on the right. Its size is at most $U+V$, whose square is $2c+2UV=2(c+a)<4c$. This is a strict decrease from $H=c^2$. The label on $c$ can differ from both $r$ and $t$.

**Fourth powers.** The following exclusions hold before using least height.

- If $c=C_0^2$, then $h^{2r}+j^{2r}=2C_0^2$. Bennett–Skinner's Theorem 1.1 with $n=2r\ge4$, $C=2$ excludes coprime positive $h>j$ in every such case. Its exceptions at $C=2$ have a negative input. If $a,b$ are both squares, the same theorem at $n=4,C=1$ excludes the sum of two fourth powers equal to a square. [Bennett–Skinner, Theorem 1.1](https://doi.org/10.4153/CJM-2004-002-2)
- If exactly one leg $a$ or $b$ is a square and the other is a cube, the original equation is $x^4+y^6=c^2$ with nonzero coprime inputs. Bruin's Theorem 1 has no such primitive solution. If $b$ is a square and $r\ge5$ is prime, the untouched factor above gives $h^r+(\pm j)^r=w^2$. Theorem 1.1 with $C=1$ excludes both signs. [Bruin, Theorem 1](https://doi.org/10.1023/A:1001529706709) · [Bennett–Skinner](https://doi.org/10.4153/CJM-2004-002-2)
- It remains to take $a$ square and $b=B_0^t$ with $t\ge5$ prime. Then $2b=h^4-j^4$. Set $m=(h+j)/2$, $n=(h-j)/2$, positive coprime integers of opposite parity, and $S=m^2+n^2$. The identity $4mnS=b$ makes every valuation at an odd prime in $m^2n^2S$ divisible by $t$, since $m,n,S$ are pairwise coprime. Its dyadic valuation is $2(t v_2(B_0)-2)\ge6$. Apply the odd-prime witness lemma to the **primitive additive sum** $m^2+n^2=S$. It gives an odd prime $\ell$ with $t\nmid v_\ell(m^2n^2S)$, a contradiction. The lemma applies to every such sum with $8\mid m^2n^2S$ and prime $t\ge5$. [Odd-prime witness lemma and its proof via Ribet's Theorem 3](FreyDivisionFields.md#the-equality-supplies-a-transvection)

## The two norm factors outside the split case

For every $d$ above, the coprime positive halves of $c+a,c-a$ satisfy
$$
 \frac{c+a}{2}=F m^2,\qquad \frac{c-a}{2}=J n^2,\qquad
 FJ=d,\qquad b=2mn.
$$
Indeed their product is $d(b/2)^2$ and $d$ is squarefree. With $z_-=a+b\sqrt{-d}$ and $z_+=c+b\sqrt d$, the same $F,m,n$ give
$$
              Fz_-=(Fm+n\sqrt{-d})^2,\qquad
              Fz_+=(Fm+n\sqrt d)^2 .
$$
At $d=1$ the real algebra is $\mathbb Q\times\mathbb Q$ with factors $c\pm b$. For $d>1$ take ideals in the two maximal orders. Both $z_\pm$ are units above $2db$ since their norms are $c^2,a^2$. In particular the displayed factor $F$ cancels exactly, including at primes above two and three. At any $q\mid c$, the residue $a/b$ gives a square root of $-d\bmod q$, and the trace $2a$ is a unit. Thus exactly one prime over $q$ occurs in $(z_-)$ with valuation $2v_q(c)$. At $q\mid a$ use $c/b$, $d$ and $2c$ for $(z_+)$. All other valuations of the respective ideals are zero. At three specifically, $3\mid db$ makes both factors units. If $3\nmid db$, reduction of $a^2+d b^2=c^2$ modulo three forces $3\mid a$ for $d=1$ and $3\mid c$ for $d=2$, with the split valuations just computed.

In particular $(z_-)$ is a $2s$th ideal power for $c=C_0^s$, and $(z_+)$ is a $2r$th ideal power for $a=A_0^r$, including root label two. In the imaginary fields the unit groups have orders $4,2,6,2$ for $d=1,2,3,6$ respectively. The class numbers are one except for class number two at $-6$. Indeed the quadratic Minkowski bound at $-6$ leaves the ramified primes over two and three, whose product is $(\sqrt{-6})$ and whose squares are principal. There is no element of norm two. For the other imaginary fields the bound is below two.

Consequently $z_-$ is an actual $s$th power for every **odd** prime $s$ on $c$. Its $s$th ideal root is principal, and the units are $s$th powers except possibly at $d=s=3$. There $2$ is inert in the Eisenstein integers. Reducing $z_-=\epsilon\gamma^3$ modulo two gives $\epsilon=1$ in $\mathbb F_4^\times$, since $a$ is odd, $b$ even and the cube of every nonzero residue is one. Of the six units only $\pm1$ reduce to one, and both are cubes. For a fourth-power label the explicit identity instead gives the square class $[z_-]=[F]$.

In the three real fields the class number is one by the quadratic Minkowski bound, using $2+\sqrt6$ of norm $-2$ at $d=6$. Thus $z_+$ is a $2r$th power up to a totally positive unit of norm one. Those units have rank one, and $[z_+]=[F]$ modulo squares. For a positive squarefree divisor $F$ of $d$, $F$ is a square in the real field exactly when $F=1$ or $d$, and in the imaginary field exactly when $F=1$. These assertions follow by squaring $x+y\sqrt{\pm d}$ with rational $x,y$.

Even granting all the required element roots, the split descent has a rationality obstruction for every $d>1$. Let $U,V$ be the positive square roots of $c\pm b\sqrt d$. Then $(U/V)^2$ is strictly greater than one and its quadratic conjugate is its reciprocal. No common scaling makes $U,V$ both rational. Moreover $(U\pm V)^2=2(c\pm a)$ since $UV=a$. In the imaginary factorization take conjugate square roots $I,\bar I$ of $a\pm b\sqrt{-d}$. Then $I\bar I=c$ and $(I\pm\bar I)^2=2(a\pm c)$. Both recover the same absolute values $4O,4D$, where the odd and even halves of $c\pm a$ are $O=v^e$, $D=2^{e-2}u^e$ and $B=2uv$. In particular $v_2(4O)=2$ precludes every exponent at least three on that term. Extra multiplicities in $D$ or $2D$ can give the previously known descents. A new argument would have to transfer three rational powers through this step. [Earlier half-factor tests](OddSquareNeighbors.md#descent-and-the-exceptional-even-halves)

For instance $7^2+2^5=3^4$ has $d=2$ and $c\pm b\sqrt d=9\pm4\sqrt2=(1\pm2\sqrt2)^2$. The imaginary factor is $7+4\sqrt{-2}=-(1+\sqrt{-2})^4$. The rational ratio obstruction persists with these explicit generators. This control has two genuine powers, even base two and only a square on $49$. [Exact replay](../scripts/verify_square_product_descent.py)

## Which labels remain

A minimum-height equality with multiplicity gcd $G=2$ above three must therefore have $d\in\{2,3,6\}$, odd prime $e$ and $B=d v_0^2$ for an integer $v_0$. The earlier theorem forces at least two distinct odd prime divisors of this $B$. Two further restrictions hold at every height. [Odd-square-neighbor theorem](OddSquareNeighbors.md#descent-and-the-exceptional-even-halves) · [Label restriction record](../research/results/squares.md#label-restrictions-with-even-multiplicities-above-three)

- Two terms cannot both admit the same prime exponent $p\ge5$. Isolate the third term as $Cz^2$, where $C=1$ or $d$. Absorb the two signs into the $p$th roots. Bennett–Skinner's Theorem 1.1 covers every $C\in\{1,2,3,6\}$ and the coprime nonunit inputs. Its sole exception in this range is at $(p,C)=(5,2)$ with a unit input. [Theorem 1.1](https://doi.org/10.4153/CJM-2004-002-2)
- If $e\ge7$, neither odd term can be a fourth power. Such a placement would make $O+D$ or $|O-D|$ a square, giving $x^e+2^{e-2}y^e=z^2$ with signed $x=\pm v,y=\pm u$ and pairwise coprime nonzero $x,y,z$. For $B>2$ one has $|xy|=B/2>1$. Bennett–Skinner's Theorem 1.2 applies with $C=1$ and $e-2\ge2$, with no exception. For $B=2$, the roots would be $2^{e-2}\pm1$. The smaller is $7\bmod8$. If the larger were a square $z^2$, the two even powers of two $z-1,z+1$ would have to be $2,4$, giving $e=5$. This fourth-power test in fact only uses the two odd squares and the genuine even power. [Theorem 1.2](https://doi.org/10.4153/CJM-2004-002-2)

For the use of Bennett–Skinner at exponent seven, Bennett–Vatsal–Yazdani point out that the proof of Corollary 3.1 must account for the noncuspidal rational points of $X_0(14)$. Both points have CM. Bennett–Skinner's Corollary 2.2 and its proof give nonintegral $j$ for their Frey curves when the product of the two signed input bases has absolute value greater than one, as in each use here at seven. A rational $7$-line together with the rational $2$-point would give exactly such a $14$-isogeny, so the correction introduces no exception here. [Bennett–Vatsal–Yazdani, following Lemma 3.1](https://personal.math.ubc.ca/~bennett/paper33.pdf#page=6) · [Bennett–Skinner, Corollary 2.2](https://doi.org/10.4153/CJM-2004-002-2) · [Elkies, the rational points on $X_0(14)$](https://people.math.harvard.edu/~elkies/nature.html)

The case $G=1$ already has the requested odd multiplicity above three. For $G=2$, different odd prime labels and arbitrary additional primes in $B=d v_0^2$ still escape the split descent. A contradiction or a genuinely smaller rational three-power equality in these nonsquare classes is the missing implication. [Standing question](../research/results/division.md#odd-multiplicity-above-three-at-least-height)
