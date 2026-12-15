# What survives when the factor ratio has no root

[Height and degree](../research/results/binomial.md#height-of-the-binomial-difference-ratio) · [Open estimate](../research/results/abc.md#uniform-height-for-binomial-difference-units) · [Original factor test](BinomialFactorOrders.md) · [Exact checks](../scripts/verify_binomial_difference_units.py)

A ratio of differences produces an $S$-unit equation even when the original factor ratio has no global root. Its prime support omits the entire base $Z$ away from $k$. The price is a field of degree up to $m^2$ over the field containing the factors and the roots of unity. In the full degree case the two norms are constant in the bases, while the trace recovers the original parameter.

## The two units

Let $N=U^a,V^k,Z^m$ be the terms of a positive primitive three-power sum with nonunit bases, $H$ the largest term, and independently reduced exponents (four or odd primes). Take $m>k$ prime. In the order $H=N,V^k,Z^m$ use signs $(\varepsilon,\delta)=(+,-),(+,+),(-,+)$ in
$$
 V^k-\varepsilon N=\delta Z^m.
$$
Use [the specified roots](BinomialFactorOrders.md#statement-at-every-height) $\alpha^k=\varepsilon N$, $\zeta$ primitive of order $k$, and put
$$
 K=\mathbb Q(\zeta,\alpha),\quad M=K(\mu_m),\quad w=V/\alpha,\quad F_i=V-\zeta^i\alpha.
$$
Here $\mu_m$ denotes the group of $m$th roots of unity. For any choices of roots take
$$
 x^m=A=F_1/F_0,\quad y^m=B=F_2/F_0,\quad
 t=\frac{y-1}{x-1},\qquad \lambda=\frac{B-1}{A-1}=1+\zeta .
$$
The values $1,A,B$ are distinct and nonzero. Let $L=M(x,y)$ and take $S$ to consist of the infinite places and the places above $kU$.

**Both $t$ and $1-t$ are $S$-units.** In a further field take $\beta_0^m=F_0$, $\beta_1=x\beta_0$, $\beta_2=y\beta_0$. All three are algebraic integers. Each difference divides $F_i-F_j=\alpha(\zeta^j-\zeta^i)$, whose finite prime divisors lie over $kU$ by separable reduction of the roots of unity. Now $t=(\beta_2-\beta_0)/(\beta_1-\beta_0)$ and $1-t=(\beta_1-\beta_2)/(\beta_1-\beta_0)$. The unit statement descends by valuations. When the specified ratio has a root, [the global-root theorem](GlobalRootHeight.md) allows a choice of both roots in $K$ and bounds the height there.

The field $L$ is unramified over $\mathbb Q$ away from $kmU$. Indeed $M$ is unramified there by separable reduction. At such a prime at most one of all $k$ factors is a nonunit. Their product $\delta Z^m$ makes its valuation a multiple of $m$. Thus $A,B$ have valuations divisible by $m$, and after removing the corresponding powers of a local uniformizer we only adjoin $m$th roots of units at residue characteristic different from $m$. This is where the exact power on $Z$ enters.

## Degree and recovery under a missing root

Assume $F_0/F_1\notin K^{\times m}$. Let $r$ be the dimension of the span of $[A],[B]$ in $K^\times/K^{\times m}$ over $\mathbb F_m$. Then
$$
 r\in\{1,2\},\qquad M(t)=L,\qquad [L:M]=m^r .
$$
The norm makes the map on power classes from $K$ to $M$ injective since $[M:K]\mid m-1$. [Kummer theory](https://www.jmilne.org/math/CourseNotes/FT.pdf#page=75) therefore gives the degree. Each automorphism over $M$ acts by $(x,y)\mapsto(\xi x,\eta y)$ for $\xi,\eta\in\mu_m$. If it fixes $t$, then
$$
 (\eta-1)y=t(\xi-1)x .
$$
Either both multipliers are one, or applying the automorphism a second time gives $\xi=\eta\ne1$. The latter forces $y=tx$, contradicting $t\ne1$. Thus the stabilizer is trivial.

Write $h$ for the [absolute logarithmic Weil height](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=13). We have
$$
 \log H-\log 2\le k h(w)=\log\max(V^k,N)\le\log H,\qquad
 |h(1:A:B)-h(w)|\le\log2.                                              \tag{1}
$$
Indeed $w^k=V^k/(\varepsilon N)$ is reduced, and $H\le V^k+N$. The projective coordinates are $(w-1:w-\zeta:w-\zeta^2)$, with inverse $w=(A-\zeta)/(A-1)$. Both linear comparisons cost at most a factor two at infinity and one elsewhere.

For any nonidentity automorphism write $t'$ for its value on $t$. Then
$$
 x=\frac{t'+\eta(1-t)-1}{\xi t'-\eta t}.
$$
If the denominator vanished, so would the numerator, giving $\eta(\xi^{-1}-1)t=1-\eta$. This would make the automorphism trivial or put $t$ in $M$. At each place the numerator and denominator are bounded by $\max(1,|t|)\max(1,|t'|)$ times four at infinity and one elsewhere. Since $h(t')=h(t)$, we obtain
$$
 \boxed{\quad \frac{\log H-(k+1)\log 2}{2km}-\log 2
       \ \le\ h(t)\ \le\ \frac{\log H}{km}+(1+1/m)\log 2 .\quad}          \tag{2}
$$
For the lower bound use $h(w)\le m h(x)+\log2$. For the upper bound use $h(t)\le h(1:x:y)+\log2$ and $m h(1:x:y)=h(1:A:B)$.

## When the two classes are independent

If $k$ is odd prime and $\alpha$ irrational, the missing root forces $r=2$. Indeed the [affine Galois action](BinomialFactorOrders.md#ideal-and-element-tests) contains all translations and all multipliers on the indices modulo $k$. The sum of the classes of the $F_i$ is zero by the signed product. The map $e_i\mapsto[F_i]$ therefore factors through the permutation module over $\mathbb F_m$ modulo the constant vector. This quotient is simple. Over an algebraic closure the translation has $k-1$ distinct nonconstant character lines, permuted transitively by the multipliers. Any invariant subspace is a sum of these lines and must be zero or the full quotient. The missing root makes the map nonzero, hence injective on the quotient. The vectors $e_1-e_0$ and $e_2-e_0$ are independent there since $m\nmid k$. No such simplicity is needed for (2).

For **any** $r=2$ the conjugates run through all $m^2$ pairs of multipliers. Products and sums give
$$
 N_{L/M}(t)=\lambda^m,\qquad N_{L/M}(1-t)=(1-\lambda)^m,\qquad
 \frac{\operatorname{Tr}_{L/M}(t)}{m^2}=\frac1{1-A}=\frac{w-1}{\zeta-1}.   \tag{3}
$$
For the first two products use $\prod_{\eta}(\eta y-1)=B-1$ and $\prod_\eta(\xi x-\eta y)=A-B$. For the trace use $\sum_\eta(\eta y-1)=-m$ and $\sum_\xi(1-\xi x)^{-1}=m/(1-A)$. In particular the two norms lose all dependence on $w$, while the normalized trace gives an $S$-integer. Its reciprocal has a pole wherever $F_0$ has a zero away from $kU$.

There is a sharper height comparison in this case,
$$
 \left| h(t)-\frac{m-1}{m^2}h(1:A:B)-\frac{h(\lambda)}{m^2}\right|
 \le 3\log2 .                                                           \tag{4}
$$

**Proof.** At each place use the absolute value extending the usual one on $\mathbb Q$, with local degree weights in heights. Put $c=2$ at infinity and $c=1$ elsewhere. Define
$$
 D_{\xi\eta}=\max(|x-\xi|,|y-\eta|),\quad
 W=\max(1,|x|,|y|),\quad J=\max(|A-1|,|B-1|).
$$
The sum over places of $\log\prod D_{\xi\eta}$ with these weights is $m^2h(t)$, by projective height and conjugacy. Choose $\xi_0,\eta_0$ minimizing the respective distances and put $D_0=D_{\xi_0\eta_0}$. The product formulas for $x^m-1,y^m-1$ give $D_0\ge J/(cW)^{m-1}$.

For $W\le c$, the triangle inequality and minimality give
$|x-\xi|\ge|\xi_0-\xi|/c\ge W|\xi_0-\xi|/c^2$ and the analogous estimate for $y$. For $W>c$ we have $D_{\xi\eta}\ge W/c$ for all pairs. Thus for all $W$, off the exceptional pair we can use $D_{\xi\eta}\ge W|\xi_0-\xi|/c^2$ when $\xi\ne\xi_0$, and $D_{\xi_0\eta}\ge W|\eta_0-\eta|/c^2$ otherwise. Multiplying and using $\prod_{\xi\ne\xi_0}|\xi_0-\xi|=|m|$ gives
$$
 \prod D_{\xi\eta}\ \ge\
 \frac{J}{(cW)^{m-1}}\left(\frac{W}{c^2}\right)^{m^2-1}|m|^{m+1}.
$$

In the other direction, $D_0\le J(c^2/W)^{m-1}/|m|$. For $W\le c$ this follows by multiplying the same lower bounds for each coordinate separately over its nonclosest roots. For $W>c$ use $J\ge W^m/c$, $D_0\le cW$ and $c^{2m-4}\ge|m|$ since $m\ge5$. Hence
$$
 \prod D_{\xi\eta}\ \le\
 \frac{J}{|m|}\left(\frac{c^2}{W}\right)^{m-1}(cW)^{m^2-1}.
$$
Both bounds have $W$-exponent $m^2-m$. Sum logarithms over all places. The terms in $\log|m|$ cancel by the product formula. The term from $J$ is $h(\lambda)$, and that from $\log W$ is $h(1:A:B)/m$. Dividing by $m^2$ proves (4).

## A trace in degree m

On the missing-root branch let $J_0=K(x)$ and $P=1/(1-x)$. Then $[J_0:K]=m$ by the degree over $M$. Set
$$
 C=\frac{1}{1-A}=\frac{w-1}{\zeta-1},\qquad
 D_m(T)=T^m-(T-1)^m,\qquad u=D_m(P).
$$
The conjugates of $P$ over $K$ run through $1/(1-\xi x)$ for $\xi\in\mu_m$. Since $P^m=C D_m(P)$, its monic minimal polynomial is $T^m-C D_m(T)$. In particular
$$
 \operatorname{Tr}_{J_0/K}(P)/m=N_{J_0/K}(P)=C,\qquad N_{J_0/K}(u)=1 .
$$
The coefficient $C$ is integral away from $kU$, so $P$ and $u$ are too. The norm makes $u$ a unit there. In rank two, taking just the conjugates of $y$ gives
$$
 \operatorname{Tr}_{L/M(x)}(t)/m=P,\qquad
 N_{L/M(x)}(t)=\lambda u,\qquad N_{L/M(x)}(1-t)=(1-\lambda)u.
$$
Indeed the two products have numerators $B-1,A-B$ respectively and common denominator $(x-1)^m$. Thus partial norms yield only one unit up to constant factors. The normalized trace keeps the scale in a field of relative degree $m$.

At each place of $K$ over $U$ away from $km$ exactly one place of $J_0$ has $x$ reducing to one. The simple lift lies in the completion of $K$ and defines an embedding since $X^m-A$ is irreducible. Every other lift has a different reduction from one. For valuations normalized by $v(\ell)=1$ at the underlying rational prime $\ell$ this gives
$$
 v(C)=-a\,v(U)/k,\qquad v(u)=
 \begin{cases}
 (m-1)v(C)& x\equiv1,\\
 -v(C)& x\not\equiv1.
 \end{cases}
$$
This follows from $v(1-A)=v(1-x)$ at the simple lift and $u=P^m/C$. The exponent $a$ also occurs in the **reduced denominator** of $(1+(\zeta-1)C)^k=V^k/(\varepsilon U^a)$. Any attempt to use the third power should retain that constraint. It disappears if one keeps only the set of allowed primes.

## The quantitative question

Let $d=\log\operatorname{rad}U$, $\rho=\log\operatorname{rad}(UVZ)/\log H$. An effective estimate
$$
 \log(1+h(t))\le C_0 k^b d + C_0\log m                                    \tag{5}
$$
for one choice of roots in the missing-root case would give $\log\log H\ll k^{\max(b,2)}d$ there by (2) and [the existing bound $\log m\le680 k^2d$](LeastBasePrime.md#the-cost-of-the-other-exponent). Here $C_0,b>0$ must be effective absolute constants. If $2d\ge\rho\log H$ we already have a direct height bound in $d,\rho$. Otherwise $k<4/\rho$. Choosing $U$ with the least largest base prime $P_*$ gives $d\le P_*\log4$ and hence the [requested rate](../research/results/abc.md#least-largest-base-prime-at-positive-radical-exponent) on this branch. The global-root case follows from [the stronger estimate](GlobalRootHeight.md). For $k=m$ or $m=4$, we already have $m\le4/\rho$ when $2d<\rho\log H$, so [the reduced-label bound](BinomialUnitHeight.md) suffices.

The [unconditional estimate](BinomialUnitHeight.md) gives $\log(1+h(t))\le248 k^2m^2(d+\log(km))$. Its positive power of $m$ loses this deduction. Equations (1)–(2) also show that the desired bound on $\log\log H$ would bound $\log(1+h(t))$ on these inputs. The reformulation by itself supplies no saving. An independent estimate has to use more than the two norms in (3). One can equivalently seek (5) with $P$ in place of $t$, allowing different absolute constants. Indeed $|h(P)-h(x)|\le\log2$ and $|m h(x)-h(w)|\le\log2$ by the fractional linear formulas, so (1) and (2) compare $h(P)$ and $h(t)$ up to absolute factors and an additive constant. The [cubic controls](CubicTraceUnit.md) show why the denominator and unit profile alone fail. Using the ramification supplied by the companion power and comparing two conjugates of $u$ [saves a factor of $m/4$](TraceUnitHeight.md) in the previous bound for $\log\log H$. Even (5) allows all three largest base primes to grow and does not exclude an isolated equality.

## Arithmetic control

The relaxed equality $17^3+2^7=71^2$ has $k=3,m=7,N=71^2,V=17,Z=2$. It tests the field construction with a square in place of the selected Beal power. The cubic $T^3-71^2$ is irreducible. At $211$ take $\zeta=14$ and reduce $\alpha$ to $21,83,107$ in turn. These choices give places because the cubic remains separable, all three roots lift by Hensel, and the real pure cubic and the quadratic cyclotomic field have coprime degrees. With respect to the element $58$ of order seven, the discrete logs of $(A^{30},B^{30})$ are $(6,0),(1,1),(0,6)$. Since seventh powers have thirtieth power one in this residue field, the first two rows already prove independence. The degree over $M$ is therefore $49$.

Run `python3 -B scripts/verify_binomial_difference_units.py` for the residue calculations and the exact finite-field checks of (3) and the intermediate trace and norm identities. The field, valuation and height arguments are written proofs. The control gives no primitive Beal solution.
