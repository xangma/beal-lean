# The primitive point forced by three powers

Let $X+Y=H$ be a primitive equality of positive integer powers with exponents at least three. Factor $XYH=nt^3$ with $n$ positive and cube-free. Suppose **two of the terms have squarefree bases greater than one and exponents prime to three**. The third base may be arbitrary. This includes three distinct odd prime exponents on squarefree bases, in all orders, and allows a fourth power or repeated exponents under the same two-term hypothesis.

**The point supplied by the equality is primitive in the free Mordell–Weil group of $E'_n:y^2=x^3+16n^2$.** Thus in rank one it generates the free group. Moreover there is a nontrivial quadratic extension of $\mathbb Q(\sqrt[3]{4n})$ with conductor dividing $(24)$ that splits above every odd prime dividing $XYH$. Both conclusions hold without a balance assumption. For every pair of coprime squarefree companion bases this gives a computable progression of excluded cube bases simultaneously for all companion exponents prime to three. A rank-two instance below has progression $0\bmod23$.

## Denominators and height

The two specified terms give disjoint nonempty supports in $n$, so $n>2$. The torsion of $E'_n(\mathbb Q)$ consists of $O$ and $\pm T$, where $T=(0,4n)$. Indeed the dual degree-three isogeny maps this group to the Fermat cubic of parameter $n$, whose rational torsion is trivial. Over $\mathbb Q(\sqrt[3]n)$ put $z=x/(4n^{2/3})$ and $w=(y-4n)/(8n)$. The fixed curve is $w^2+w=z^3$. For every rational point of the original curve, $w$ and $z^3$ are rational. On it the equality gives

$$
P=(-4XY/t^2,\ 4XY(X-Y)/t^3)
$$

in the original coordinates. Its three translates $P,P+T,P-T$ on the fixed model have respective $z^3$ coordinates $-XY/H^2,YH/X^2,XH/Y^2$. Write $P_W$ for the translate omitting $W$ from the numerator. Every denominator is exactly $W^2$ in lowest terms. Also $w(P)=-Y/H$. [Point and cubic descent](CubicSupport.md) · [Torsion of the Fermat cubic](https://sites.math.duke.edu/~dasgupta/papers/clay.pdf#page=1) · [Translation identities](ThreePowers.lean)

Use absolute logarithmic height $h$ and the normalization $\widehat h(R)=\tfrac12\lim_{j\to\infty}4^{-j}h(z(2^jR))$. Uniformly on the fixed curve,

$$
-\frac{\log80}{6}\ \le\ \widehat h(R)-\tfrac12 h(z(R))\ \le\ \frac{\log5}{6}.
\tag{1}
$$

Indeed duplication on $z$ is $[a:b]\mapsto[F:G]=[a^4-2ab^3:4a^3b+b^4]$. Normalize the larger input absolute value to one at each place, equivalently divide output norms by the fourth power of the input norm. At a finite place the output maximum is at most one. It equals one if just one input is a unit. If both are units, $4bF-aG=-9ab^4$ gives a lower bound $|9|_v$. At a complex place the upper bound is five. If $|a|\le1/2$ then $|G|\ge1/2$. If $|b|\le1/2$ then $|F|\ge3/4$. Otherwise the same identity gives $\max(|F|,|G|)\ge9/80$. Summing normalized local heights gives $-\log80\le h(z(2R))-4h(z(R))\le\log5$. Telescoping proves (1). The canonical height is invariant under torsion translation and scales by $m^2$ under multiplication by $m$. In particular $h(z(P))=\tfrac23\log H$. [Silverman, VIII.9](https://www.math.brown.edu/johsilve/AECHome.html) · [Duplication and resultant identities](ThreePowers.lean)

Suppose a prime $\ell\ne3$ divides the free class of $P$. For **each** $W$ there is a rational $Q$ on the original curve with $[\ell]Q=P_W$, since multiplication by $\ell$ permutes the torsion. For $p\mid W$ with $3\nmid v_p(W)$, normalize $v(p)=1$ over $p$. The valuation of $z(Q)$ is nonintegral by its formula and $3\nmid v_p(n)$. A positive valuation would reduce $Q$ to one of $(0,0),(0,-1)$ on the fixed model. These are distinct smooth points of order three even in residue characteristics two and three, by their flex tangents and the inverse formula. Their $\ell$-multiples cannot reduce to $O$, while $P_W$ does. Thus $Q$ lies in the formal group at $p$. There $v(z)=-2v(-z/w)$. Multiplication by $\ell$ preserves this valuation for $p\ne\ell$. Consequently the denominator of $z(Q)^3$ contains the full $p^{2v_p(W)}$. [Silverman, IV and VII.2](https://www.math.brown.edu/johsilve/AECHome.html)

At $\ell=3$, the descent homomorphism sends $P$ to $[XY^2]$ and the torsion into the line of $[n]$ modulo rational cubes. At the primes of $n$ in $X,Y,H$ the ratios of the valuations of $XY^2$ to those of $n$ are respectively $1,2,0$ modulo three. At least two ratios occur, so $P$ has nonzero image modulo the torsion line. This excludes a free multiple of three. [Cohen–Pazuki, Definition 1.3 and Proposition 1.4](https://arxiv.org/pdf/0903.4963#page=4)

**Balanced case.** Choose one of the two specified terms $W$ coprime to $\ell$. Its entire squared denominator survives. If $X,Y\in[H/3,2H/3]$ then the other two terms have product at most $6W^2$. Thus

$$
h(z(Q))\ge\tfrac23\log W,\qquad
h(z(P_W))\le\tfrac23\log W+\tfrac13\log6 .
$$

Using $4\widehat h(Q)\le\widehat h(P_W)$ in (1) would give $W^6\le30\cdot80^4<33^6$. This contradicts $W\ge H/3$ for $H\ge99$. Three distinct odd prime exponents on nonunit bases already give $H\ge2^7$. This proof of the requested balanced case is independent of any search bound.

There is also a direct test for nonsquarefree bases. Write $D_W=\prod_{p\mid W,\ 3\nmid v_p(W)}p^{v_p(W)}$. If two distinct terms satisfy $D_W^8>5\cdot80^4 H^2$, the point is primitive: take one with $\ell\nmid W$ and use $h(z(Q))\ge\tfrac23\log D_W$ and $h(z(P))=\tfrac23\log H$ in (1). Two occupied labels again handle three. This quantitative version uses the valuations supplied by the exact equality.

## Removing balance

For the two-term squarefree hypothesis, choose a specified term $W=D^e\ge H/2$ among $H$ and its larger summand. Here $e\ge4$. A putative primitive Beal equality has $H\ge2^{80}$ by Sikora's published search. The following finite alternatives all fall below that bound. [Search range, §2](https://arxiv.org/pdf/2410.21552#page=2) · [Reduction to this range](FullConjecture.md) · [Integer comparisons](ThreePowers.lean)

* If $\ell\nmid W$, (1) gives $W^8\le5\cdot80^4 H^2$.
* If $\ell\mid W$ and $\ell\ge5$, the completion of $\mathbb Q(\sqrt[3]n)$ has ramification index at most three. The formal parameter has valuation at least $1/3>1/(\ell-1)$. The formal logarithm preserves valuation there, hence multiplication by $\ell$ raises the parameter valuation by exactly one. The denominator of $z(Q)^3$ retains $W^2/\ell^6$. Since $\ell^4\le W$, this gives $\widehat h(Q)\ge\tfrac1{12}\log W-\tfrac16\log80$. Comparing $25\widehat h(Q)$ with $\widehat h(P)\le\tfrac13\log H+\tfrac16\log5$ gives $H^{21}\le2^{25}80^{50}5^2$. [Formal logarithm, Theorem IV.6.4](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)
* If $\ell=2\mid W$ and $D$ has an odd prime divisor, the odd part of squarefree $D$ is at least $\sqrt D$. Its contribution gives $h(z(Q))\ge\tfrac13\log W$, so $H^2\le2^4\cdot5\cdot80^4$.
* It remains to consider $\ell=2$ and $W=2^e$. Write $v_2(w(Q))=-k$, where $k$ is a positive integer since $w(Q)$ is rational. Then $v_2(z(Q))=-2k/3$. For $k\ge2$, duplication $z(2Q)=z(z^3-2)/(4z^3+1)$ lowers $v_2(z)$ by two. Inserting the retained denominator $W^2/2^6$ gives $H^6\le2^{32}\cdot5\cdot80^4$. For $k=1$ the same formula and $4z^3+1=(2w+1)^2$ give $v_2(2w+1)=(e-4)/3$. Hence $h(2w+1)\ge(e-4)\log2/3$ and $2h(2w+1)\le3h(z)+\log5$. Now (1) gives $\widehat h(Q)\ge(e-4)\log2/9-\log400/6$. Comparing with $\widehat h(P)/4$ and using $H\le2^{e+1}$ gives $2^{2(e-19)}\le400^{12}5^3<2^{112}$. Thus $e\le74$ and $H\le2^{75}$.

## A second additive triple on a rank-one curve

At rank one a generator up to sign and torsion gives at most six points. Only $\pm P$ have negative $x$, since both nonidentity translates of $P$ have positive $x$. Negation interchanges $-Y/H$ and $-X/H$ on the fixed model. Their reduced fractions recover the unordered summands and $H$. Thus **at most one unordered powered triple** in the stated scope occurs for each rank-one $n$.

If $X_0+Y_0=H_0$ is any *different* primitive positive additive triple with the same cube-free product, its point is nontorsion (negative $x$). At rank one its free index relative to $P$ has absolute value at least two. Applying (1) to both gives

$$
H_0\ \ge\ H^4/(80^2\sqrt5).
$$

A smaller witness therefore forces rank at least two. For instance the earlier rationally soluble family $C=k^3 A+l^3 B$, with all three exponents $1\bmod3$, gives a witness of height at most $C$ after removing a common divisor. Its cube-free product is unchanged by this normalization. A powered equality there has $H=C^u$ and would force rank at least two once $C<H^4/(80^2\sqrt5)$ and $H>C$. The family construction establishes no rank upper bound. [Earlier rational witnesses and precisions](CubicSupport.md#what-survives-the-global-descent)

## A quadratic character that must split at the base primes

Put $\theta=-\sqrt[3]{16n^2}$ and $K=\mathbb Q(\theta)=\mathbb Q(\sqrt[3]{4n})$. This is a cubic field since cube-free $n>2$. Two-descent sends $R$ to $[x(R)-\theta]$ in $K^\times/K^{\times2}$ and has kernel $2E'_n(\mathbb Q)$. Thus the primitivity just proved makes $L=K(\sqrt{x(P)-\theta})$ a genuine quadratic extension. All three translates have the same square class since $T$ has odd order. The following local calculation uses the valuations of the *particular* translates. [Lemmermeyer, Corollary 3 and §4](https://arxiv.org/pdf/1108.6218#page=3)

Take $(x,y)=P_W$ in the original coordinates and put $b=\theta/x$. Since $y^2=x^3-\theta^3$,

$$
(x-\theta)(x/y)^2=(1+b+b^2)^{-1},\qquad
b^3=\pm W^2/(4UV),
$$

where $U,V$ are the other terms. For every odd $p\mid W$, $v_p(b)>0$ at **every** place above $p$. Hensel's lemma gives a local square, hence complete splitting in $L/K$ there, including at $3$ if $3\mid XYH$. At $p=2$ in the even term, $v_2(b)=(2v_2(W)-2)/3$. For $v_2(W)\ge5$ this is greater than two, so the class is again locally square. For $v_2(W)=4$ the unit $1+b+b^2$ lies in $1+4\mathcal O_{K_v}$. Adjoining the square root of $1+4a$ gives an unramified or trivial extension via the separable residue polynomial of $Z^2+Z-a$. At the real place $x-\theta>0$ because $x^3-\theta^3=y^2>0$. [Square-class identity](ThreePowers.lean)

For $p\nmid6XYH$, $x(P)$ is integral and the polynomial $Z^3+16n^2$ is separable modulo $p$. If $x(P)-\theta$ has positive valuation, this occurs at the single degree-one factor reducing to $Z-x(P)$, with valuation $v_p(y(P)^2)$. All valuations are even, so $L/K$ is unramified. When $3\nmid XYH$, put $a=X/Y$ modulo nine. Then $a\equiv1\bmod3$ and $a(a+1)\equiv2\bmod9$. Thus $4XYH=4a(a+1)Y^3\equiv\pm1\bmod9$, and $4n$ is a cube in $\mathbb Q_3$. The splitting condition at the base primes gives no unramifiedness argument at this missing prime.

In all cases the finite conductor divides $24\mathcal O_K$. At places above two, every element of $1+8\mathcal O_{K_v}$ is a square by Hensel's lemma, so every quadratic character kills this group. Above three the same holds for $1+3\mathcal O_{K_v}$. The real place splits. By reciprocity the ray class group modulo $(24)$ must admit a nontrivial quadratic character killing **all** prime ideals above $p\mid XYH$ with $p\nmid6$. If the even term has valuation at least four and $3\mid XYH$, one can use the ordinary class group. In that case impose splitting at all odd base primes and also above two if its valuation is at least five. These are tests on a single exponent vector with arbitrary prime support. [Milne, Class Field Theory, V.3–6](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

**A progression for every pair of companions.** Given any coprime squarefree $B,C>1$, there is an effectively computable squarefree $M$ coprime to $6BC$ such that for *every* $D$ divisible by $M$ and *every* $s,u\ge4$ with $3\nmid su$, no term of $D^3,B^s,C^u$ is the sum of the other two. Indeed $n=B^{s\bmod3} C^{u\bmod3}$ has just four possibilities, even when $D$ is nonsquarefree. For each $n$ choose prime ideals away from $6BC$ spanning the ray class group modulo $(24)$ modulo squares. Each ray class contains primes away from any prescribed finite set. Thus enumeration with certified ray class arithmetic terminates. Let $M$ be the product of the distinct underlying rational primes for all four fields. A solution with $M\mid D$ would split every chosen ideal in a nontrivial quadratic extension, contradicting generation. If the groups modulo squares are trivial the empty product suffices. The modulus depends on the two companions. Its existence imposes no obligation on an arbitrary cube base to be a multiple. [Ray class reciprocity and primes in ray classes](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

**A rank-two example.** For $B=14,C=15$ one can take $M=23$. The even term has valuation at least four, and $3\mid C$. In order $(i,j)=(1,1),(1,2),(2,1),(2,2)$ the four fields have cube radicands $105,1575,1470,22050$ and ordinary class groups $C_6,C_3,C_3\times C_3,C_3\times C_3$. In the first field the degree-one prime above $23$ has nonzero image modulo squares. For the other three patterns *every* cube base is excluded. For $(1,1)$, $1^3+14\cdot1^3=15\cdot1^3$ supplies the prescribed rational class for the placement $D^3+14^s=15^u$. The elliptic curve has rank two. Even the full largest-base congruence holds at $D=23$ for the distinct primes $s=7,u=43711$: both companion powers are $10783\bmod23^3$. This control is unbalanced. The field exclusion includes balanced candidates if they exist. [PARI certificate](verify_primitive_cubic_point.gp) · [Certified class groups](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#bnfcertify) · [Unconditional rank bounds](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellrank)

**Three independently varying noncubic exponents.** For $2^r+3^s=83^u$ with $r,s,u\ge7$ all $1\bmod3$, $n=498$. The prescribed rational class is realized by $2+3\cdot3^3=83$. The curve has rank two and the ordinary class group of $\mathbb Q(\sqrt[3]{249})$ has order two. Its degree-one prime above two generates this group. Since the even term has valuation $r\ge7$, this prime must split, ruling out every such equality. All three exponents can nevertheless be arbitrarily large distinct primes with $83^u\mid 2^r+3^s$. Indeed $2$ and $-3$ both generate the units modulo $83^2$ and hence modulo $83^u$. Choose large distinct primes $u,s\equiv1\bmod3$, avoiding $41,83$ in $s$. The discrete logarithm of $(-3)^s$ to base two is a unit modulo $82\cdot83^{u-1}$. Combine this residue with $r\equiv1\bmod3$ and choose a prime $r$ arbitrarily large. This unbalanced control uses the same exponent vector for the rational class and the full growing modulus. Both numeric supports used as controls also fall within the earlier radical limit when the cube base is $23$ or a power of it. The uniform character and progression theorems allow unrestricted radicals. [Exact certificate](verify_primitive_cubic_point.gp) · [Earlier radical bound](FullConjecture.md)

For full Beal, the equality supplies $P$, the three translates and the nontrivial character. An arbitrary cube base need not contain the generators used to define $M$. There is a sharper limitation for three noncubic exponents on squarefree bases. Every odd base prime $p$ then divides $n$, so $K\otimes\mathbb Q_p$ is a field of degree three. Its norm on square classes is an isomorphism: both square-class groups have order four, and the composite of inclusion and norm is cubing. The norm of $x(R)-\theta$ is already a square for any rational nontorsion $R$. Consequently **every rational point passes the odd-base-prime splitting tests** in this regime. The verified exclusion at $83$ uses the prime above two. The remaining question is to exclude the prescribed primitive point when the dyadic test also passes, or exploit its height beyond the rank-one comparison.
