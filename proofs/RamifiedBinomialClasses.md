# Ramification and distinct reductions in degrees 3, 4, 5 and 7

[Research record](../research/results/binomial.md#ramified-binomial-classes-and-distinct-reductions) · [PARI/GP certificate](../scripts/verify_ramified_classes.gp) · [Earlier cubic families](CubicRamifiedExclusion.md) · [Conditional order bound](BinomialFactorOrders.md)

## Statement

Let $m$ be any prime in the indicated inclusive interval.

| $k$ | $m$ | Pairs |
|---:|:---|---:|
| 3 | 19 through 101 | 19 |
| 4 | 29 through 101 | 17 |
| 5 | 37 through 101 | 15 |
| 7 | 53 through 73 | 6 |

Suppose $N,V,Z$ are pairwise coprime positive integers with
$$
 V^k-\varepsilon N=\delta Z^m,\qquad N=m^e d^k,\qquad
 e\ge3,\quad (e,k)=1,\quad m\nmid d,
$$
where $d,e$ are positive integers and $\varepsilon,\delta\in\{1,-1\}$. Absorb any $m$-part of the multiplier into $e$. Put $s=1$ for odd $k$ and $s=\varepsilon$ for $k=4$.

For each $q\mid d$ use the following test.

* Require $q\nmid k$. Factor $x^k-sm$ over $\mathbb F_q$ and let $r=\operatorname{ord}_m(q)$.
* For $r=1$ require all linear factors. For $r>1$ require at most one linear factor and every other factor of degree $r$.

Let $D$ consist of the **full** prime powers of $d$ passing this test and put $B=d/D$, $b=\binom{k}{2}$. Then
$$
 \boxed{e\ge k+1,\qquad
 D> m^{\,1/7+(m-k-1)(e-k-1)/k}\,
 B^{(m-2k)/b-1}.}                                                     \tag{1}
$$
The exponent of $B$ is positive throughout the table. In particular **$N=m^e$ is impossible** for all the specified exponents and all placements. The same holds for arbitrarily large $d$ supported entirely on primes failing the test. For a Beal application take $N=(m^u t^k)^a$, $a>2$, $u\ge1$, $m\nmid t$, $(au,k)=1$, giving $e=au$ and $d=t^a$. No upper bound on $V$ is used.

The key step is to force a global root by a finite calculation independent of $e,d,V,Z$. The estimate after that step works for any prime $m>2k$ with the same $k$, subject to the explicit numerical inequality at the end.

## Reducing the global class to a matrix

Write $\theta^k=sm$, $F=\mathbb Q(\theta)$, $K=F(\zeta_k)$ and $\eta=\varepsilon$ for odd $k$, $\eta=1$ otherwise. The polynomial is Eisenstein at $m$. The conjugates of $f=V-\eta d\theta^e$ are $f_i=V-\eta d\theta_i^e$ with $\theta_i=\zeta_k^i\theta$, and their product is $\delta Z^m$ since $(e,k)=1$ and $\eta^k s^e=\varepsilon$.

Let $p$ be the unique prime dividing $k$. Away from $p$ the ideal valuations of $f$ in $F$ are multiples of $m$. Indeed a prime dividing $f$ lies over $q\mid Z$, hence $q\nmid md$. If $q\ne p$, the conjugate differences are units above $q$ and $K$ is unramified there by the polynomial discriminant. Thus the valuation comes from the whole product. Let $S$ be the primes over $p$, or take $S$ empty when $p\nmid Z$. The certificate gives $m\nmid h_F$, so in the class group after inverting $S$ an ideal whose $m$th power is principal is itself principal. Consequently
$$
 f=u c^m,\qquad c\in F^\times,\qquad u\in\mathcal O_{F,S}^\times.
$$

With $v_m(m)=1$, the summands $a_j\theta^j$ of any nonzero power basis expansion over $\mathbb Q_m$ have distinct valuation fractions for nonzero coefficients. Thus the integral basis locally is the power basis, and reduction modulo $m$ gives $\mathbb F_m[X]/(X^k)$. For any unit at $m$ define
$$
 L(w)=X\,\overline w'(X)/\overline w(X).
$$
The derivation $X\,d/dX$ preserves $(X^k)$. Hence $L$ is additive on products and kills scalars and $m$th powers. If $e>k$, $L(f)=0$. If $e<k$, its nonzero coefficients occur only in positive degrees divisible by $e$, and the coefficient of $X^e$ is $-e\eta d/V\ne0$. In this case discard rows divisible by $e$. Denote the resulting map in either case by $L_e$, so $L_e(u)=0$.

The dimension of the $S$-unit group modulo $m$th powers is $n=r_1+r_2-1+|S|$ by Dirichlet's unit theorem and finiteness of the class group. Indeed the valuation image in $\mathbb Z^S$ has finite index and there is no $m$-torsion since $m-1>k$. The following ranks are checked for the full map and each permitted projection.

* For odd $k$ use all primes above $k$. The rank is $n-1$. The scalar $k$ lies in the kernel and has norm $k^k$, nontrivial modulo rational $m$th powers. Thus the kernel is exactly this line. Since $N_{F/\mathbb Q}(f)=\delta Z^m$ is an $m$th power, the scalar exponent vanishes modulo $m$.
* For $k=4$ and odd $Z$ use $S=\varnothing$. The rank is $n$.

In both cases $f=c^m$ after absorbing a power into $c$. This already contradicts the nonzero coefficient when $e<k$.

## The quartic case at 2

If $k=4$ and $Z$ is even, $V,d$ are odd. Modulo 16 we have $(sm)^e\equiv1$, so $sm\equiv1$ since $e$ is odd. This leaves $(s,m)=(-1,31),(-1,47),(-1,79),(1,97)$. Every element of $1+16\mathbb Z_2$ is a fourth power by the logarithm on $1+4\mathbb Z_2$. Thus there are two linear places and one ramified quadratic place, with roots $\rho,-\rho,i\rho,-i\rho$ for $\rho\in\mathbb Z_2^\times$.

At the two linear places one of $V\pm d\rho^e$ has depth one. On the quadratic pair the product $V^2+d^2\rho^{2e}$ has depth one, giving integral ideal valuation one there. The remaining linear valuation is $m v_2(Z)-2$. With $S$ all three places, stack their integral valuations modulo $m$ above rows 1 and 2 of $L$. On $u$ the required column is $(-2,1,1,0,0)^t$ or its permutation exchanging the linear places. The matrix has full column rank. In the first three fields both systems are inconsistent. For $m=97$ each has one solution, with third logarithmic coefficient 26 or 71. Thus $e=3$.

For these last two classes use $389=4\cdot97+1$. In root order $57,58,331,332$ the fourth powers of the reductions of the two representatives are
$$
 (159,221,252,345),\qquad (345,252,221,159).
$$
Call either vector $G$. If $389\nmid d$ put $z=V/d$ modulo 389. For roots $x$ where $z-x^3\ne0$, the quantities $(z-x^3)^4/G_x$ must all equal $d^{-4}$ because $f/u$ is a 97th power. At $389\mid d$ use numerator 1 instead, giving common value $V^{-4}$. Neither vector admits any of the 390 projective choices, even allowing a zero component. This excludes even $Z$.

## What is certified

The [replay](../scripts/verify_ramified_classes.gp) uses PARI/GP 2.15.4. The [quotient certificate](https://pari.math.u-bordeaux.fr/dochtml/ref/General_number_fields.html#bnfcertify) makes the computed class number a certified multiple of $h_F$. Only coprimality with $m$ is used. The [factored units](https://pari.math.u-bordeaux.fr/dochtml/ref/General_number_fields.html#bnfunits) need only give actual $S$-units. The replay factors the principal ideals of the individual factors and checks that the weighted valuations cancel outside $S$. The ranks above already meet the theoretical bounds, even if the list initially generates a subgroup. In the stacked case full column rank and the dimension $n$ ensure that the list spans modulo powers.

For each factor $\sum a_j\theta^j$ the code writes its valuation as $t+h/k$ with $0\le h<k$ and divides by $m^t\theta^h$. This shifts indices by $-h$ and divides terms wrapping past zero by $sm$. The removed factors in the full product have total depth zero and hence multiply to a scalar. Summing logarithmic derivatives with the signed factor multiplicities therefore computes the exact map on the unit.

## Distinct reductions and the discriminant

We now have $e\ge k+1$ and $f=c^m$ with $c\in\mathcal O_F$ by integrality. Its $k$ conjugates $c_i$ are distinct since their powers are. Put
$$
 X=\frac{\log N}{k},\quad Y=\max(\log V,X),\quad
 T=\frac{Y+\log2}{m},\quad J=(e/k-1)\log m,\quad C=\frac{\log k}{k-1}.
$$
Then $|c_i|\le\exp T$. At every place of $K$ above $m$ the $c_i$ reduce to the same nonzero element since $c_i^m\equiv V$. The ramification index is $k$ by Eisenstein over the unramified cyclotomic extension. Thus $v_m(c_i-c_j)\ge1/k>1/(m-1)$ for $i\ne j$. In the binomial expansion the linear term has strictly least valuation, so
$$
 v_m(c_i-c_j)=v_m(f_i-f_j)-1=e/k-1.
$$

For $q\mid d$ consider the reductions at one place of $K$ over $q$. If they are all distinct then inertia fixes each $c_i$, hence is trivial since $c_i$ generates the same field as $\theta_i$. In particular $q\nmid k$, since $\mathbb Q(\zeta_k)$ ramifies at $p$. The Frobenius permutation of the $c_i$ therefore has the cycle lengths of the factor degrees of $x^k-sm$ modulo $q$. The reduced $c_i$ are among the $m$th roots of $V$, on which Frobenius acts in exponent coordinates by $j\mapsto qj+t$ on $\mathbb F_m$. For $q\equiv1\bmod m$ a nonidentity translation has no invariant subset of size $k<m$. Otherwise there is a unique fixed point and every other orbit has length $\operatorname{ord}_m(q)$. This proves the test is necessary for distinctness.

Thus for $q\mid B$ some pair coincides in reduction. The divided difference of the power map at this pair is a unit, so $v_q(c_i-c_j)=v_q(f_i-f_j)\ge v_q(d)$ with $v_q(q)=1$. This holds even at $q=p$. The discriminant
$$
 \Delta=\prod_{i<j}(c_i-c_j)^2\in\mathbb Z\setminus\{0\}
$$
therefore satisfies
$$
 2bJ+2\log B\le\log|\Delta|\le k\log k+2bT.
$$
For the upper bound apply [Hadamard's inequality](https://mathworld.wolfram.com/HadamardsInequality.html) to the Vandermonde matrix, whose column of degree $j$ has norm at most $\sqrt{k}\exp(jT)$. Consequently
$$
 T\ge J+\frac{\log B}{b}-C.                                           \tag{2}
$$
This argument also permits replacing $B$ by the product of **all** prime powers of $d$ with any coincident pair and $D$ by its complement. Coincidence of some pair is independent of the chosen place by Galois symmetry.

## Removing the size of V

Let $\kappa$ be complex conjugation. Choose $i,j$ with distinct real parts of $\eta\theta_i^e,\eta\theta_j^e$, possible since these points form a regular polygon. Then
$$
 W=c_i\kappa(c_i)-c_j\kappa(c_j)
$$
is a nonzero algebraic integer because $V>0$ makes $|f_i|\ne|f_j|$. At every place over $m$ it has depth at least $e/k-1$ by the pairwise depths. Thus $\log|N_{K/\mathbb Q}W|/[K:\mathbb Q]\ge J$.

All embeddings give $|W|\le2\exp(2T)$. At least a fraction $1/k$ commute with $\kappa$. Indeed Galois acts faithfully on root indices by affine permutations and each conjugate of $\kappa$ acts by $l\mapsto -l+t$ for one of $k$ shifts. If $Y-X>\log4$, put $z=\exp(X-Y)<1/4$. Under a commuting embedding $W$ is a difference of squared moduli. The larger squared modulus divided by the smaller is at most
$$
 ((1+z)/(1-z))^{2/m}\le 1+4z.
$$
Thus these embeddings give a bound at most $4z\exp(2T)$. Averaging, with a harmless factor two of slack in this last estimate, gives
$$
 J\le2T+\log2-\frac{(Y-X-\log4)_+}{k}.
$$
Since $Y=mT-\log2$, this yields $(m-2k)T\le X-kJ+(k+3)\log2$. Insert (2) and $X=J+\log m+\log B+\log D$ to get
$$
 \log D\ge(m-k-1)J-\log m-(m-2k)C-(k+3)\log2+
 \left(\frac{m-2k}{b}-1\right)\log B.                                 \tag{3}
$$
At $e=k+1$ the part independent of $B$ exceeds $(\log m)/7$ precisely when
$$
 m^{(7(m-k-1)-8k)(k-1)}>k^{7k(m-2k)}\,2^{7k(k-1)(k+3)}.
$$
The certificate checks this integer inequality for each pair. Each further unit of $e$ adds $(m-k-1)(\log m)/k$, proving (1). Only the class and matrix checks and this endpoint inequality use the parameter table. The argument gives no upper bound on the contribution of primes passing the test.
