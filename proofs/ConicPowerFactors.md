# Two exponents on the conic of the three square classes

Let $M_1+M_2=M_3=H$ be a primitive positive equality in three nonunit powers. Write $M_i=d_i x_i^2$ with $x_i>0$ and $d_i$ positive squarefree, and set $D=d_1d_2d_3$. The $d_i$ are pairwise coprime. The question is whether two distinct terms always admit reduced labels at most a computable $M(D)$. The radical estimate below extends the previous $H\le\operatorname{rad}(XYH)^3$ range. A separate height bound uses one additional prime-support condition at every height, including $D=1$ and both signs in each chart. [Standing question](../research/results/support.md#two-exponents-from-the-squarefree-part-of-the-product) · [Earlier radical range](OddMultiplicityHeight.md#explicit-subranges)

Put $(A_1,A_2,A_3)=(d_1,d_2,-d_3)$. For $\{i,j,k\}=\{1,2,3\}$ fix a square root $\lambda^2=-A_j A_k$ and form the two algebraic integers
\[
   h_{i,\pm}=A_j x_j\pm\lambda x_k,\qquad t_{i,\pm}=x_i/h_{i,\pm}
       \quad\text{in }K_i=\mathbb Q(\lambda).
\]
They come from the two points of the conic with $i$th coordinate zero. If $\lambda$ is rational, evaluate both signs in $\mathbb Q$. Exchanging $j,k$ multiplies the tangent values by $\pm\lambda/A_j$ and may swap the signs, so the two supports outside $2D$ are intrinsic. Reversing all three equation signs also exchanges charts up to an overall sign.

**Theorem.** Given $D$ and an integer $B\ge1$, there is a computable $F(D,B)$ bounding $H$ if, for even one of these six values of $t$, every rational prime below a denominator prime away from $2D$ is at most $B$. In particular this holds if one whole term has no prime above $B$ outside $2D$. When $H=z^2$ and a summand is $y^2$, it suffices that either $z+y$ or $z-y$ has this support property. Taking $B=1$ gives a cutoff depending only on $D$ in that case, including whenever $H-y^2$ has at most one distinct prime outside $2D$, of unrestricted size and multiplicity. In a sequence with $D$ fixed and $H\to\infty$, **each** term must acquire arbitrarily large primes of even multiplicity, and the largest denominator prime of **each** chart tends to infinity. [Height theorem record](../research/results/covers.md#height-from-one-conic-denominator-at-fixed-squarefree-product)

## The radical range for two bounded labels

Let $R=\operatorname{rad}(XYH)$. For an odd prime whole label $p_i$ set $n_i=p_i$, and for a fourth power set $n_i=2$, $d_i=1$. In either case $M_i=(d_i u_i^2)^{n_i}$ for a positive integer $u_i$. Sort the three indices as $a\le b\le c$ and fix an integer lower bound $2\le a_0\le a$. One can always take $a_0=2$, or $a_0=3$ in an all-odd presentation. Since both summands are smaller than $H$,
\[
 R^2\le D^2(u_1u_2u_3)^2=D\prod M_i^{1/n_i}
   <D H^{1/a+1/b+1/c}\le D H^{1/a_0+2/b}.
\]
Fix a positive rational $K<2a_0$ and suppose $H\le R^K$. Put $\delta=2/K-1/a_0$. If $b\ge4/\delta$, then $H^{\delta/2}\le H^{\delta-2/b}<D$. This proves the strict alternative
\[
                  b<4/\delta\quad\text{or}\quad H<D^{2/\delta}.
\]
In the first case the labels on the two smallest root indices are at most $\max(4,\lceil4/\delta\rceil-1)$, including the conversion $2\mapsto4$. In the second case every label is at most $\log_2 H$. Thus the maximum of $4$, $\lceil4/\delta\rceil-1$ and $\lceil2/\delta\rceil\lceil\log_2 D\rceil$ is one computable bound for two labels. At $K=7/2$, $a_0=2$, one has $\delta=1/14$ and **either $b<56$ or $H<D^{28}$**. Equality in the index threshold belongs to the strict height bound. The same scope for a fixed real $K<2a_0$ follows by a rational majorant strictly below $2a_0$. [Earlier radical inequality](OddMultiplicityHeight.md#the-three-squarefree-parts) · [Radical range record](../research/results/covers.md#two-bounded-labels-below-the-square-class-radical-threshold)

For fixed $D,K,a_0$ there are only finitely many heights in this range. Take the finitely many coefficient allocations and bounded pairs of indices $n_i,n_j$. For the third slot $k$ retain its square class. The signed equation is
\[
 \sigma_i d_i^{n_i}u_i^{2n_i}+\sigma_j d_j^{n_j}u_j^{2n_j}+\sigma_k d_k x_k^2=0,
 \qquad (\sigma_1,\sigma_2,\sigma_3)=(1,1,-1).
\]
The three coordinates divide their respective original terms and are pairwise coprime, including when one equals one. The inverse-exponent sum is at most $1/4+1/6+1/2=11/12$ since at most one whole term is a fourth power. Darmon–Granville gives finiteness, which can be ineffective in the bounded-label alternative. In particular the range is every $0<K<4$ for all allocations and every $0<K<6$ for an all-odd presentation. If at least two terms are squares and one is a fourth power, the preceding reduction already supplies labels $4,3$ at every height. Thus $K<6$ also suffices whenever at least two terms are squares. Along any unbounded-height sequence at fixed $D$, $\liminf\log H/\log R\ge4$, and it is at least six in the all-odd range. [Proper fixed equations](OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) · [Fourth power and second square](FourthPowerAndSquare.md#the-even-cube-and-the-two-remaining-heights)

## The six linear factors at one primitive parameter

Use any one ordered allocation $(F,G,C)=(d_1,d_2,d_3)$. Choose a primitive conic point $P=(x_0,y_0,z_0)$ with $z_0>0$ using the coefficients alone. For instance search the Holzer box $|x_0|\le\sqrt{GC}$, $|y_0|\le\sqrt{FC}$, $z_0\le\sqrt{FG}$ and take the first nonzero point in a fixed ordering, then divide out its content. A soluble allocation always has such a point, and an axis point works. For coprime signed $r,s$, define
\[
\begin{aligned}
 Q_1&=x_0(r^2-FG s^2)-2G y_0rs,\\
 Q_2&=y_0(r^2-FG s^2)+2F x_0rs,\\
 Q_3&=z_0(r^2+FG s^2).
\end{aligned}
\]
The matrix on $(r^2,rs,s^2)$ has determinant $J=4D z_0^3$. It takes the Veronese conic isomorphically to $FQ_1^2+GQ_2^2=CQ_3^2$. Its adjugate gives $g=\gcd(Q_1,Q_2,Q_3)\mid J$, including at $rs=0$. Thus the full primitive coordinates are $x_i=|Q_i|/g$. Conversely a positive primitive input is obtained from its positive projective coordinates, so signs can be retained consistently in all three forms. Discard any zero term. The normalized terms are pairwise coprime. A common prime away from $D$ would divide all coordinates, and at a prime of one squarefree coefficient divisibility of the other two coordinates forces that of the third. [Cochrane–Mitchell, p. 1](https://www.math.ksu.edu/~cochrane/research/legendre.pdf) · [Parametrization and determinant](LeastHeightDescent.md#descent-on-the-conic-of-the-three-square-classes)

The discriminants of the three homogeneous quadratics are $(2z_0)^2GC,(2z_0)^2FC,-(2z_0)^2FG$. They give **six distinct linear factors** in the compositum of the $K_i$, of degree at most eight. Each pair is simple, and a common zero of different coordinates would be a point with only one nonzero coordinate on the diagonal conic. This includes a linear factor at infinity. The field $K_i$ is rational exactly when $d_j=d_k=1$ and the signs are opposite, by squarefreeness and coprimality. With $D=1$ there are two rational pairs and one Gaussian pair. The earlier all-square descent already excludes $D=1$ at minimum height. [All-square descent](SquareProductDescent.md#the-split-descent)

Write $Q_i=c_i L_{i,+}L_{i,-}$ with fixed integral linear forms in the splitting field. Take a computable finite set of places $S_1$ containing the infinite places, those over $2DJ$, the supports of all $c_i$ and of all determinants of two distinct lines. At a place outside $S_1$, at most one line vanishes modulo that place, since $(r,s)$ is unimodular. If the whole label is an odd prime $p_i$, put $n_i=p_i$, so $x_i=d_i^{(p_i-1)/2}u_i^{p_i}$ for some positive integer $u_i$. For a fourth power $d_i=1$, $n_i=2$, $x_i=u_i^2$. In particular at every finite place the **sum** of the two line valuations is exactly
\[
    v(g/c_i)+
    \begin{cases}
     \frac{p_i-1}{2}v(d_i)+p_i v(u_i),&\text{odd label},\\
     2v(u_i),&\text{fourth power}.
    \end{cases}
\]
This keeps the original restrictions at the exceptional primes, including primes equal to a label. Away from $S_1$ each individual factor ideal is an $n_i$th power. Its ideal root defines an $n_i$-torsion class in the localized class group. Enlarge $S_1$ once by primes generating the class group, computable for this fixed field, to obtain $L_{i,\pm}(r,s)=\epsilon_{i,\pm} z_{i,\pm}^{n_i}$ with $S_1$-units $\epsilon_{i,\pm}$ and $S_1$-integers $z_{i,\pm}$. The unit group has fixed generators. In its free part, reduction modulo $n_i$ leaves exponents between $0$ and $n_i-1$.

Determinants now express each of the other four powered lines as a fixed linear combination of the two from pair $i$. For instance, one gets a signed mixed equation of exponents $(n_i,n_i,n_j)$ over the splitting field, with the unit multipliers above. All such equations use the same $(r,s)$ and the same six values. The two copies of $n_i$ come from splitting **one** whole coordinate. Conjugation and the same-parameter relations link the unit multipliers across the equations. The other label $n_j$ belongs to a different term. Making a line the affine denominator divides all the other line values by that same element. Its moving primes enter the coefficients unless its appropriate power or unit class has also been controlled. In the earlier imaginary-quadratic principal descent a primitive divisor on either complementary Lehmer factor can also occur to a multiple of the companion's label. Its existence does not resolve this mixed equation. [Quadratic descent and first valuations](ComplementaryLehmerPowers.md#what-first-valuations-leave-open)

## The exact reduced denominators

Fix $i,j,k$ and abbreviate $h_\pm=h_{i,\pm}$. The conic gives the three identities
\[
 h_+h_-=-A_i A_j x_i^2,\qquad h_++h_-=2A_j x_j,\qquad h_+-h_-=2\lambda x_k.
\]
All $h_\pm$ are nonzero. Let $\ell\nmid2D$ divide $x_i$. The other coordinates are units at $\ell$. In the quadratic case $\lambda^2$ is a nonzero square modulo $\ell$, by the conic, so $\ell$ splits with two degree-one places and ramification index one. At either place the two valuations of $h_\pm$ are $0$ and $2v_\ell(x_i)$, since their sum is a unit. Conjugation interchanges them. Therefore each individual $t_{i,\pm}$ has a pole of exact order $v_\ell(x_i)$ at one place over $\ell$, and none at the other. If $\ell\nmid 2D x_i$, the norm identity makes both $h_\pm$ units. In particular the absolute norm of the reduced denominator ideal of **either** chart away from $2D$ equals the full part of $x_i$ prime to $2D$.

In the rational case the same valuations $0,2v_\ell(x_i)$ occur on the two rational signs. Their denominator prime powers partition the part of $x_i$ prime to $2D$. A rational change of sign can now omit a prime entirely. In particular when $H=z^2$ and a summand is $y^2$, the charts use $y+z,y-z$, whose gcd divides two by primitivity. If $H-y^2$ has at most one prime outside $2D$, one of the two denominators is supported over $2D$ alone. All statements about support here invert every prime of $2D$, with no restriction on its valuation. [Formal identities](../lean/ConicPowerFactors.lean)

## Effective height in a chart with bounded denominator primes

Let $t=x_i/h_+$ and $K=K_i$, choosing the sign of $\lambda$ to give the required chart. Let $S$ contain the archimedean places and all places over primes dividing $2D$ or at most $B$. By the exact valuations, the extra hypothesis makes $h_+$ an $S$-unit and $t$ an $S$-integer. The same pair of identities gives
\[
 1-A_iA_jt^2=2A_jx_j/h_+,\qquad 1+A_iA_jt^2=2\lambda x_k/h_+ . \tag{1}
\]
At least one of $j,k$ has an odd prime label $p$, since two whole fourth powers are excluded. Choose that companion, say $l$. Its side of (1) is a polynomial $f(t)=\beta u_l^p$ of degree two with two simple roots. Here $\beta$ is the corresponding constant $2A_j$ or $2\lambda$, times $d_l^{(p-1)/2}/h_+$. In all cases $\beta\in\mathcal O_{K,S}^{\times}$ and $N_S(\beta)=1$. This uses a genuine companion power on the original equality. If one directly assumes such a companion and the three square classes, the height argument already applies. [Two-fourth-power exclusion](OddMultiplicityHeight.md#the-three-squarefree-parts)

If $u_l$ is a nonunit in $\mathcal O_{K,S}$, Theorem 2.2 of Bérczes et al. gives $p\le 2C\log C$ with their explicit constant for $(K,S,f,N_S(\beta)=1)$. For these finitely many exponents Theorem 2.1(ii), equation (2.9), bounds the logarithmic height of $t$ because the two reduced root multiplicities are both $p\ge3$. If $u_l$ is an $S$-unit (including $1$), use $f(t)=\beta'1^3$ with $\beta'=f(t)$ an $S$-unit. Theorem 2.1(ii) gives the same kind of bound directly at exponent three. Its dependence on the multiplier is only through its $S$-norm. [Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, Forum Math. 37 (2025)](https://doi.org/10.1515/forum-2023-0381) · [Theorems 2.1(ii), 2.2](https://arxiv.org/pdf/2310.09704#page=4)

To compute $F(D,B)$, run these formulas over the finitely many allocations of the primes of $D$, height slots, companions and signs. Explicitly the polynomial has degree and root count two, $H(f)=H(f^*)\le D$, $[K:\mathbb Q]\le2$ and $|D_K|\le4D$. If $S_0$ is the rational set of finite primes used above, then $|S|\le2+2|S_0|$, $P_S\le(\max S_0)^2$ and $Q_S\le\prod_{q\in S_0}q^2$. These suffice in both explicit bounds. Enumerate elements of the fixed fields up to the resulting bounded height, for instance by the coefficient bound on their primitive minimal polynomials of degree at most two. Each $t$ recovers the projective triple in the order $i,j,k$ as
\[
       [\,2 A_j\lambda t:\lambda(1-A_i A_j t^2):A_j(1+A_i A_j t^2)\,].
\]
Keep nonzero-coordinate triples proportional to a rational vector and normalize to the primitive integer vector up to sign. The maximum of the resulting $d_i x_i^2$ (or one on an empty list) bounds $H$. This recovery prevents a common rescaling from changing the height. Every possible original label is then at most $\log_2 H$. One whole base whose prime divisors outside $2D$ are at most $B$ suffices in every placement. Consequently if $H\to\infty$ at fixed $D$, the maximum prime outside $2D$ below a pole of each chart must tend to infinity. Such primes on the original terms have even multiplicity.

## Which exponents the linear relations transfer

There is a precise obstruction even if all six unit multipliers are trivial. Work over algebraically closed constants $k$ of characteristic zero and two independent variables $r,s$. Adjoin $n_i$th roots of **each** of $L_{i,+},L_{i,-}$ to $k(r,s)$, for all three indices at once. In this field the conic identity and all three original whole-power identities hold, even with any fixed nonzero normalization $g$. On the parameter plane with its origin removed the three coordinate zero sets are disjoint, and remain disjoint after pullback. For any two nonproportional homogeneous linear forms $M,N$ in $r,s$ and any prime $p$,
\[
 M/N\text{ is a }p\text{th power}
 \quad\Longleftrightarrow\quad
 M,N\text{ are both marked lines, up to constants, with }p\mid n_i
 \text{ at each line}.
\]
Indeed the valuation along an unmarked line has ramification index one because all six radicands are units there and the residue characteristic is zero. Along a marked line of index $n_i$, the other five root extensions are unramified and a root of the line itself is Eisenstein, so the index is exactly $n_i$. Applying these valuations to the simple zero and pole of $M/N$ gives necessity. The adjoined roots give sufficiency. This extends the earlier calculation on roots of the three coordinate **products** to the more permissive field with individual factor roots. [Ratio criterion record](../research/results/covers.md#power-ratios-of-lines-on-the-six-factor-conic-cover) · [Earlier Kummer control](LeastHeightDescent.md#can-the-three-exact-powers-force-one-class-to-vanish)

Thus when $p$ divides only one root index there are just two lines of that index. Even allowing a common projective scaling, three distinct lines in a linear relation cannot all be forced $p$th powers by these identities. If two indices share $p$, there are already four such lines in the geometric calculation. At integer points the fixed-field relations still carry their unit multipliers and require integral roots. The geometric calculation tests a formula from the six linear factors. An arithmetic theorem about special rational parameters or the mixed $(n_i,n_i,n_j)$ equations could go further.

For any soluble allocation, primitive rational conic points can have poles on all six charts outside any prescribed finite set. A fixed unimodular parameter change puts infinity away from all six lines. For each line choose a distinct sufficiently large prime splitting completely in the splitting field and avoiding all fixed contents, determinants and leading coefficients. On $(r,s)=(r,1)$ impose a simple root for the corresponding line, to valuation exactly one, by the Chinese remainder theorem. In a nonsplit pair both charts have a pole above an acquired prime. In a rational pair the two tangent expressions $A_jQ_j\pm\lambda Q_k$ pull back to constant multiples of the **squares** of the corresponding lines. Their product is $-A_i A_j Q_i^2$ and they have no common zero. Absolute coordinates may exchange the signs, and primitive normalization preserves the six poles. These fixed-$D$ controls have a prime of multiplicity two on each term, so all three whole powers fail. [Conic congruence construction](LeastHeightDescent.md#descent-on-the-conic-of-the-three-square-classes)

At fixed $D=2$ one genuine label can already be arbitrarily large. For every odd prime $p$ put $4k=(8u^2)^p$ with $u>0$. Then $(k-1)^2+4k=(k+1)^2$ is primitive because $k=2^{3p-2}u^{2p}$ is even. The squarefree part of $4k$ is two. The two split tangent magnitudes are $2$ and $2k$, so one chart in fact has no denominator prime outside two. One can certify failure of **both** companion powers even while prescribing an arbitrary divisor $M$ of $u$. Choose a prime $h\nmid2p$ (take three unless $p=3$, then five), and set $u=2^t M^h$ where $3p-2+2pt\equiv0\bmod h$, $t\ge0$. Now $k>9$ is an $h$th power. By Mihăilescu neither $k-1$ nor $k+1$ is a proper power, so each odd term has maximal exponent two. This control satisfies the exact addition, square classes and one unbounded label. The missing genuine companion is precisely the one needed to use (1). [Mihăilescu's theorem](https://doi.org/10.1515/crll.2004.048)

One can also retain **two genuine whole powers** while allowing $D$ to vary. Fix arbitrary odd primes $m,n$ and a bound $B$. Choose distinct primes $q_+,q_-,q_0,q_Y,q_H>B$ away from $2mn$. Choose $y>1$ divisible by $q_Y$ and congruent to one modulo $q_+^3q_-^3q_0^2q_H$. Take $z$ divisible by $q_H$, congruent to one modulo $\operatorname{rad}(y)$, and congruent to $-1+q_+^2,\ 1+q_-^2,\ 1+q_0$ modulo $q_+^3,\ q_-^3,\ q_0^2$ respectively. The moduli for $z$ are coprime, and $z^m>y^n$ is possible. In $X+Y=H$ put $H=z^{2m},\ Y=y^{2n}$. The two coprime powers are nonunits. By the binomial expansion $q_+^2\parallel z^m+y^n$, $q_-^2\parallel z^m-y^n$ and $q_0\parallel X$. Thus $D=d_X>1$. Both rational charts at $X$ have a good denominator prime above $B$, and $q_Y,q_H$ give such primes in both signs of the two nonsplit pairs. The term $X$ has a prime of multiplicity one and fails the third power. This shows why retaining just the two square powers gives no absolute prime-support cutoff. It does not decide the bound in terms of $D$ on three-power points.

For the general question it would suffice to bound the denominator prime supports of one chart in terms of $D$ on the genuine integer equalities. In a nonsplit pair this costs the entire outside prime support of its term. In a split pair both signs may have moving primes. The simultaneous factor equations give no such bound here. Two bounded labels at fixed $D$ would still give the fixed hyperbolic signatures and qualitative finiteness by Darmon–Granville. Their theorem supplies no cutoff for two varying labels. [Standing record](../research/results/support.md#two-exponents-from-the-squarefree-part-of-the-product) · [Fixed-exponent implication](OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)
