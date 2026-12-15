# An exclusion from a cubic comparison at exponent 23

[Research record](../research/results/phase.md#cubic-pade-exclusion-at-23) · [Class group check](../scripts/verify_cubic_pade_23.gp) · [Polynomial and constant checks](../scripts/verify_binomial_pade.py) · [General comparison](BinomialPadeSeparation.md)

## The excluded range

Let $P=2^{23}-1=47\cdot178481$ and $N=P^a d^3$ with integers $d\ge1$, $a\ge2$, $3\nmid a$. For any pairwise coprime positive $N,V,Z$ with
$$
 V^3-\varepsilon N=\delta Z^{23},\qquad \varepsilon,\delta\in\{1,-1\},
$$
we have
$$
 \boxed{\max(N,V^3)>P^{11a/8}.}                                   \tag{1}
$$
Thus for $d\le P^{a/8}$ the cube exceeds $P^{11a/8}$. In particular the placement $N=V^3+Z^{23}$ is impossible in this range. For $d=1$ both placements with $N$ as a summand require $V^3>N^{11/8}$. For Beal this includes $N=(P^s t^3)^r$ with $r>2$, $s,t\ge1$, $3\nmid sr$, $t\le P^{s/8}$, by taking $a=sr$ and $d=t^r$. The conclusion uses no bound on the other primes of $V,Z$.

The key is that $1^3+P=2^{23}$ supplies a comparison element. We prove that a suitable power of it represents the class needed for **every** candidate here, even when the factor ratio has no 23rd root in $K=\mathbb Q(\sqrt[3]P,\zeta_3)$.

## The cubic class

Set $\theta=\sqrt[3]P>0$, $F=\mathbb Q(\theta)$ and $K=F(\zeta)$ with $\zeta$ a primitive cube root of unity. Let $\sigma$ fix $\zeta$ and send $\theta$ to $\zeta\theta$. Both
$$
 f=V-\varepsilon d\theta^a,\qquad g=1+\theta
$$
are integral in $F$ and have norms $\delta Z^{23}$ and $2^{23}$. In fact $3\nmid Z$. If $3\mid d$ this follows by coprimality. Otherwise $P\equiv4\bmod9$, $d^3\equiv\pm1\bmod9$ and $3\nmid a$ make $\varepsilon N$ neither zero nor $\pm1\bmod9$, whereas these are all cubic residues.

Both principal ideals in $F$ are 23rd powers. For $f$, at a prime over a divisor of $Z$ the residue characteristic is prime to $3Pd$. At most one of the three conjugates can vanish, since their pair differences are units there. The product identity then gives the claim in $K$, and it descends to $F$ since $[K:F]=2$. Other primes cannot divide $(f)$ by the norm. The same proof for $g$ works at 2.

The [PARI/GP computation](../scripts/verify_cubic_pade_23.gp) gives a class number **dividing 105** in $F$. The [quotient certificate](https://pari.math.u-bordeaux.fr/dochtml/ref/General_number_fields.html#bnfcertify) from `bnfcertify(b,1)` suffices and does not assume GRH. Thus the ideal roots are principal. The two classes therefore come from ordinary units. The quotient of the units by their 23rd powers is cyclic of order 23 by [Dirichlet's theorem](https://math.mit.edu/classes/18.785/2025/LectureNotes15.pdf#page=8) since $F$ has signature $(1,1)$ and only signs as torsion.

Write
$$
 A=\sigma f/f,\qquad B=\sigma g/g,\qquad
 L=\log P/3,\quad b=\log(1+\theta),\quad H=\log\max(N,V^3)/3.
$$
Thus $h(B)\le b$ and $h(A)\le H+\log2$ by using integral projective coordinates. At every place over $p\mid P$, both $f,g$ are units. With $v(p)=1$ we have
$$
 v(B-1)=1/3,\qquad v(A-1)=a/3+v(d).
$$
Here $3\nmid a$ and each prime of $P$ occurs once. Inertia contains $\sigma$ since $\theta$ has valuation $1/3$ and the cyclotomic step is unramified at $p$. If $g$ were a 23rd power in $F$, then $B=t^{23}$ with $t$ the quotient of conjugate units locally, hence $t\equiv1$ above $P$. As $23\nmid P$, $v(t-1)=1/3$. Summing these depths over the two rational primes with absolute height weights gives $L\le h(t-1)\le b/23+\log2$, impossible.

Therefore the class of $g$ generates this unit quotient. For some integer $-11\le i\le11$ and $c\in F^\times$ we have $f=g^i c^{23}$. Put $u=c/\sigma c$. Then
$$
 u^{23}=B^i/A,\qquad
 h(u)\le(H+\log2+11b)/23,\qquad
 u\equiv1\quad\text{above }P.                                      \tag{2}
$$
Indeed $c$ is a unit there and inertia acts trivially on residues. If $i=0$, $v(1-u)\ge a/3$ at both primes, so $aL\le h(u)+\log2$. This already contradicts $H\le11aL/8$. For $i\ne0$, $v(u-1)=1/3$ since $v(B^i-1)=1/3<a/3$.

## Local contact and global cost

Assume $H\le11aL/8$ and $i\ne0$. Use the [Padé polynomials](BinomialPadeSeparation.md#a-local-pad%C3%A9-estimate) with exponent $\nu=i/23$ in place of $1/m$. A negative exponent interchanges the polynomials. Use their homogeneous forms
$$
 P_n^*(X,Y)=Y^n P_n(X/Y-1)
 =\sum_{j=0}^n {n+\nu\choose j}{n-\nu\choose n-j} X^j Y^{n-j},
 \qquad Q_n^*(X,Y)=P_n^*(Y,X).
$$
To verify the expansion, put $Y=1$, $X=1+z$ and extract the coefficient of $z^l$ by first choosing $l$ factors from the first binomial. Vandermonde on the remaining terms gives $\binom{n+\nu}l\binom{2n-l}n$. All homogeneous coefficients are positive and sum to $\binom{2n}n\le4^n$.

Put $D_n=23^{n+v_{23}(n!)}$ and form
$$
 T_n=D_n\big(uQ_n^*(\sigma g,g)-P_n^*(\sigma g,g)\big).
$$
At each prime above $P$ its depth is at least $\min(a,2n+1)/3$. Indeed $B=1+z$ with $v(z)=1/3$. The binomial series $(1+z)^\nu$ converges with integral coefficients there since $\nu\in\mathbb Z_p$ (approximate $\nu$ by nonnegative integers coefficientwise). It is the root of $B^i$ reducing to one. Its difference from $u$ has depth at least $a/3$ by (2) and the unit derivative of the 23rd power map at one. The formal Padé remainder has order at least $2n+1$, all its coefficients are integral there and $g$ is a local unit. This proves the depth estimate.

At every other finite place $|T_n|_v\le\max(1,|u|_v)$ because the multiplier clears the coefficients. At infinity both arguments have modulus at most $1+\theta$. If $T_n\ne0$, the product formula therefore gives
$$
 \min(a,2n+1)L\le
 n\left(b+\log4+\frac{23}{22}\log23\right)+h(u)+\log2.               \tag{3}
$$
There is no factor of six on either side since the local degrees above each rational place sum to the degree of $K$.

Take $j=\lfloor(a-1)/2\rfloor$. For $j\ge1$, one of $n=j-1,j$ gives $T_n\ne0$ by the consecutive determinant and $B\ne1$. For $j=0$ use $n=0$ since $u\ne1$. In either case $2n+1\le a\le2n+4$.

The [rational checks](../scripts/verify_binomial_pade.py) give
$$
 5.314<L<5.32,\quad b<5.32,\quad \log2<0.694,\quad
 b+\log4+\tfrac{23}{22}\log23<9.986,\quad h(u)<0.319a+2.58
$$
using (2) and the assumed bound on $H$. Thus (3) forces
$$
 10.628n+5.314 <9.986n+0.319(2n+4)+2.58+0.694
 =10.624n+4.55,
$$
a contradiction. This proves (1).

The proof depends on the special class representative and its two forced residue conditions. It gives no upper bound in the range of large $V$ and no general supply of such representatives.
