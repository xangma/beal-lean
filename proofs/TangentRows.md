# Three auxiliary rows on the tangent plane

[Record](../research/results/lattices.md#three-auxiliary-rows-on-the-tangent-plane) · [Reduced spaces](../proofs/AuxiliaryDivisibility.md#universal-degree-cost) · [Single evaluation](../proofs/AuxiliaryDivisibility.md#conditions-imposed-only-at-the-point) · [Earlier product comparison](../Results.md#why-the-derivative-product-does-not-bound-the-height) · [Replay](../scripts/verify_tangent_rows.py)

Let $P=(A,B,C)$ come from a hypothetical least-height primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ with nonunit roots and independent reduced labels 4 or odd primes. No minimality is used. Put
$$
 G=a^r+b^s-c^u,\quad T=XYH,\quad p=(A^{r-1},B^{s-1},C^{u-1}),\quad J=p_1p_2p_3=T/(ABC),
$$
$$
 l=(r,s,-u),\quad h=\gcd(r,s,u),\quad n=\nabla G(P)=(p_i l_i)_i,\quad g=\gcd_i n_i .
$$
Take a basis $v,w$ of the full integer kernel of $n$. Orient it so $v\times w=n/g$, possible since a vector pairing to one with $n/g$ completes that basis unimodularly. Reversal only changes determinant sign.

For any real $d\ge1$ use the $m$ monomials $a^i b^j c^k$ of $i/r+j/s+k/u\le d$ and $0\le k<u$, including 1. As in the [degree calculation](../research/results/polynomials.md#degree-cost-of-three-coordinate-divisibilities), monic division preserves the filtered space. For an integer coefficient vector with polynomial $F$, **impose**
$$
 T\mid F(P),\qquad p_i\mid \partial_i F(P)\quad(1\le i\le3).
$$
Adding $GQ$ leaves the value fixed and adds $Q(P)n$ to the gradient. Thus the residues and the actual row $\Phi(F)=(F(P),D_vF(P),D_wF(P))$ descend modulo $G$. The three unconstrained partials themselves depend on the representative.

## Exact image and two kernels

Set $Z=(a,b,c)$, $L_i=p_i(Z_i-P_i)$. Every permitted value and triple of partials occurs via $tT+\sum y_i L_i$ for arbitrary integers $t,y_i$. For each reduced monomial $M$ of ordinary degree at least two, set
$$
 B_M=M-M(P)-\sum_i\partial_i M(P)(Z_i-P_i).
$$
These $m-4$ polynomials freely generate the kernel of the full value and partials by triangular elimination. Together with $T,L_1,L_2,L_3$ they form a basis of the constrained lattice $\Lambda$, of index $TJ$. No prime restriction entered.

Write $b_i=p_i(v_i,w_i)$ and $\Gamma=\sum\mathbb Z b_i$. Then
$$
 \Phi(\Lambda)=T\mathbb Z\oplus\Gamma,\qquad
 (\det(b_2,b_3),\det(b_3,b_1),\det(b_1,b_2))=J l/g.
$$
In particular $\Gamma$ has index $D=Jh/g$ by the gcd of its maximal minors. Its first Smith factor is one. At every prime at least two $p_i$ are units by primitivity, and those two rows of $(v,w)$ cannot both vanish modulo the prime since its columns have rank two there. As $h\mid g$ and $D$ is integral, $D\mid J\mid T$. The row image has Smith factors $1,D,T$ and the sharp determinant spacing is
$$
 \boxed{TD=\frac{T^2 h}{ABCg}} .
$$
In particular at any prime $q$, the derivative index has depth $\sum_i v_q(p_i)+\min_i v_q(l_i)-\min_i(v_q(p_i)+v_q(l_i))$. This includes primes on the labels and all coincidences with the roots. A basis change in the tangent lattice acts unimodularly.

The full **zero-row kernel in $\Lambda$**, denoted $K$, adds just $\sum_i(l_i/h)L_i$ to the $B_M$ basis. Indeed $(p_i y_i)$ must be parallel to $n$, so $y$ is an integer multiple of $l/h$. Without the congruences the extra kernel generator would be $(n/g)\cdot(Z-P)$, giving index $g/h$ between the kernels. The rank-$m-1$ lattice $\Lambda_0$ with first entry zero instead adds all three $L_i$ to the $B_M$. Thus $\Lambda_0/K$ maps onto $\Gamma$ and $\Lambda/\Lambda_0$ onto $T\mathbb Z$.

## Sharp coefficient comparison

Use $\|F\|=\sum |F_M|M(P)$. After dividing each monomial row by its actual value, its last two entries are
$$
 t_M=i(v_1,w_1)/A+j(v_2,w_2)/B+k(v_3,w_3)/C.
$$
Put $e=r(v_1,w_1)/A$, $f=s(v_2,w_2)/B$. The tangent equations give $u(v_3,w_3)/C=(Xe+Yf)/H$. Consequently
$$
 t_M=(i/r+kX/(uH))e+(j/s+kY/(uH))f,\quad
 |\det(e,f)|=C_0=rsuH/(ABCg).
$$
The convex hull $Q$ of the $t_M$ lies in the triangle $d\operatorname{conv}(0,e,f)$. For three rows of norms $b,c,z$ the best uniform multiplicative coefficient bound is
$$
 |\det\Phi|\le bcz\max_{I,J',K'} |\det(t_{J'}-t_I,t_{K'}-t_I)|
 \le bcz\,d^2 C_0 .
$$
Here the determinant stacks the three rows. Multilinearity reduces the first bound to individual monomials, and the second to triangle vertices. Multiplying maximizing monomials by integers clearing every congruence proves sharpness of the finite maximum even on $\Lambda$. The triangle constant is attained whenever $dr,ds$ are integers, in particular at every integer budget.

If two values vanish, their normalized derivative vectors lie in $W=(Q-Q)/2$ by equal positive and negative masses, allowing zero vectors. Conversely the differences of two normalized monomials divided by two generate this body by convex hull. Thus the best constant with these two zeros is
$$
 C_2=\max_{x,y\in W}|\det(x,y)|\le d^2 C_0/4.
$$
Indeed the difference of the containing triangle has vertices $\pm de,\pm df,\pm d(e-f)$, whose pairwise determinants are bounded by $d^2 C_0$. The finite maximum is attained after clearing denominators and congruences on the two differences and taking a constant third row. At integral $d$ use $a^{dr}-X^d,b^{ds}-Y^d$ and $T$. Thus the factor four saving is exact. In particular two independent derivative rows of zero value cost norm product at least
$$
 D/C_2\ge 4hXY/(d^2rsu).
$$
For three arbitrary independent rows the product is at least $TD/(d^2 C_0)$. These comparisons do not grant independence.

## The cost of the third row

The minimum common norm budget giving three independent images is **exactly $T$**, at every $d\ge1$. Below $T$ every value vanishes. At $T$ take the constant $T$ and two $L_i$, of norms twice their respective whole terms, at most $2H<T$. They have independent images. In fact even the minimum nonzero determinant $TD$ occurs within this same budget. Choose $j,k$ with $\gcd(l_j,l_k)=h$, possible since the labels are identical or a distinct pair is coprime. With remaining index $i$ choose $x l_j+y l_k=h$ by Bézout with $|x|,|y|\le\max(r,s,u)$. Take $L_i,yL_j-xL_k$ and $T$. The minors formula gives the assertion up to sign. The combination costs at most $4H\log_2 H\le T$ since $XY\ge4H$ and each label is at most $\log_2 H$.

More precisely let $\mu_1,\mu_2,\mu_3$ be the thresholds for one, two and three independent **images**. The first two are at most $2H$ and hence occur in $\Lambda_0$. The third is $T$. Consequently $\mu_1\mu_2\mu_3\ge TD/C_2$. All these statements allow $d$ to grow with the input, including for comparable summands where $T$ is of order $H^3$.

## What the volume product pays for

Let $B$ be the coefficient unit ball, using ordinary Euclidean measures on subspaces. For a lattice $L$ spanning a subspace $V$ write
$U_L=2^{\dim V}\det_V(L)/\operatorname{vol}_V(B\cap V)$,
the Minkowski second theorem upper allowance for the product of successive minima. Write $\Pi_L$ for the actual product. Then
$$
 U_\Lambda\ \ge\ T U_{\Lambda_0}\ \ge\
 T U_K\frac{4D}{\operatorname{area}(W)}\ \ge\
 \Pi_K\,TD/C_2 .
$$
Here is a direct volume justification. For a surjective linear projection from a lattice span to an image of dimension $j$, slice the body by its fibers. The central section has maximal volume by symmetry and Brunn–Minkowski (the midpoint of opposite sections lies in it). The total volume is therefore at most central volume times projected volume divided by the normal Jacobian. Completing a kernel basis by lifts of an image basis gives the identical Jacobian divisor in the covolume formula. Hence the full allowance dominates the kernel allowance times $2^j$ times the image covolume divided by projected volume. Apply first to evaluation with projected interval $[-1,1]$, then to derivatives on the real zero-value space with projected body $W$. Finally, for a maximizing pair in $W$ every point has both coordinates bounded by one in that pair's basis, so $\operatorname{area}(W)\le4C_2$. For example, if $J_\Phi$ is the three-by-$m$ matrix of the row map, the same covolume formula gives $\det K=(g/h)\sqrt{\det(J_\Phi J_\Phi^t)}$ in its span, using $\det\Lambda=TJ$ and image covolume $TD$. This comparison already credits the actual kernel minima. It does not identify a projected real minimum with a shortest integral lift.

At $d=1$ even the full volume surplus below $T$ can be seen explicitly. Put $b=\log_2 H$. At the [recorded floor](../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) $b\ge80$, $7\le m\le(1+b)^3\le H^{1/4}$ (compare at 80 and differentiate logarithms). The volume of $(T/2)B$ divided by $2^m\det\Lambda$ equals
$$
 \frac{T^{m-1}}{2^m m! J\prod_M M(P)}
 \ge \frac1{2H^3}\left(\frac H{4m}\right)^{m-1}>1
$$
using $J\le H^3$, $M(P)\le H$, $XY\ge H/2$ and $m!\le m^{m-1}$. Yet all rows there have first entry zero. Indeed the entire basis of $\Lambda_0$ fits, since $\|B_M\|=2(i+j+k)M(P)\le2bH$ for ordinary degree at least two. The extra kernel generator has norm at most $4bH$ too. Thus one can have $m-1$ independent polynomials with only two independent rows, including $m-3$ independent zeros after choosing the kernel basis and two independent derivative lifts. For larger budgets the two projection bounds and the exact third threshold remain valid regardless of where the long kernel directions occur.

## Decision

The [earlier derivative product](../research/results/polynomials.md#why-the-derivative-product-does-not-bound-the-height) concerned arithmetic derivatives on primes. Here the [single evaluation obstruction](../research/results/polynomials.md#kernel-cost-of-three-local-divisibilities) survives as the last projection even after both tangent directions are included. The equality supplies no triple with nonzero determinant strictly below its spacing. A proof deriving one under extra size assumptions would need a separate arithmetic incompatibility with the explicit lattices above. No case is eliminated, and neither $H^6\le2^{96}R^7$ for $R=\operatorname{rad}(ABC)$ nor a weaker independent height bound results. Stop this construction.

Run `python3 -B scripts/verify_tangent_rows.py`. Formal gradient controls need no equation. Primitive sums in the replay allow square labels. The general proof is written, with no new Lean formalization.
