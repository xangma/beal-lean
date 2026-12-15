# Cubic exclusions with a moving base and exponent

[Research record](../research/results/cubic-units.md#cubic-unit-family-with-moving-exponent) · [First comparison at 23](CubicPade23.md) · [Arithmetic checks](../scripts/verify_cubic_family.py)

## The family

Let $b\ge2^{48}$ be an integer with $b\equiv2\bmod6$ such that $P=b^3-1$ is cube-free. Put $F=\mathbb Q(\theta)$ with $\theta=\sqrt[3]P>0$. For every prime
$$
 b^{1/2}\le m\le b^{2/3},\qquad m\nmid h_F
$$
where $h_F$ is the class number, the following holds. Take $N=P^a d^3$, $a\ge2$, $3\nmid a$, $d\ge1$ with integer parameters. In every pairwise coprime positive triple satisfying $V^3-\varepsilon N=\delta Z^m$, for either sign in each position,
$$
 \boxed{\max(N,V^3)>P^{am/9}.}                                      \tag{1}
$$
In particular $d\le P^{a(m-9)/27}$ forces $V^3>P^{am/9}$, excluding $N=V^3+Z^m$. For $d=1$ this is $V^3>N^{m/9}$. It includes genuine power terms $N=(P^s t^3)^r$ with $sr=a$, $d=t^r$, $r>2$ and $3\nmid sr$.

For each such $b$ the class-number proviso removes **at most six primes** from the interval, uniformly in all other data. The admissible $b$ have positive lower density. Both assertions are proved below. The comparison replaces the fixed identity with right side $2^{23}$ by the unit of norm $b^3-P=1$, which works for every $m$ in the indicated range.

## One generator for varying exponents

Let $K=F(\zeta)$ with $\zeta$ a primitive cube root of unity, and let $\sigma$ fix $\zeta$ and send $\theta$ to $\zeta\theta$. Put
$$
 f=V-\varepsilon d\theta^a,\quad g=b-\theta,\quad
 A=\sigma f/f,\quad B=\sigma g/g,\quad
 L=\log\theta,\quad J=\log(b+\theta),\quad H=\log\max(N,V^3)/3 .
$$
Here $P$ is noncubic, $K$ is the splitting field of degree six and $F$ has signature $(1,1)$. Since $P\equiv7\bmod9$ and $3\nmid a$, if $3\nmid d$ then $\varepsilon N$ is not a cube modulo 9. If $3\mid d$, primitivity gives $3\nmid Z$ directly. Thus always $3\nmid Z$. The norm of $f$ is $\delta Z^m$. At a prime over $Z$ the differences of its three conjugates are units since the prime is away from $3Pd$ and $3\nmid a$. Only one conjugate can vanish there. Thus the ideal of $f$ in $K$ is an $m$th power, and this descends to $F$ since the relative degree is two. The ideal root is principal by $m\nmid h_F$.

For $p\mid P$ write $s_p=v_p(P)\in\{1,2\}$, with local valuations normalized by $v(p)=1$. Both $g$ and $f$ are units locally. Then
$$
 v(B-1)=s_p/3,\qquad v(A-1)=as_p/3+v_p(d).
$$
Inertia contains $\sigma$ at every such place since $v(\theta)=s_p/3$ and the cyclotomic step is unramified at $p\ne3$. For a local unit $c$ in the field, $c/\sigma c$ therefore reduces to one. If $p=m$, the ramification index is three, so $v(t-1)\ge1/3$ for $t$ reducing to one and
$$
 v(t^m-1)=1+v(t-1)\quad(t\ne1).
$$
Indeed the linear term in the binomial expansion strictly dominates for $m>4$. At $p\ne m$ the corresponding depth is $v(t-1)$.

The unit $g$ cannot be an $m$th power in $F$. Otherwise $B=t^m$ with $t$ a quotient of conjugate units. At $m\mid P$ the preceding characteristic-$m$ inequality would already contradict $s_m/3<1$. In the remaining case the depths of $t-1$ above $P$ give
$$
 L\le h(t-1)\le J/m+\log2,
$$
which is impossible since $L>33$, $J<L+1$ and $m\ge2^{24}$. Here and below $h$ is absolute logarithmic height with weights $[K_v:\mathbb Q_p]/6$ at each rational place $p$. The bounds $h(B)\le J$ and $h(A)\le H+\log2$ follow from the integral coordinates for the ratios.

By [Dirichlet's unit theorem](https://math.mit.edu/classes/18.785/2025/LectureNotes15.pdf#page=8) the units of $F$ modulo $m$th powers have order $m$. Thus $g$ generates this quotient. Write $f=g^i c^m$ with $c\in F^\times$ and $|i|\le(m-1)/2$. For $u=c/\sigma c$ we have
$$
 u^m=B^i/A,\qquad h(u)\le (H+\log2)/m+J/2,
 \qquad u\equiv1\ \text{above }P.                                    \tag{2}
$$
The last assertion uses that $c$ is a unit there. If $i=0$ then $u\ne1$ and the depths give
$$
 aL-\log m\le h(1-u)\le(H+\log2)/m+\log2.
$$
This rules out $H\le amL/9$ since $\log m<L$ and $a\ge2$. For $i\ne0$, $v(B^i/A-1)=s_m/3$ at $m\mid P$ since $m\nmid i$ and $a\ge2$. This is impossible by the characteristic-$m$ inequality. Hence for $i\ne0$ it suffices to handle $m\nmid P$.

## Comparison above all primes of the base

Assume $H\le amL/9$ and $i\ne0$. At $p\mid P$ the root $B^{i/m}$ given by the binomial series around one has integral coefficients and reduces to one. By (2) and the unit derivative it agrees with $u$ to depth at least $as_p/3$. Apply the [homogeneous Padé comparison](CubicPade23.md#local-contact-and-global-cost) with exponent $i/m$, multiplier $D_n=m^{n+v_m(n!)}$ and arguments $\sigma g,g$. The scaled form
$$
 T_n=D_n\big(uQ_n^*(\sigma g,g)-P_n^*(\sigma g,g)\big)
$$
has depth at least $\min(a,2n+1)s_p/3$. This follows by substituting $B-1$ of depth $s_p/3$ in the remainder of order $2n+1$. At other finite places the form is bounded by $\max(1,|u|_v)$ since its coefficients after scaling are integral. At infinity each homogeneous polynomial is bounded by $4^n(b+\theta)^n$ by positivity and Vandermonde. Choose one of $n=j-1,j$ with $j=\lfloor(a-1)/2\rfloor$ so $T_n\ne0$ by the consecutive determinant. For $j=0$ take $n=0$ since $u\ne1$. Indeed some $p\mid P$ does not divide $i$, as $\operatorname{rad}P\ge\sqrt P>m>|i|$. There $B^i-1$ and $A-1$ have unequal depths. Then $2n+1\le a\le2n+4$.

The product formula, summing $s_p\log p/3$ to $L$, gives
$$
 (2n+1)L\le n\left(J+\log4+\frac{m}{m-1}\log m\right)+h(u)+\log2 .
$$
We have $\log b-L<0.01$, $J<L+1$ and $(\log m)/(m-1)<0.01$. The bracket is less than $5L/3+3$ since $\log m\le(2/3)\log b$. Substituting (2) now gives
$$
 (2n+1)L < n(17L/9+3)+17L/18+1.21 .
$$
This contradicts $L>33$, proving (1).

## Number of exceptions and supply of bases

The discriminant of $F$ divides $-27P^2$. [Minkowski's bound](https://math.mit.edu/classes/18.785/2025/LectureNotes14.pdf#page=7) supplies an integral ideal of norm at most $X=6b^3$ per ideal class. For each positive integer $n$ the number of ideals of norm $n$ is bounded by the number of ordered triples of positive integers of product $n$. Indeed each prime has at most three prime ideals above it, with positive residue degrees. A choice of ideal exponents maps injectively to the triple of exponents weighted by those degrees and padded with zeros. Consequently
$$
 h_F\le\sum_{ij\le X}\frac{X}{ij}\le X(1+\log X)^2 < b^{7/2}.
$$
The final inequality follows from $6(1+\log6+3x)^2<e^{x/2}$ at $x=48\log2$ and increasing ratio of right to left thereafter. Seven distinct prime divisors of $h_F$ of size at least $b^{1/2}$ are therefore impossible. There are at least eight primes in the interval by [Bertrand's postulate](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf#page=1) applied to the eight successive doublings starting at $\lfloor\sqrt b\rfloor$, since $b^{1/6}\ge256$.

Finally count $b\le Y$ in the progression $2\bmod6$. Neither 2 nor 3 divides $P$. If $p^3\mid P$ then $p\ge5$ and $p^3$ divides $b-1$ or $b^2+b+1$, as their gcd divides three. Thus $p\le(Y+1)^{2/3}$. The congruence $b^3=1\bmod p^3$ has at most three solutions by simple lifting. With the progression condition this discards at most
$$
 \sum_{5\le p\le(Y+1)^{2/3}}3\left(\frac{Y}{6p^3}+1\right)
 \le Y/64+3(Y+1)^{2/3}
$$
integers since $\sum_{n\ge5}n^{-3}\le\int_4^\infty t^{-3}\,dt$. This leaves lower density at least $1/6-1/64$ among all positive integers $b$.

As a concrete check, $b=281474976710690$ gives a cube-free $P$. Of the first 2048 integers above $\sqrt b$, the [exact replay](../scripts/verify_cubic_family.py) finds 116 primes, all below $b^{2/3}$. At least 110 of those primes satisfy (1). The check does not identify the possible exceptions individually.

When $m\mid P$ a [separate argument](CubicRamifiedExclusion.md) gives exclusions for all cube sizes and permits much smaller bases. The exceptions depend on $b$, without any assertion that a prescribed prime avoids them. The inequality permits a cube larger than the stated threshold and does not bound all three terms from above.
