# How far the dyadic quadratic identity can be iterated

**Theorem.** From a primitive positive equality in three nonunit whole powers of exponents greater than two, at most four consecutive moves
\[
 (aU-bV)^2+4abUV=(aU+bV)^2,\qquad \{a,b\}=\{1,2^k\},\quad k\ge0,
\]
can have that same three-power property at every step after primitive normalization. At each step one may change the two signed input terms, their order, the weight and every exponent. The bound holds at all heights, with unrestricted prime supports and without a growth condition. [Research record](../research/results/congruences.md#at-most-four-dyadic-moves-between-three-power-equalities)

## The exact test for one move

Let $W=U+V$ be the signed third term. Write $\lambda=v_2(a|U|)$, $\mu=v_2(b|V|)$, $j=\min(\lambda,\mu)$, and $t=|\lambda-\mu|$. After removing $2^j$ and exchanging the two inputs if necessary, the magnitudes are $2^t u,v$, where $u,v$ are coprime positive odd integers. Allowing either weight makes the signed depth difference $v_2(|U|)-v_2(|V|)\pm k$ run through every integer. Set $h=2$ at $t=0$, and $h=1$ otherwise. After moving negative terms across, the primitive equality is
\[
 L^2+M=C^2,\qquad L=\frac{|2^t u-v|}{h},\quad C=\frac{2^t u+v}{h},\quad M=\frac{2^{t+2}uv}{h^2}.
\]
Indeed, the gcd of the sum and difference of the two coprime magnitudes is $h$, and $h^2\mid 4\cdot 2^tuv$. Hence the full original content is $2^{2j}h^2$. Opposite input signs exchange the roles of the two displayed raw squares. The larger normalized square $C^2$ is always the height.

Require $L,C,M>1$, which discards zero, equal weighted magnitudes and all unit cases. Both $L,C$ must themselves be proper integer powers (exponents at least two), since squaring doubles the gcd of the prime multiplicities. If $g$ is the gcd of the odd-prime multiplicities in $uv$, with empty gcd zero, the maximal exponent on $M>1$ is $g$ for $t=0$ and $\gcd(g,t+2)$ otherwise. It must be at least three. These conditions are necessary and sufficient for the output's three powers. They include pure powers of two.

For $n>0$ write $d_o(n)=\prod_{\ell\ {\rm odd},\,v_\ell(n)\ {\rm odd}}\ell$. For a nonzero output, $d_o(L^2MC^2)=d_o(|UV|)$. In a primitive input it is exactly the input's odd squarefree part divided by $d_o(|W|)$. For the fixed family $\mathcal F(S)$ with $2\in S$, the remaining support test is that at least one of $uv,L,C$ has all its prime divisors in $S$. Strict growth is precisely $C^2>H$. The computable family ceiling $F_S$ also makes the single-step test finite, via $2^tu+v\le h\sqrt{F_S}$. [Height theorem](ConicPowerFactors.md#effective-height-in-a-chart-with-bounded-denominator-primes)

For $k=0$ the greater height is automatic since $|U|+|V|\ge H>4$ and $C^2\ge H^2/4$. One raw square is $W^2$. When an even and an odd term are selected, this square survives normalization intact. When both are odd, its root becomes $|W|/2$, whose dyadic valuation is one less than a multiple of the original label. Even intact inheritance can obstruct another step. An inherited cube gives a sixth power on one of the two squares, excluded below. An inherited fourth power gives an eighth power with a second square, excluded at every height. These statements use the signed third term in the given equality. [Fourth-power and second-square theorem](FourthPowerAndSquare.md)

As a control, $1414^3+2213459^2=65^7$ has individual odd-prime multiplicity gcds $3,2,7$. Each selected pair has $g=1$, so every dyadic weight fails the product-power test. The middle term has maximal exponent two ($2213459=479\cdot4621$ with distinct primes). This example checks the test on two genuine powers. [Arithmetic replay](../scripts/verify_dyadic_quadratic_moves.py)

## Restrictions after the first move

At a successful output keep the two squares $L^2,C^2$ and the product term $M$ marked according to the move that produced them. The marks are available even if all three terms are squares. The product $M$ cannot be a fourth power, by the all-height exclusion of three squares with one fourth power. It therefore admits an odd prime exponent. Neither marked square can be a sixth power. Otherwise $a^2\pm c^n=b^6$ with nonzero coprime bases, $b>1$ and $n\ge3$ from $M$. Bennett–Chen–Dahmen–Yazdani's Proposition 13 has only $|b|=1$. [All-square theorem](SquareProductDescent.md#the-split-descent) · [Proposition 13](https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=10)

**The next product cannot be a cube.** If it were, the odd parts of both selected terms would be cubes. At least one is a marked square. A selected odd marked square would be a sixth power. The only alternative selects the even marked square $2^{2a}v^6$ and the odd product $m^3$, where $a\ge1$ and $v$ is odd, possibly one. The other marked square $w^2$ is odd. Since the squares are on opposite sides,
\[
 w^2=2^{2a}v^6\pm m^3.
\]
Write $2a=6j+i$, $i=0,2,4$, and put $s=2^jv$. Then $(\pm m/s^2,w/s^3)$ lies on $y^2=x^3+2^i$. The three rational groups are cyclic of orders $6,3,3$. The last two have only $x=0$ at finite points. For the first, the only affine points with $xy\ne0$ have $x=2$, so $m=2s^2$, impossible for odd $m$. The replay certifies the number fields for the rank-zero bounds and enumerates each entire torsion group. [Exact group check](../scripts/verify_dyadic_quadratic_moves.py)

**Two successive products cannot both be fifth powers.** Suppose $M=m^5$ and the next product is a fifth power. If a selected marked square is odd, it too is a whole fifth power. Isolating the other marked square gives a signed primitive $x^5+y^5=z^2$ with nonunit terms, excluded by Darmon–Merel. Otherwise the selected marked square is $2^{2a}v^{10}$, $a\ge1$, and $M$ is odd. The other marked square gives $w^2-2^{2a}v^{10}=\pm m^5$. The nonzero factors $w+2^av^5,w-2^av^5$ are odd and coprime, since $\gcd(w,2^av)=1$. They are signed fifth powers $x^5,y^5$, including a possible unit or negative factor. Thus $x^5-y^5=2^{a+1}v^5$ with coprime, nonzero $x,y,v$. Write $a+1=5s+i$, $0\le i<5$. At $i=0$ this contradicts Fermat at five. At $i=2,3,4$ it contradicts Ribet's Theorem 3. At $i=1$ we have $s\ge1$, so the middle base $2^sv$ is even and the second assertion of the same theorem applies. Absorbing the signs preserves coprimality in each case. [Darmon–Merel, Main Theorem 2](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2) · [Ribet, Theorem 3](https://math.berkeley.edu/~ribet/Articles/acta.pdf#page=3)

**A next product admitting a prime exponent $p\ge7$ removes every odd prime of odd multiplicity.** Its two selected odd parts are $p$th powers. Suppose first that the omitted term has $d_o=1$.

- If the omitted term is even, it is $Dz^2$, $D=1$ or $2$, and the two selected odd terms are whole $p$th powers. Isolating the even term gives $x^p+y^p=Dz^2$ in signed coprime bases. The two odd inputs can be exchanged to give $x>y$, and neither is a unit. Bennett–Skinner's Theorem 1.1 has no exception here for $p\ge7$.
- If the omitted term is odd, it is a square. Isolating it gives $x^p+2^\alpha y^p=z^2$, with $x,y$ signed odd, $x,2^\alpha y,z$ pairwise coprime, and $\alpha\ge3$ the full dyadic depth of the even input, a genuine power. Even if $|y|=1$, the other selected input gives $|x|>1$. Theorem 1.2 applies with coefficient $C=1$ and $\alpha\ge2$.

In both applications an odd prime divides $xy$, and the Frey curve has nonintegral $j$ by Bennett–Skinner's Corollary 2.2 and its proof. At $p=7$ this rules out the CM points on $X_0(14)$ in the correction to their irreducibility argument. Thus the omitted term has $d_o>1$. At a marked output that term can only be $M$, so the selected two terms are squares and the new odd squarefree part is one. The exact normalization prevents its subsequent growth. [Bennett–Skinner, Theorems 1.1–1.2](https://doi.org/10.4153/CJM-2004-002-2) · [Bennett–Vatsal–Yazdani, after Lemma 3.1](https://doi.org/10.1112/S0010437X04000983) · [Seven-line correction](SquareProductDescent.md#which-labels-remain)

## The chain bound

After the first move, every further product admits either five or a prime at least seven, by the exclusions of fourth powers and cubes. At most one such move can admit a prime at least seven, because it reduces a nontrivial odd squarefree part to one. Two consecutive fifth powers are impossible. Four further moves would therefore require a large prime exponent in each of two disjoint consecutive pairs. This proves the stated bound of four moves in total, even when a term admits several labels.

From any member of a nonempty $\mathcal F(S)$, allowing only strictly growing moves inside the same family, take a path of maximal length among the attainable lengths $0,\ldots,4$. Its last vertex has no such successor. Even with unrestricted support and height a path must terminate. This gives an obstruction to the proposed iteration on the actual three powers. Whether any vertex exists is the original Beal question. The single-step criterion still allows a move from particular inputs, and the argument makes no claim that the upper bound is attained. [Standing question](../research/results/strategy.md#larger-primitive-equality-in-the-same-finite-prime-family)
