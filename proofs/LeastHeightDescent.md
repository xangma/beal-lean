# Can a least primitive solution descend by changing the isolated power?

Suppose $X+Y=H$ is a primitive positive counterexample of least height $H$, where $X=A^r$, $Y=B^s$, $H=C^u$ and each exponent is independently 4 or an odd prime. The bases are pairwise coprime and exceed one. A unit base would give consecutive nontrivial powers, whose only pair is 8 and 9, and 9 has no exponent above two. [Lean reduction](../lean/Beal.lean) · [Mihăilescu](https://doi.org/10.1515/crll.2004.048)

**No universal rational descent from the three multiplicities.** For every reduced source signature with at least two distinct exponent values, a nonconstant rational change of parameter that guarantees a reduced target signature from the three marked multiplicities alone is a permutation of $0,1,\infty$. The target may be chosen after the entire source signature is known. All six permutations preserve the exact height of the primitive positive equality. The all-equal signatures are already excluded by Fermat's Last Theorem. [Proof below](#rational-changes-of-parameter) · [Wiles](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf)

The real quadratic factors give a more specific arithmetic implication. Interchanging $H$ and $X$ leaves the odd-power class for $Y$ unchanged. If it vanishes for $s=p\ge5$, two different primes at least $2p-1$ must divide $A$ and $C$, one in each, at even multiplicity in $X$ and $H$ respectively. The resulting smaller primitive sum has middle term $B$. Minimality excludes this branch when $B$ is a perfect power of exponent at least three and $p\nmid AC$. Neither condition follows merely from isolating a different term.

## The two real orderings of the same pair

Write $H=WZ^2$, $X=Fx^2$ with $W,F$ squarefree. For an odd omitted exponent $p=s$, put $h=(p-1)/2$ and take the positive roots $z=\sqrt H$, $v=\sqrt X$. The normalized factors in $K=\mathbb Q(\sqrt{WF})$ are
\[
 \xi_H=W^h(WZ+x\sqrt{WF})=(\sqrt W)^p(z+v),\qquad
 \xi_X=F^h(Fx+Z\sqrt{WF})=(\sqrt F)^p(v+z).
\]
Their ratio is $(\sqrt{WF}/W)^p$ in $K$. Their norms are $(WB)^p$ and $(-FB)^p$. The second embedding of $\xi_X$ is negative. If $WF=1$, use the split algebra $\mathbb Q\times\mathbb Q$ and the ordered pairs $(z+v,z-v)$ and $(z+v,v-z)$, differing by $(1,-1)^p$.

If $B$ is even, $H$ and $X$ are odd and equal modulo 8. Hence $WF\equiv1\bmod8$ and 2 splits. In each dyadic embedding both summands of $WZ+x\sqrt{WF}$ are odd. Its two valuations are positive, their sum is $p v_2(B)$, and the sum of the conjugate factors has valuation one. Thus the valuations are $1$ and $p v_2(B)-1$, also in the split algebra. The class is automatically nonzero, with a valuation indivisible by $p$. If $B$ is odd, every finite valuation of $\xi_H$ is divisible by $p$. The trace is a unit at each prime of $B$, selecting one split prime. At the unique ramified prime above each divisor of $W$, the two summands before scaling have valuations at least two and exactly one. This proof works with either $H$ or $X$ even and with arbitrary odd prime factors of that even base. [Real quadratic ideal and unit classes](RealQuadraticTraces.md)

Suppose now $\xi_H=\eta^p$. A nontrivial real unit class or ideal class can obstruct such a root. When it exists, both embeddings are positive and it is integral. Put $\alpha=\eta/\sqrt W,\ \beta=\bar\eta/\sqrt W$ in the ordering $\alpha>\beta>0$. Then $\alpha\beta=B$, $\alpha^p=z+v$ and $\beta^p=z-v$. The root $(\sqrt{WF}/W)\eta$ in the reversed ordering has normalized embeddings $\alpha,-\beta$. At the primes of the respective squarefree part each integral root has valuation one. Its rational trace is divisible by that part, so
\[
 \begin{split}
 \alpha+\beta=\sqrt W L_+,&\quad L_+V=2Z,\qquad
       V=\frac{\alpha^p+\beta^p}{\alpha+\beta},\\
 \alpha-\beta=\sqrt F L_-,&\quad L_-U=2x,\qquad
       U=\frac{\alpha^p-\beta^p}{\alpha-\beta}.
 \end{split}                                                               \tag{1}
\]
The $L_\pm,U,V$ are positive integers. Each quotient is the odd trace polynomial in $S=(\alpha\pm\beta)^2$ and the corresponding norm $b=B$ or $-B$. The bounds are $V\ge B^h$ and **$U\ge p B^h$**. In the difference quotient, pair each term of the geometric sum with its reverse and apply the arithmetic–geometric mean inequality. This uses the actual sign at the second embedding after reversal.

For $p\ge5$ both quotients are odd. At any prime dividing $S$ the trace polynomial has residue $p(-b)^h$. If $2\nmid S$, then both $(\alpha\pm\beta)^2$ are odd since they differ by $4B$. Here $W,F$ are odd, $\eta,\bar\eta$ are dyadic units, and divisibility of either quotient by 2 would give order $p$ for their ratio in a residue field of size at most four. This proves the assertion. The trace polynomial is $S^h\bmod p$. If $p\mid S$ and $p\nmid b$, its $p$-valuation is exactly one, since the intermediate coefficients are divisible by $p$, the terminal term is $p(-b)^h$ and $h\ge2$. [Coefficient formula](RealQuadraticTraces.md#varying-even-right-bases)

Consequently both $L_\pm$ are even. Put $D_+=W(L_+/2)^2,\ D_-=F(L_-/2)^2$. Equation (1) gives
\[
             D_-+B=D_+,\qquad H=D_+ V^2,\qquad X=D_- U^2 .                 \tag{2}
\]
Here $D_+<H$ and the three terms of the smaller sum are pairwise coprime. Both $V,U$ exceed $p$ since $B\ge3$. Apart from a single possible factor $p$, their primes are odd and prime to their respective $S=4D_\pm$, by the same polynomial formula and primitivity. Both quotients therefore supply a prime $\ell\ne p$, dividing $C$ in $V$ and $A$ in $U$. The primes are distinct and their valuations in $H$ and $X$ are even. A divisor of the corresponding squarefree part divides $S$, and a divisor of the other part contradicts $\gcd(X,H)=1$. Thus both primes are unramified in $K$. At the prime in $V$ the ratio $\eta/\bar\eta$ has exact order $2p$. At the one in $U$ it has order $p$. Order one for the corresponding signed $p$-th root of unity would make $S=0$ in the residue field. Frobenius fixes or inverts the ratio according as $\ell$ splits or is inert, so $p\mid\ell-(WF/\ell)$ in both cases, taking the symbol as $+1$ for the split algebra. In particular $\ell\ge2p-1$.

Away from $p$, every prime of $D_\pm$ has its original multiplicity. Also $p\mid D_+$ exactly when $p\mid C$, and then $v_p(D_+)\equiv-2\bmod u$. The corresponding assertion for $D_-$ uses $A,r$. Thus the exact smaller equation has the form
\[
       p^{(r-2){\bf1}_{p\mid A}}a_0^r+B
          =p^{(u-2){\bf1}_{p\mid C}}c_0^u.                                  \tag{3}
\]
At most one weight occurs. If $p\nmid AC$ and $B=b^k$, $k\ge3$, (3) is a smaller primitive Beal solution, contradicting least height. With an unrestricted $B$, (2) alone descends to an equation with exponent one on $B$. A weight in (3) also requires a separate perfect-power test. When $H$ and $X$ are squares and $B$ is odd, the factors $z-v,z+v$ are coprime positive odd integers of product $B^p$, so the root in the split algebra is forced. In this case both prime divisors and (3) follow from the equality itself. The proportions of the smaller summands and the gcd of their exponents can change.

An even summand can occupy the isolated signed position in (1), with its odd prime factors unrestricted. If its odd prime divisors all have odd valuation in that term, it cannot supply the required prime from $U$. The same restriction on a largest even term uses $V$. In either position this forces a nonzero class, for which the earlier localization test still requires suitable divisors of the actual bases. The class identity and (1) hold at $p=3$, while the two-prime and integral descent conclusions above use $p\ge5$. An exponent 4 on $X$ or $H$ is allowed in (2)–(3). If the omitted exponent is 4, the reversed factor has negative norm, whereas the norm of a fourth power is nonnegative. Omitting the positive *largest* power leads instead to $\sqrt X+i\sqrt Y$ and its conjugate. Interchanging $X,Y$ gives $i(\sqrt X-i\sqrt Y)$. For odd $u$ the corresponding normalized classes in $\mathbb Q(\sqrt{-FG})$ differ by conjugation and a $u$-th power, since $i(\sqrt{G/F})^u$ is a $u$-th power there. Complex-conjugate trace quotients involve $\cos(u\theta)/\cos\theta$ or $\sin(u\theta)/\sin\theta$ and admit cancellation. The positive bounds in (1) do not transfer to this pair. If both summands are fourth powers, odd $A,B$ would give $v_2(H)=1$. In the remaining case $H$ is odd. For odd $u$ the coprime Gaussian factors $A^2\pm iB^2$ do give $u$-th powers, since $\mathbb Z[i]$ is Euclidean and every Gaussian unit is a $u$-th power. The trace cancellation remains.

**Dyadic index-one diagnostic.** Take $H=2^n$, with distinct odd $r,p$ both exceeding $\ell+1$ for every prime $\ell\mid AB$. Both exponents are at least five. If the class for $B^p$ vanished, (1) would require a prime $\ell_-\ge2p-1$ dividing $A$, independently of the impossibility of a prime $\ell_+$ in the dyadic target. The reversed argument requires a prime at least $2r-1$ in $B$ if the other class vanishes. Thus both actual classes must be nonzero. All tame unit tests at the primes of $AB$ vanish on the entire corresponding spaces, since the residue degrees are at most two and neither exponent divides $\ell^2-1$. Equation (2) requires a global root, and index one supplies no other pair of smaller coordinates. This comparison stops at simultaneous nonvanishing. [Index-one criterion](DyadicCoordinateIndex.md#index-one-and-other-right-bases)

## Can the three exact powers force one class to vanish?

There is an algebraic obstruction even with all three powers imposed simultaneously. Work over $k=\overline{\mathbb Q}(v,t)$ with two independent parameters. Put
\[
 x=v(t^2-1),\qquad y=2vt,\qquad z=v(t^2+1).
\]
Then $x^2+y^2=z^2$. For $m=\operatorname{lcm}(r,s,u)$ adjoin $m$-th roots of **all three** of $x,y,z$. In the resulting field $E$ their squares are exact powers with the prescribed exponents. As functions of $t$ over the constant field $\overline{\mathbb Q}(v)$ their finite zeros are disjoint. The integral roots therefore remain pairwise coprime on the normalized affine curve. One may choose positive algebraically independent real $v,t$ with $t>1$ and take positive roots in the distinguished embedding.

After division by the corresponding coordinate, the three factors are
\[
 f_r=(z+y)/x=(t+1)/(t-1),\qquad f_s=(z+x)/y=t,\qquad
 f_u=(x+iy)/z=(t+i)/(t-i).
\]
None becomes a $q$-th power in $E$ for its assigned reduced exponent $q$. For any odd prime divisor $q$ of $m$, the three classes are even linearly independent in $E^\times/E^{\times q}$. To prove this, a relation with exponents $a,b,c$ on $f_r,f_s,f_u$ would have to be a combination of $x,y,z$ modulo $q$-th powers in $k$. This is Kummer theory over a field containing $\mu_m$. Over the field obtained by adjoining the $q$-th roots of $x,y,z$, the remaining extension to $E$ has degree dividing $(m/q)^3$, coprime to $q$. This also holds for $q=4$ when $4\mid m$. Let $i_1,i_2,i_3$ be the three coefficients on $x,y,z$. Taking valuations in $k$ gives
\[
 \begin{array}{c|cccccc}
 \text{divisor}&v=0&t=0&t=1&t=-1&t=i&t=-i\\ \hline
 \text{equality modulo }q&i_1+i_2+i_3=0&i_2=b&i_1=-a&i_1=a&i_3=-c&i_3=c .
 \end{array}
\]
Hence $2a=2c=0$ and $a+b+c=0$. For odd $q$ this forces all three coefficients to vanish. For $q=4$ it precludes a nonzero relation supported on a single class. At every place of the $t$-curve where an $f_j$ has a zero or pole, one of $x,y,z$ has valuation $1$ or $-1$ before adjoining the roots, including $y$ at infinity. The resulting valuations of each $f_j$ are multiples of $m$. This verifies compatibility even with the power-ideal condition on this curve. The constant field and its valuations differ from integer arithmetic. The construction rules out a forced radical from the three power identities alone and gives no integer counterexample. [Kummer theory](https://kskedlaya.org/cft/root-1-2.html)

## Descent on the conic of the three square classes

Write the actual terms as $F x_0^2+G y_0^2=K z_0^2=H$, with positive coordinates and squarefree, pairwise coprime $F,G,K$. Among primitive positive sums in these ordered square classes, **every sum of least height has a term with a prime of multiplicity one or two**. A putative Beal counterexample always gives such a sum of height $H'<H^{71/105}$. This holds for every placement of the even term, repeated exponents, and fourth powers.

**The height of the smaller sum.** The input determines the roots $G y_0/z_0\bmod F$, $F x_0/z_0\bmod G$ and $F x_0/y_0\bmod K$. Primitivity makes every denominator a unit in its respective modulus. Their squares are $GK,FK,-FG$, respectively. Cochrane–Mitchell's refinement of Holzer's theorem, applied to exactly these roots $\lambda_F,\lambda_G,\lambda_K$, gives a nonzero integral conic point satisfying
\[
\begin{gathered}
 G y\equiv\lambda_F z\pmod F,\qquad F x\equiv\lambda_G z\pmod G,\qquad
 F x\equiv\lambda_K y\pmod K,\\
 |x|\le\sqrt{GK},\qquad |y|\le\sqrt{FK},\qquad |z|\le\sqrt{FG}.
\end{gathered}
\]
Divide the coordinates by their common gcd and take absolute values. This preserves the conic and its bounds. The resulting terms are pairwise coprime. A prime common to two terms divides all three. Away from $FGK$ it would divide all coordinates. At a prime of one coefficient the other terms would both be divisible by its square, forcing it into the remaining coordinate too. The root congruences above apply before normalization. [Cochrane–Mitchell, theorem and equations (2), (4)](https://www.math.ksu.edu/~cochrane/research/legendre.pdf#page=2)

The right coordinate is nonzero. Vanishing of a left coordinate forces the other left coefficient and $K$ both to be 1 by squarefreeness. Outside those cases the resulting triple is positive, with $H'=Kz^2\le FGK\le\operatorname{rad}(ABC)<H^{71/105}$. A positive additive triple can have a term equal to 1. [Radical and height bounds](FullConjecture.md#a-height-estimate-that-would-suffice)

In the boundary cases write the conic as $M v^2+w^2=t^2$. For $M>1$ the Holzer bound $t^2\le M$ permits only a zero coordinate. A positive primitive choice $(v,w,t)$ is $(1,(M-1)/2,(M+1)/2)$ for odd $M>1$, and $(2,M-1,M+1)$ for even $M$. Each prime of $M$ must divide the original $v_0$, since otherwise it occurs just once in the original power. Thus $M^3\le Mv_0^2<H$. The constructed height is at most $(M+1)^2<(H^{1/3}+1)^2<H^{71/105}$, using the established $H\ge2^{80}$, so $(1+H^{-1/3})^2\le(9/8)^2<H^{1/105}$. For $F=G=K=1$ take $(3,4,5)$ of height 25.

**Why every point at the guaranteed height fails.** Put $M=\max(F,G,K)>1$. Pairwise coprimality gives $FGK<M^3$. At *every* positive conic point of height $H'<M^3$, the coordinate $w$ at $M$ satisfies $0<w<M$. Some prime of the squarefree $M$ is missing from $w$ and occurs exactly once in $Mw^2$. This excludes every positive point in the Holzer box, even allowing the target exponents to change. In the boundary construction $(M+1)^2<M^3$ for $M\ge3$. For $M=2$ every positive point of height at most 9 has right term 4 or 9, each with a prime of multiplicity two. For the all-square conic the only squares through 25 that are powers of exponent at least three are 1 and 16, and no two of these sum to another. This proves the least-height assertion in every case.

For squarefree $S$ and odd $k\ge3$, the term $S w^2$ is a $k$th power precisely when $w=S^{(k-1)/2}v^k$ for an integer $v>0$. Its positive $k$th root must have squarefree part $S$ and hence be $S v^2$. In $w$ the valuations at primes of $S$ must be $(k-1)/2\bmod k$ and all other valuations must be multiples of $k$. For $k=4$ the conditions are $S=1$ and $w=v^2$. Thus every three-power point has $H'\ge\max(F^3+G^3,K^3)$. Keeping the full original valuations of $z_0$ forces $z_0\mid z$ and $H'\ge H$. If the original $C$ is squarefree and $u$ odd, even keeping just its square class and its exponent forces $H'\ge C^u=H$. For $u=3$ this last bound persists after changing all three exponents and permuting the classes, since the term of class $C$ is always at least $C^3$.

**What finite congruences can preserve.** For every positive primitive input point $P=(x_0,y_0,z_0)$ on this conic and every modulus $m\ge1$, there are infinitely many positive primitive conic points congruent to $P$ coordinate by coordinate modulo $m$, with a distinct new prime of multiplicity exactly two in *each* term. The new primes can avoid any finite set, including all divisors of the input terms.

Set $D=FG$ and $J=4FGK z_0^3$. With $V=mJ$, take $U\equiv1\bmod V$ and use the coordinates
\[
\bigl(x_0(U^2-DV^2)-2G y_0UV,\quad
      y_0(U^2-DV^2)+2F x_0UV,\quad z_0(U^2+DV^2)\bigr).
\]
Substitution gives the same conic. The coefficient matrix on $(U^2,UV,V^2)$ has determinant $J$. Off $J$ a common coordinate prime would divide both $U,V$. At primes of $J$ the coordinates reduce to $P$, and they also equal $P$ modulo $m$. Thus the terms are primitive. They come from positive coordinates for all sufficiently large positive $U$.

The three quadratics in $U$ have discriminants $(2Vz_0)^2$ times $GK,FK,-FG$, respectively. For each of these three nonzero integers $b$, choose a different odd prime $\ell$ away from $mJFGK x_0y_0z_0$ and the excluded primes, at which $b$ is a square. Indeed, for large $n$ divisible by every prime to be avoided, any prime of $|bn^2-1|>1$ works. The corresponding quadratic has a simple root modulo $\ell$. All but one of its lifts modulo $\ell^2$ give valuation exactly one in the coordinate. Combine one such lift for each quadratic with $U\equiv1\bmod V$ by the Chinese remainder theorem. The resulting points have unbounded heights and the asserted multiplicities.

The modulus may encode every old prime to any prescribed finite depth. These points demonstrate that such data alone do not enforce the power conditions at new primes. They make no claim about existence in the bounded interval $\max(F^3+G^3,K^3)\le H'<H$. Producing a primitive point with all three required coordinate shapes in that interval is the missing descent step. The height and congruence arguments here are written proofs. Lean checks the coefficient divisibility, its cube-height consequence, the parametrization identity and its determinant. [Lean certificates](../lean/ThreePowers.lean)

## Rational changes of parameter

Take $t=X/H$, with marked multiplicities $n_P=r,s,u$ at $0,1,\infty$ respectively and $n_P=1$ elsewhere. Suppose a nonconstant $f\in\overline{\mathbb Q}(t)$ transfers the three guaranteed multiplicities to target orders $m_1,m_2,m_3$, each independently 4 or an odd prime. Precisely, at every $P$ over target cusp $i$ assume $m_i\mid e_P n_P$, where $e_P$ is its ramification index. This allows the target and $f$ to depend on the source signature. [Earlier fixed-target comparison](FullConjecture.md#how-far-the-existing-covers-reach)

Let $d=\deg f$ and $N$ be the total number of distinct points in the three fibres. Riemann–Hurwitz gives $N\ge d+2$, since ramification in the fibres is $3d-N\le2d-2$. Call a preimage exceptional when $m_i\nmid e_P$. Every other preimage contributes at least one to $\sum_P e_P/m_i=d\sum_i1/m_i\le d$. Each exceptional point contributes a positive amount, so its deficit from one is strictly less than one. A total deficit at least two needs at least three exceptional points. All are marked, and a marked point can be exceptional only if its order shares a prime with its target order. Among reduced exponents this means the two orders are equal. **Every source order must occur in the target.** [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)

Also $e_P/m_i\ge1/n_P$. Summing over the three fibres gives
\[
 d\sum_i1/m_i\ \ge\ N-3+\sum_{j=1}^3 1/n_j ,
 \qquad d\left(1-\sum_i1/m_i\right)\le1-\sum_j1/n_j .                    \tag{4}
\]
Degree two is impossible because then every preimage has $e_P\le2<m_i$. There would be at least four exceptional points.

For a mixed source choose two distinct orders occurring on both sides and write $x,y$ for their reciprocals. Let $z,v$ denote the remaining source and target reciprocals. The matching result gives $z\in\{x,y,v\}$. The target has positive $1-x-y-v$ since it has two distinct orders at least three. If $d\ge3$, (4) gives $2(1-x-y-v)<1-x-y-z$. For $z=v$ this contradicts positivity. For $z=x$ it implies $1<y+2v\le1$, and $z=y$ gives the same contradiction with $x$ in place of $y$. Thus $d=1$. The three distinct preimages are precisely the marks, and the orders match individually, including repeated exponents and 4. If a proposed target uses composite exponents above two, passing to any reduced divisor of each gives the same degree bound.

The resulting transformations are generated by $t\mapsto1/t$ and $t\mapsto1-t$. On a reduced $a/b$ they permute the absolute values of $a,b,b-a$ without changing their common divisor. Hence the integer height $\max(|a|,|b|,|b-a|)$ equals the original $H$ in every ordering. Clearing a negative sign using an odd exponent still recovers the same positive height. A negative fourth power cannot be absorbed by negating its base.

**Remaining arithmetic step.** A least counterexample with mixed exponents can survive with nonzero real classes, or with a root for which (3) fails to be a new three-power equation. No change of rational parameter based only on the three multiplicities bypasses either alternative.

An arithmetic lift to a positive-genus cover has a different constraint. For pairwise distinct reduced exponents, consider any nontrivial connected geometric Galois cover branched only at $0,1,\infty$ with inertia orders dividing $r,s,u$. Its group is generated by three inertia elements of product one. In an abelian quotient the image of the first has order dividing both $r$ and $su$, so it is trivial. The same holds for the other two. Thus the geometric group is perfect and has a nonabelian simple quotient. In that quotient each inertia image is nonidentity, since killing one leaves two inverse elements of coprime orders. By Lagrange's theorem the simple quotient has order divisible by $rsu$ for three odd primes, and by $2ab$ for exponents $4,a,b$ with $a,b$ odd primes. The arithmetic specialization at a solution can have a smaller group. Darmon–Granville give points above an actual primitive equality over number fields of bounded degree and ramification for each fixed hyperbolic signature. A constraint on those specialized points or a sufficiently strong height bound across varying signatures remains open. [Darmon–Granville, §3, Proposition 3.2 and Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=14)

The quadratic integer, Kummer and geometric arguments are written proofs. Lean checks the reversal, signed size inequality, smaller-height identities, generic conic and valuation equations, exceptional-point count, mixed-degree inequality and permutation invariance. [Lean proofs](../lean/ThreePowers.lean)
