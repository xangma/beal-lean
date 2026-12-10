# The marked ten-isogeny at high dyadic depth

**Theorem.** Let $X+Y=H$ be a primitive positive sum of three nonunit powers, each with its own reduced label $4$ or an odd prime. If $64$ divides the even term and two terms are squares after removing their full factors at $2,3$, some pair has multiplicity gcd at most two above three. This holds at every height, with arbitrary base primes and multiplicities. The two primes detecting the partner labels on that pair can differ.

## The two placements supplied by failure

Write $m_N=\gcd_{\ell\mid N,\ \ell\ge5}v_\ell(N)$, with empty gcd zero. Suppose every pair gcd exceeds two. By the previous theorem, all three outside supports are nonempty, the collective gcd is one and the pair gcds are pairwise coprime. Two and three have different owners $U,V$. Denote the term prime to six by $W$. Write $a,b,c>2$ for the gcds on $UV,UW,VW$. Then
$$
 U=2^\alpha x^{ab},\qquad V=3^\beta y^{ac},\qquad
 W=z^{bc}=\sigma U+\tau V ,
$$
with $x,y,z>1$ pairwise coprime and prime to six. The sign pairs $(+,+),(+,-),(-,+)$ place the height on $W,U,V$, respectively. The original labels satisfy $r\mid\alpha,\ s\mid\beta$, and $r,s,h$ respectively divide $abv_\ell(x),acv_\ell(y),bcv_\ell(z)$ at each prime of the corresponding root. The edges are the actual gcds, so the roots can have extra powers. Exactly one of $a,b$ is even, $c$ is odd, $3\nmid ab$ and $\gcd(c,\beta)=1$. The absence of three or its occurrence on $U$ has already been excluded at this depth. [Prior placement and reducibility theorem](SquarePairDetection.md#the-signed-equations-in-the-even-edge-case)

In both placements there is a signed equation $I+J=S=k^2>0$ with signed odd input $I$ and signed even input $J$. Its particular Bennett–Skinner curve has a rational $5$-line.

* If $a$ is even, $b$ is a power of five, $5\nmid\alpha$ and $\beta$ is even. Take $S=V,\ I=\tau W,\ J=-\sigma\tau U$. Here $3\mid S$.
* If $b$ is even, $a$ is a power of five, $2\parallel b$, and $\alpha$ is odd. Reduction modulo three gives $V=W+U$. Take $S=W,\ I=V,\ J=-U$. Here $3\nmid J$, $-J$ is twice a square, and every multiplicity on $IJ$ above three is divisible by five. Also $S=z^{bc}$. Independently, a square with a genuine reduced label $h$ is a whole power of exponent $\operatorname{lcm}(2,h)\ge4$, including $h=3$.

Five comes from a shared stripped exponent. Neither use assigns five to an unlabelled whole term. The preceding proof establishes reducibility for this square-target curve by weight-two lowering. [Modular input](SquarePairDetection.md#the-modular-comparison-and-its-stopping-point)

## Primitive coordinates on the marked cover

Choose $k\equiv1\bmod4$. At depth at least six the curve and its marked point of order two are
$$
 y^2+xy=x^3+\frac{k-1}{4}x^2+\frac{J}{64}x,\qquad (0,0).
$$
The rational $5$-line and this point generate a Galois-stable cyclic subgroup of order ten. Its generator may be defined over an extension. [Bennett–Skinner, §2, case (v)](https://doi.org/10.4153/CJM-2004-002-2)

Completing the square gives $y_1^2=x(x^2+Ax+B)$ with $A=k/4,\ B=J/64$. For a curve marked at this root, $A^2/B$ parametrizes the marked isomorphism class over $\overline{\mathbb Q}$ by scaling $x,y_1$. Put $t_2=16(A^2/B-4)=64I/J$. The invariant of the source is $j=(t_2+16)^3/t_2$. This identifies Maier's coordinate because any change of parameter preserving this $j$-map fixes the two poles of different orders and the triple zero, hence is the identity. Quotienting by the marked point gives coefficients $-2A,A^2-4B$ and sends $t_2$ to $4096/t_2$. Quadratic twists preserve $A^2/B$ and the set of stable lines. Here $j=0,1728$ are excluded since $k\ne0$, $I$ is odd and $64\mid J$. [Maier, Tables 4–5](https://arxiv.org/pdf/math/0611041#page=12)

On the forgetful map keeping that $2$-subgroup, Maier's Table 6 gives $t_2=t(t+4)^5/(t+5)$ for $t=t_{10}$. Maier's Table 2 eta quotient has rational Fourier expansion at the rational cusp at infinity, so the $q$-expansion principle gives this coordinate over $\mathbb Q$. Our rational subgroup gives a rational point, and $I,J\ne0$ exclude the four cusps $t=0,-4,-5,\infty$. Write $t+4=m/n$ with $n>0,\ (m,n)=1$. The signed primitive triple $(I,J,S)$ is proportional to
$$
 I_0=m^5(m-4n),\qquad J_0=64n^5(m+n),\qquad
 S_0=I_0+J_0=FQ^2,
$$
$$
 F=m^2+4n^2,\qquad Q=m^2-2mn-4n^2.
$$
Since $F>0,\ S>0$, the scale is positive and primitivity makes it $1/\gcd(I_0,J_0)$, taking the gcd positive. If $m$ were even, $n$ would be odd, $64\mid I_0$ and $v_2(J_0)=6$. This would make $J$ odd. Thus $m$ is odd. Coprimality now cancels $m^5,64n^5$ from the gcd, leaving
$$
 g=\gcd(m-4n,m+n)=\gcd(m+n,5)\in\{1,5\}.
$$
In particular $g\mid F$. As $S=(F/g)Q^2$ is an odd square, $F/g$ is an odd integer square. Reduction modulo eight gives $g=1$ for even $n$ and $g=5$ for odd $n$. [Maier, Table 6, column 3](https://arxiv.org/pdf/math/0611041#page=16) · [Formal identities and residue checks](../lean/MarkedTenSquare.lean)

## The two integer exclusions

**The square target is prime to three.** Modulo three the quadratics $F,Q$ have no nonzero projective zero. For $F$ this is the sum of two squares, and $Q(T,1)$ has nonsquare discriminant $20\bmod3$. Both take the value one at infinity. Also $3\nmid g$. This excludes the entire placement with $S=V$, for all its signs. Independently, at $3\mid S$ the curve has good reduction $y_1^2=x^3+Bx$ at three with trace zero. Its Frobenius polynomial $T^2+3$ is irreducible modulo five.

In the remaining placement $J<0$, so $m=-L$ with $L>n$. Put
$$
 C=(L+4n)/g,\qquad D=(L-n)/g .
$$
These are positive coprime integers, $C>D$, and $C$ is odd. We have $(L,C)=(n,D)=(n,C)=1$, and
$$
        I=L^5 C,\qquad -J=64n^5D,\qquad C-D=5n/g,\qquad C+4D=5L/g .
$$
These formulas retain the full depths, in particular $\alpha=6+5v_2(n)+v_2(D)$ and $\beta=5v_3(L)+v_3(C)$. No divisor of $I$ or $J$ has been chosen.

**Content one.** Here $n$ is even and $3\nmid n$ because $3\nmid J$. The square $L^2+4n^2$ forces $3\mid L$ modulo three. Thus $C,D$ are odd and prime to three. From the two coprime factorizations of $I,-J$, every valuation of $C,D$ is divisible by five. Write $C=c_1^5,\ D=d_1^5$. Since $-J$ is twice a square and $(n,D)=1$, every odd prime in $n$ has even multiplicity, and $v_2(n)$ is odd. Hence $n=2v^2$, giving
$$
                  c_1^5-d_1^5=10v^2 .
$$
The signed roots $c_1,-d_1,v$ are nonzero and pairwise coprime. Bennett–Skinner's Theorem 1.1 includes $n=5,\ C=10$, with no exception for that coefficient, even if $d_1=1$. [Theorem 1.1](https://doi.org/10.4153/CJM-2004-002-2)

**Content five.** Here $n$ is odd and $5\nmid n$. From $-J=64n^5D=2u^2$ and $(n,D)=1$ we get $D=2d^2$. Also $n=C-D,\ L=C+4D$, whence $F/5=C^2+4D^2$.

Crucially, $(F/5,Q)=1$. A common odd prime of $F,Q$ cannot divide $n$. The difference $F-Q=2n(m+4n)$ then forces $m\equiv-4n$ there, so that prime divides $20$. But $m\equiv-n\bmod5$ in this case, and $Q\equiv-n^2\bmod5$. The factor $F/5$ is odd. Consequently $F/5$ inherits the whole exponent $M\ge4$ of $S=(F/5)Q^2$. This gives
$$
                      (2d)^4+C^2=w^M
$$
with $d,C>0$ and $(2d,C)=1$, contrary to Bennett–Ellenberg–Ng, Theorem 1, for coefficient one. The square condition alone would give only $M=2$. [Theorem 1, equation (1)](https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1) · [Authors' statement of the two coefficient cases](https://people.math.wisc.edu/~ellenberg/papers.html)

This proves the detecting-pair theorem without a least-height assumption. The same calculation gives a criterion for the signed square-target curve before imposing all the pair data. A stable $5$-line forces $3\nmid S$, and is impossible when $J<0$, $-J$ is twice a square prime to three, $I,J$ are fifth powers outside six and $S$ is also a genuine nonunit power. This argument leaves depths four and five, since depth three makes the even term a whole cube. The [shallow placement theorem](ShallowSquarePairs.md) subsequently reduces those depths to one positive equation. Fewer than two stripped squares also lie outside this argument. On a detecting pair both supports above three are nonempty: the collective gcd is one or two, and each positive term gcd is divisible by its label. Thus on each member some multiplicity is indivisible by the partner’s label. Whether these witnesses can contradict a Beal equality remains open. [Depth-three cube criterion](PairedMultiplicities.md#when-the-two-odd-terms-suffice)

## Exact replay

The Lean file checks the homogeneous sum identity, cancellation at two for even $m$, the primitive residues at three, the parity forced by the conic, the common-factor identities and the extraction of the fourth power. The arithmetic replay checks the marked $j$ and its quotient on two rational parameters. It also verifies the $5$-line independently by checking that on $y^2=x(x^2+kx+J/4)$ the doubling map on abscissas interchanges two distinct roots of a rational quadratic. Thus $4P=\pm P$ above each root. The equality $4P=P$ would make $x(2P)=x(P)$, so the four points form the nonzero elements of one stable order-five subgroup.

* At $(m,n)=(-3,2)$ the signed sum is $3^5\cdot11-2^{11}=5^4$. It has content one, and the valuation at 11 fails the fifth-power condition. The two kernel abscissas are 16 and 64.
* At $(m,n)=(-11,1)$ the sum is $3\cdot11^5-2^7=(5\cdot139)^2$. It has content five and both inputs are fifth powers outside six. The square target has exact maximal exponent two. The kernel abscissas satisfy $5x^2+100x+16=0$ and are irrational.

In both examples the odd input $I$ has a prime of valuation one, and the even term has no prime divisor above three. They check the map and the role of the individual hypotheses. [Lean source](../lean/MarkedTenSquare.lean) · [Arithmetic replay](../scripts/verify_marked_ten_square.py)
