# A smaller equality from the square norm

Let $G$ be the gcd of the multiplicities above three in a primitive positive equality of three nonunit powers. The labels are independently $4$ or odd primes. The all-height theorem gives $G=1$ or $2$. In the unresolved least-height case $G=2$, the two odd terms have to be squares and their difference is the even term. Write
$$
 H=c^2,\qquad c^2-a^2=B^e=d b^2,\qquad
 B=d v^2,\quad b=d^{(e-1)/2}v^e,\quad d\in\{2,3,6\}.
$$
Here $a,c>1$ are odd coprime powers, $b>0$ is even, and $e$ is an odd prime. Write $a=A^\rho$ for any actual exponent $\rho\ge2$ on that root. An original fourth-power label supplies $\rho=2$, and further base multiplicities may supply $\rho\ge3$. Assume $c=c_0^s$ admits an **odd prime** label $s$. The results below hold for any equality of this shape. Minimum height is used only to exclude a smaller equality. [Reduction and ideal factorization](SquareProductDescent.md) · [Multiplicity gcd](FreyDivisionFields.md#the-common-exponent-outside-two-and-three)

Write $O,D$ for the odd and even integers among $(c\pm a)/2$. They are coprime with $4OD=B^e$, so $O$ is an $e$th power. The square norm gives a second pair of halves, at the smaller height $c_0$. **If $\rho\ge3$ and $s\nmid aO$, a power of exponent at least three on the smaller even half gives a primitive three-power equality of height $<c_0=H^{1/(2s)}$.** Under these same hypotheses, at minimum height if $s>30$ and $e\,v_2(B)-2\ge3$, then $D$ must have at least two distinct odd prime divisors and $O$ a third. The number of other base primes is unrestricted. For $e\ge7$ the earlier fourth-power exclusion supplies $\rho\ge3$, and the dyadic inequality is automatic. [Descent record](../research/results/squares.md#descent-from-the-even-half-of-a-square-norm-root)

## The two pairs of halves

In $K=\mathbb Q(\sqrt{-d})$ take an integral root $\gamma^s=a+b\sqrt{-d}$. At primes over $2db$ the norm factor is a unit. At every $q\mid c$ it has valuation $2v_q(c)$ at just one of two split primes. The imaginary class number is 1 or 2. The only unit exception at an odd $s$ is $d=s=3$, where reduction modulo two kills the remaining Eisenstein unit modulo cubes. These facts give the root for all three $d$. For $d=3$ one can choose $\gamma\equiv1\bmod 2\mathcal O_K$. For $s\ne3$ this follows from $\mathbb F_4^\times$ of order three. For $s=3$ multiply a root by the unique cube root of unity giving that residue. Thus $\gamma\in1+2\mathcal O_K\subset\mathbb Z[\sqrt{-3}]$. The other two maximal orders already have integral coordinates. [Units and primes above $2,3$](SquareProductDescent.md#the-two-norm-factors-outside-the-split-case)

Write $\gamma=f+g\sqrt{-d}$. Its positive norm is **$c_0^2$**. Expanding the odd power shows $f\mid a$, so $f$ is odd. If $d$ is odd the norm forces $g$ even. For even $d$ the imaginary coefficient modulo two is $g$. Thus $g$ is even in all cases. Both coordinates are nonzero, $\gcd(f,dg)=1$, and $\gcd(c_0,2dfg)=1$, by primitivity and the norm. Set
$$
 L=(c_0+f)/2,\quad M=(c_0-f)/2,\quad
 \alpha=\sqrt L+\operatorname{sgn}(g)\sqrt{-M},\quad \beta=\bar\alpha .
$$
Then $L,M$ are positive, coprime and of opposite parity, $4LM=dg^2$, $\alpha^2=\gamma$ and $\alpha\beta=c_0$. Define
$$
 W_\pm=\frac{\alpha^s\pm\beta^s}{\alpha\pm\beta},
 \qquad R=\frac{\gamma^s+\bar\gamma^s}{2f}.
$$
All three are nonzero integers. Squaring the sum and difference of $\alpha^s,\beta^s$ gives the simultaneous identities
$$
 \frac{c+a}{2}=L W_+^2,\qquad \frac{c-a}{2}=M W_-^2,
 \qquad a=fR,\qquad b=g W_+W_- .                                      \tag{1}
$$
This splits the single imaginary-coordinate factor in the earlier descent. The signs of $f,g,W_\pm,R$ are unrestricted. [Previous coordinate power test](ComplementaryLehmerPowers.md#the-exact-power-test)

For clarity, put $h=(s-1)/2$. The coefficients of $L^{h-j}(-M)^j$ in $W_+,W_-$ are respectively $\binom{s}{2j},\binom{s}{2j+1}$. In $R$ the corresponding variables are $f^2,dg^2$, with even binomial indices. In particular $W_\pm$ are odd and coprime (their squares divide the two coprime original halves). A prime of $L$ can divide $W_+$ only at $s$, and a prime of $M$ can divide $W_-$ only at $s$. A prime of $f$ can divide $R$ only at $s$. If $s\mid f$, then $v_s(R)=1$ by the end term $s(-dg^2)^h$ and $s^2\mid f^2$. For $s\ge5$ the corresponding correction on $W_+$ at $s\mid L$, or on $W_-$ at $s\mid M$, also has valuation one since $h\ge2$. If $s\nmid LM$, both $W_\pm$ are units at $s$ by their end terms modulo $s$.

At $s=3$ the exact factors are $L-3M$ and $3L-M$, with product $3f^2-dg^2$. If $3\mid g$ this product has valuation one. If $3\mid d$ and $3\nmid g$, its valuation is one for $d=6$ and $1+v_3(f^2-g^2)$ for $d=3$. At primes of $2d$ different from $s$ both $W_\pm$ are units. These formulas retain the actual requirements $\rho\mid v_q(|fR|)$ and $v_q(|g W_+W_-|)=v_q(d)(e-1)/2+e v_q(v)$, also when $q$ is a label or divides a coefficient. Primes of $c_0$ divide neither coordinate of $\gamma^s$.

## The strict descent

Let $O_0,D_0$ be the odd and even members of $\{L,M\}$. Since $W_\pm$ are odd, they go to $O,D$ respectively in (1). If $s\nmid aO$, then $\gcd(f,R)=1$, and $O_0$ is coprime to its corresponding $W_\pm$. Thus $|f|$ is a $\rho$th power and $O_0$ an $e$th power, allowing one. This condition permits $s\mid D$. Also
$$
 |f|=|O_0-D_0|,\qquad O_0+D_0=c_0,\qquad v_2(D_0)=v_2(D)=e\,v_2(B)-2.
$$
Suppose $\rho\ge3$ and $D_0$ is a nonunit power of exponent at least three. If either $O_0$ or $|f|$ equals one, the other and $D_0$ are consecutive nonunit powers of exponents at least three, unless $D_0=2$. Both possibilities are impossible. Hence $|f|,O_0,D_0$ give three pairwise coprime nonunit powers. Put the largest on the right and reduce each exponent to four or an odd prime divisor as needed. All terms are strictly below $c_0$. The earlier uncorrected norm equation $f^2+dg^2=c_0^2$ could end at a mere square. Here the third power comes from $|O_0-D_0|=|f|$, even when $c_0$ itself has no proper-power presentation. [Mihăilescu's consecutive-powers theorem](https://doi.org/10.1515/crll.2004.048) · [Earlier descent](ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality)

In particular, if $v_2(D_0)\ge3$, minimum height forces an odd prime of **$D_0$ itself**, since a purely dyadic $D_0$ would be a high power. This prime divides $dg$, by $4LM=dg^2$. Formula (1) locates it on the even original half. The older descent tested the entire $D$ for being a power. For example $D=2^k\ell^{2e j}$ can have multiplicity gcd one. The following argument excludes a single odd divisor on $D$ under the stated hypotheses regardless of this gcd or the support on $O$. [Earlier half test](OddSquareNeighbors.md#descent-and-the-exceptional-even-halves)

## Three orders on the actual coordinates

Put $\tau=\alpha/\beta=\gamma/c_0\in K$. The algebraic integers $\alpha,\beta$ form a Lehmer pair. Indeed $(\alpha+\beta)^2=4L$ and $\alpha\beta=c_0$ are coprime nonzero integers. At either prime above $q\mid c_0$ the valuation of $\tau$ is $\pm v_q(c_0)$, so $\tau$ is not a root of unity. For **each** $j\in\{s,2s,4s\}$ with $j>30$, Bilu–Hanrot–Voutier gives a primitive prime $\ell_j$ of the $j$th Lehmer number of this single pair. It avoids $(\alpha^2-\beta^2)^2=-4dg^2$. At a place above $q\mid c_0$ just one of $\alpha,\beta$ vanishes on reduction, so $q$ cannot divide the Lehmer number. The Lehmer denominator is a unit at $\ell_j$. Primitivity gives order exactly $j$ for $\tau$ in the residue norm-one group, of size $\ell_j-(\frac{-d}{\ell_j})$. At split primes the two components are inverses. A smaller order greater than two would make $\ell_j$ divide the corresponding earlier Lehmer number, and the discriminant excludes orders one and two. The primes for different orders are distinct and avoid $2,3,d,s,g,c_0$. [Bilu–Hanrot–Voutier, definitions and Theorem 1.4](https://doi.org/10.1515/crll.2001.080) · [Order record](../research/results/squares.md#three-orders-in-a-square-norm-lehmer-pair)

| Order | Divisor in the original equality | Lower bound | Exact first valuation |
|---|---|---:|---|
| $s$ | $\ell_s\mid W_-$, on $(c-a)/2$ | $2s-1$ | $v_{\ell_s}(b)=e\,v_{\ell_s}(v)$ |
| $2s$ | $\ell_{2s}\mid W_+$, on $(c+a)/2$ | $2s-1$ | $v_{\ell_{2s}}(b)=e\,v_{\ell_{2s}}(v)$ |
| $4s$ | $\ell_{4s}\mid R$, on $a$ | $4s-1$ | $v_{\ell_{4s}}(a)=\rho\,v_{\ell_{4s}}(A)$ |

Indeed $\tau^s=(a+b\sqrt{-d})/c$. At orders $s,2s$ it reduces to $+1,-1$ respectively. At order $4s$, $\tau^{2s}$ reduces to $-1$ and $\tau^2\ne-1$, so the prime divides $a$ and avoids $f$. The norm-one group has even order, hence at either of the first two primes its order is divisible by $2s$. At a place above $\ell_j$, normalize $v(\ell_j)=1$. The first valuation $v(\tau^j-1)$ equals the table entry by factoring $\tau^{2s}\mp1$ using $(a+b\sqrt{-d})/(a-b\sqrt{-d})$. At order $s$ the other factor $\tau^s+1$ is a unit, and at order $4s$ the factor $\tau^{2s}-1$ is a unit. The orders use the primitive square norm, while the final equalities in the table use the two companion powers. Each divisor on $B$ has valuation $2v_{\ell_j}(v)$ in $B$ and valuation $2e\,v_{\ell_j}(v)$ on its original half.

For $s>30$ each original half therefore acquires an odd prime outside $dg$. Under the least-height descent hypotheses with $v_2(D_0)\ge3$, the prime already on $D_0$ is distinct from both. This proves the three odd divisors on $B$, including two on the specified half, with arbitrary additional support.

**The two-prime boundary at any height.** Suppose $s>30$ and $B$ has at most two distinct odd primes. Both are already in the table, so $d=2$ and $|g|=2^h$ with $h\ge1$. Since $LM=2^{2h-1}$, one half is one and the other is $2^k$, where $k=2h-1=e\,v_2(B)-2$. Thus $|f|=2^k-1,\ c_0=2^k+1$. At $k=1$ one gets $e=3$, $c_0=3$. The odd-square cube test forces $3\mid B$, contradicting primitivity. For $k>1$ the number $2^k-1$ is no proper power by Mihăilescu. Hence $s\mid f$ is necessary for $a=|fR|$ to be a proper power. In particular $s\mid a$, $s\nmid B$, and $\rho\mid 1+v_s(2^k-1)$. Also $k$ is odd, so $3\mid c_0$ and again $e\ne3$. These are necessary conditions on the remaining $d=2$ placement. [Odd-square cube test](OddSquareNeighbors.md#descent-and-the-exceptional-even-halves)

## What the multiplicities leave open

The primitive-divisor theorem gives no upper bound on a first valuation. Even with the square norm, raising $\alpha,\beta$ to an odd power $J$ coprime to $s$ preserves the three orders. The new pair is again a Lehmer pair since its squared sum is $4L$ times an integral square and at primes of $c_0$ precisely one conjugate vanishes. At each chosen first prime the new valuation is $v(\tau^j-1)+v_{\ell_j}(J)$ by odd-prime lifting of the exponent at an unramified place. Taking $J$ supported on those distinct primes can therefore make their depths any prescribed larger values independently. The norm of $\gamma^J$ is still square, and its norm sum is primitive since the right root has the same prime support as $c_0$. This operation need not preserve powers of the whole coordinates.

The replay takes $\gamma=-7+4\sqrt{-2}=(1+2\sqrt{-2})^2$, $c_0=9$, $s=31$. It checks starting depth one at primes of orders $31,62,124$, and then depths $5,5,7$ on the same three primes after reindexing. The even term has dyadic depth five. A different prime on each leg retains valuation two in the corresponding term, so only the target is a genuine Beal power. Taking absolute coordinates preserves the positive norm equation. Reversing the real coordinate exchanges the first two signs. [Exact arithmetic and induction replay](../scripts/verify_square_norm_halves.py)

If $a$ has no exponent above two, the order test still applies, but $|f|$ can remain only a square. If $c$ has no odd prime exponent, the imaginary odd-index orientation is unavailable. Isolating $a$ gives the real field with its rank-one unit group. Such odd fourth-power placements can survive the earlier test only at $e=3,5$. An even fourth power was already excluded at minimum height. With $s\mid aO$ a prefactor can lose the prescribed power, and even in the uncorrected case $D_0$ need not have any exponent greater than two. These tests do not force failure of a whole cofactor or a descent in the remaining $G=2$ cases. For $G=1$ the odd-multiplicity witness already exists and the primitive equality itself remains open. [Standing record](../research/results/division.md#odd-multiplicity-above-three-at-least-height)
