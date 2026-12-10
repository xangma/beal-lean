# Bounded radical quality when all three pairs fail

Let $X+Y=H$ be primitive, with all three terms nonunit powers of independently chosen reduced exponents (4 or an odd prime). Put $R=\operatorname{rad}(XYH)$. For each term take the gcd of its prime multiplicities above 3, with empty gcd zero. Assume **all three pair gcds exceed two**. Then

* $R<6H^{1/6}$ and $H>R^5$.
* For every fixed rational $K\ge5$, only finitely many heights on this branch satisfy $H\le R^K$. For $5\le K<6$ they satisfy the effective bound $H<6^{6K/(6-K)}$. There are none for $K=5$.

Both statements hold at every height. The pair theorem forces the collective gcd to be one and every term to have a prime above 3. It also forces the three pair gcds $a<b<c$ to be pairwise coprime. The proof covers the possible two-odd-squares placement at dyadic depth five as well. A least counterexample with a pair gcd at most two is outside the hypothesis. [Pair theorem](PairedMultiplicities.md#the-remaining-global-equation)

## The fifth-power exclusion

Number the three terms so their incident pairs have products $n_1=ac,\ n_2=bc,\ n_3=ab$. Term $i$ is $2^{\alpha_i}3^{\beta_i}u_i^{n_i}$, with $u_i>1$ prime to six. Primitivity makes the supports disjoint. If $e_i$ is the actual label, every multiplicity above 3 on that term is divisible by $\operatorname{lcm}(e_i,n_i)$. Bounding the distinct-prime product by the corresponding root and using $X,Y<H$ gives

$$
 R<6H^{\sum_i1/\operatorname{lcm}(e_i,n_i)}
 \le 6H^\sigma,\qquad \sigma=\frac{a+b+c}{abc}.
$$

For $b\ge5$, the bounds $a\ge3,\ c\ge6$ give $\sigma\le7/45<1/6$. For $b=4$, we have $a=3$ and either $c=5$ or $c\ge7$. In the latter case $\sigma\le1/6$.

At the remaining edge triple $(3,4,5)$, use the original exponents. At least one is a prime $p\ge7$. Indeed the established reciprocal bound $\sum_i1/e_i\le71/105<7/10$ implies that if all $e_i\le5$, at least two equal 5. A third label 3 violates the same bound. When the third term is a fourth power, isolating that term gives a primitive signed sum of two fifth powers equal to a square, excluded by Darmon–Merel. Three fifth powers are excluded by Fermat's last theorem. These arguments allow all placements because fifth powers absorb signs. [Reciprocal bound and its published inputs](FullConjecture.md#a-height-estimate-that-would-suffice) · [Darmon–Merel, Main Theorem (2)](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2)

Here $p$ is coprime to each of $12,15,20$. Even placing it on order 20 gives exponent at most $1/5-(1-1/p)/20\le11/70<1/6$. This proves the uniform radical bound. Combining it with $H\le R^K$ gives the stated effective range, with integer cutoff $6^{\lceil6K/(6-K)\rceil}$. At $K=5$ it would give $H<6^{30}<2^{80}$, within Sikora's completed search for all these labels. [Sikora, §2](https://arxiv.org/pdf/2410.21552#page=2) · [Arithmetic verification](../lean/BoundedRadicalQuality.lean)

The established support bound $R>10^7$ sharpens the excluded interval directly. From $H>(R/6)^6$ we get $\log H/\log R>6(1-\log6/\log(10^7))$. Every rational $K$ up to this threshold is therefore excluded. [Complete support tables and their power test](FullConjecture.md#what-the-complete-support-tables-decide) · [von Känel–Matschke, Theorem B](https://arxiv.org/pdf/1605.06079#page=8)

## Two bounded pair gcds

Assume $H\le R^K$. Then $H^{1/K-\sigma}<6$. Since $\sigma<3/(ab)$, either $H<6^{2K}$ or $ab<6K$. There is also a uniform effective cutoff throughout the strict case $\sigma<1/K$. Write $K=u/v$ in lowest terms. For $ab<6K$, put $w=vab-u$ and $D=wc-u(a+b)$. Both are positive integers in this case, and

$$
 \frac{1}{1/K-\sigma}
 =\frac{uab}{w}\left(1+\frac{u(a+b)}D\right)
 \le uab(1+u(a+b)).
$$

Since $a+b\le ab<6u$, the bound $H<6^{6u^2(1+6u^2)}$ suffices on the entire strict case, including $ab\ge6K$. In the remaining case $\sigma\ge1/K$, we have $ab<3K$. If also $ab>K$, then $c\le K(a+b)/(ab-K)$. For $ab\le K$ the reciprocal inequality leaves $c$ unbounded.

## Proper solutions on fixed curves

Fix one of the finitely many possible pairs $a,b$ with $ab<3K$. On the three terms of outside orders $ac,bc,ab$, retain orders $a,b,ab$, respectively. At each of 2 and 3, keep the remainder of its valuation modulo the retained order on its owning term. Absorb the quotient into that integer root. Either small prime can have remainder zero, and both may have the same owner. Isolating the term of retained order $ab$ gives

$$
 A x^a+B y^b=Cz^{ab},\qquad x,y,z>0,\quad C>0.
$$

The possible signs of $(A,B)$ are $(+,+),(+,-),(-,+)$ according as the largest term is the third, first or second. The absolute coefficients use only 2 and 3. For each small prime there are at most $1+(a-1)+(b-1)+(ab-1)$ remainder assignments. This gives at most $3(a+b+ab-2)^2$ signed equations per pair. The three products $|A|x,|B|y,Cz$ are pairwise coprime. Away from six the parts of $x,y,z$ are exactly $u_1^c,u_2^c,u_3$, respectively. For a term $g t^j$ with absolute coefficient $g$, its original label $e$ still requires $e\mid v_q(g)+jv_q(t)$ at every prime $q$, including 2 and 3.

Since $1/a+1/b+1/(ab)\le2/3<1$, Darmon–Granville gives finitely many proper integer solutions per equation, even before checking the original labels. The theorem permits composite exponents. Each solution gives at most one height, the maximum of the three absolute terms. This proves finiteness for fixed $K$, also when $c$ is unbounded in the reduction. In particular every sequence on this branch with $H\to\infty$ would satisfy $\log H/\log R\to\infty$, or equivalently $R=H^{o(1)}$. [Darmon–Granville, Theorem 2 and §3](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

## The denominator in an effective height bound

On the fixed curve $A U^a+B V^b=C$ the point has reduced fractions

$$
 U=x/z^b,\qquad V=y/z^a .
$$

The displayed numerators and denominators are exact by pairwise coprimality. Every prime of $u_3$ is a pole of both coordinates. Changing the denominator term selects another nonempty outside support. The smooth projective model has genus $(a-1)(b-1)/2\ge3$. Indeed its degree-$b$ map to the $U$-line is totally ramified at the $a$ simple roots of $C-AU^a$ and at infinity, since $\gcd(a,b)=1$, and unramified elsewhere.

For an explicit test put $S=\{\infty\}\cup\{q:q\mid6z\}$, $s=|S|$, $Q_S=\operatorname{rad}(6z)=6\operatorname{rad}(u_3)$. The polynomial $f(T)=C-AT^a$ has $a\ge3$ simple roots and $f(U)=B V^b$ with $U,V\in\mathbb Z[1/(6z)]$, $V\ne0,\ b\ge4$. Over $\mathbb Q$ the field discriminant is 1, $B$ is an $S$-unit and $H(f)\le\max(|A|,C)$. Proposition 4.3 therefore gives

$$
 \log\max(x,z^b)=h(U)\le
 (6as)^{14 b^3 a^3 s}\max(|A|,C)^{8b^2a^3}\,Q_S^{3b^2a^2}.
$$

For every sign placement the equation gives $H\le (|A|+C)\exp(a h(U))$. Thus a computable bound in $K$ for the largest prime of $u_3$ on the remaining eligible points would suffice, by taking a maximum over the finite menu. Conversely a height bound gives that prime bound. [Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, Proposition 4.3](https://arxiv.org/pdf/2310.09704#page=19)

The given quality bound can force the denominator support to be **large**. Keeping its radical in the original product gives $R\le6\operatorname{rad}(u_3)H^{(a+b)/(abc)}$, hence $\operatorname{rad}(u_3)\ge H^{1/K-(a+b)/(abc)}/6$. For $c\ge2K(a+b)/(ab)$ the exponent here is at least $1/(2K)$. An upper bound for that support, or an independent effective bound for the heights of the eligible rational points, is still missing. Darmon–Granville's use of Faltings supplies finiteness without such a bound.
