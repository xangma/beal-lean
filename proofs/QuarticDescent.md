# Global directions in the four quintic trace fields

[Rank and point bounds](../research/results/descent.md#chabauty-on-quintic-trace-curves) · [Deep congruences](../research/results/descent.md#deep-directions-in-four-quintic-fields) · [Tangent calculation](../research/results/descent.md#tangent-classes-on-quintic-trace-curves) · [Lean](../lean/QuarticDescent.lean) · [Replay](../scripts/verify_quartic_descent.py)

**Subsequent result.** [Elliptic Chabauty](QuarticChabauty.md) excludes $W=7,111$ for $m=5$ with arbitrary positive $Y$. The [rank-three argument](QuarticRankThree.md) classifies $W=31,71$ and completes the quintic Beal exclusions for $W<128$ with even target.

Consider positive integers satisfying
$$
 V^4+WY^2=Z^5,\qquad Z\text{ even},\quad \gcd(V,WY)=1.
$$
For $W=7,31,71,111$ respectively there are **at most 6, 12, 8, 6 primitive triples** $(V,Y,Z)$. For Beal, $WY^2=U^a$ with $a\ge3$ forces $W\mid Y$. The triple $(1,1,2)$ at $W=31$ uses one place and fails that condition. Thus at most **31 triples in total** can contribute, with no height or exponent limit. A triple counts once even if it has several exponent presentations. The argument gives upper bounds only.

## The curve of global directions

Use the [fixed field](QuarticTraceUnits.md#fixing-the-field) and [projective formulas](QuarticTracePower.md#a-projective-line-at-a-split-prime). Write $s^2=-W$, $\beta^5=\lambda=\omega/\bar\omega$, $j=h(\mathbb Q(s))$ and $k=j^{-1}\bmod 5$ in $[1,4]$. Put
$$
 F=\mathbb Q(\beta+\beta^{-1}),\qquad
 L=\beta^k+\beta^{-k},\qquad M=s(\beta^k-\beta^{-k}).
$$
Then $WL^2+M^2=4W$. A solution gives rational $A_1,B_1$ with
$$
 V^2\pm Ys=\lambda^k(A_1+sB_1)^5,\qquad
 Z=A_1^2+WB_1^2,\qquad 2(LA_1+MB_1)=u r^2.
$$
The [unit construction](QuarticTracePower.md#two-power-conditions-in-one-field) for the last equality uses only the trace valuations, real signs and class number one. It applies to arbitrary $Y$. In all four fields 5 is totally ramified, excluding $5\mid V$ by the Newton polygon. The replay recovers the candidate units $u$ of norm one, including both choices at 71. Indices start at zero in order of first occurrence in the replay.

In $\mathbb P(F)$ over $\mathbb Q$ take the curve $C_u$ defined by
$$
                  t=u r^2=LA+MB,\qquad A,B\in\mathbb Q .
$$
Here $r$ has five rational coordinates, and membership in the indicated two-dimensional subspace imposes three quadrics. A solution gives $A=2A_1,B=2B_1$. Two solutions giving the same direction have their oriented $V^2\pm Ys$ related by a rational fifth power. The multiplier is positive, and the coordinate pair $(V^2,Y)$ is primitive, so the multiplier is one. This proves the claimed injection into directions. Also two projective square roots over $F$ at one direction coincide since a ratio with rational square in a quintic field is rational.

Over a splitting field label the five embeddings by replacing $\beta^k$ by $d_i=\zeta^i\beta^k$ with $\zeta$ a primitive fifth root. The five forms
$$
 t_i=d_i(A+sB)+d_i^{-1}(A-sB)
$$
have distinct zeros since the $d_i^2$ are distinct. Coordinatewise squaring gives a degree-16 map to the line. The four ratios $t_i/t_0$ for $i\ne0$ are independent modulo squares by their separate zeros, proving geometric connectedness. At a zero only one coordinate vanishes and it is a local parameter. Elsewhere the map is étale. This proves smoothness and gives $2g-2=-32+5\cdot8=8$. By adjunction the hyperplanes in $\mathbb P^4$ are the canonical system.

## An elliptic curve over the quintic field

In the function field over $F$, write $Z_0=A^2+WB^2$, $K=MA-WLB$, $H=4Z_0-t^2=K^2/W$ and $N=\prod_i r_i$. The product of the five forms gives
$$
 t^5-5Z_0t^3+5Z_0^2t=\prod t_i=N^2,\qquad
 t^4-10t^2H+5H^2=16N^2/t .
$$
Consequently the degree-zero functions
$$
 x=K/t,\qquad v=4WN/(r t^2)
$$
satisfy $v^2=u(W^2-10Wx^2+5x^4)$. Put $D=Wu$. Then $X=5u x^2$, $Y_E=5u x v$ give a map to
$$
             E:\quad Y_E^2=X(X^2-10DX+5D^2).
$$
The rational map extends by properness and smoothness of the source. Its differential $dX/(2Y_E)=dx/v$ is nonzero since the linear map $(A,B)\mapsto(t,K)$ has determinant $-4W$. Changing signs of the $r_i$ multiplies this differential by the product of the four signs away from the selected index. The five conjugates thus have distinct characters and form a basis. The induced pushforward from the Jacobian to $E$ over $F$ gives a homomorphism over $\mathbb Q$ to the Weil restriction. Over the splitting field its cotangent map is this basis map. Equal dimensions and characteristic zero give an isogeny, hence
$$
              \operatorname{rank} J(C_u)(\mathbb Q)=\operatorname{rank} E(F).
$$

For comparison the same diagonal construction in degree seven has genus 49 by $2g-2=-128+7\cdot32$. The five-map argument above is specific to degree five.

## Two-isogeny descent

Write $E_c$ with coefficients $a=cD,b=5D^2$ in $y^2=X(X^2+aX+b)$, for $c=-10,5$. The dual model has coefficients $a'=-2a,b'=a^2-4b$. For $c=-10$ rescaling its coordinates by $4,8$ gives $E_5$. Use the [two-isogeny exact sequence, section 2](https://davidzywina.github.io/papers/Rank1WithStability.pdf#page=3). The class map sends infinity to 1, $(0,0)$ to $b$ and all other points to $X$ modulo squares. Its kernel is the image of the incoming isogeny. Both curves have just one nonidentity rational point of order two since $5$ is nonsquare in $F$. Its class is $5$ on either model. For the two image sizes $h,k'$ this gives
$$
                       h k'=2^{\operatorname{rank} E(F)+2}.
$$
Indeed $E(F)/2E(F)$ has order $2^{\operatorname{rank}+1}$, and the kernel term from dual torsion has order two.

Use columns $-1$, the four fundamental units, a generator over 2, then generators of primes of odd ramification index over the prime factors of $W$ in increasing order and over 5 last. The replay certifies the class group and units. Outside this list $v_Q(D)=2h_0$ and $Q\nmid5$. Scale $X,y,D$ down by uniformizer powers $2h_0,3h_0,2h_0$ respectively. With $b$ now a unit and $a$ integral, positive or negative order of $X$ gives a unique lowest term $bX$ or $X^3$, forcing even order. This proves coverage by the columns.

* At a real place with $a<0$ a nonzero $X$ must be positive. The signs are certified by isolating the roots and checking Sturm counts.
* At a finite place pair the candidate class with $b'$ and with sampled nonzero dual coordinates $x$ by the quadratic Hilbert symbol. Each symbol must be $+1$. Indeed write $Xw^2=X^2+aX+b$ and $xz^2=x^2-2ax+b'$. Then
$$
 b'=(2X+a)^2-X(2w)^2,\qquad
 x(z^2-4X)=(2X+a-x)^2-X(2w)^2.
$$
For nonsquare $X$ the denominator is a nonzero norm, proving the test. For the class $b$, use $b'=a^2-4b$ and $xz^2=(x-a)^2-4b$. If $z=0$ then $b$ is already a square locally.

The [replay](../scripts/verify_quartic_descent.py) uses [PARI local powers and Hilbert symbols](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html#nfhilbert). It tests $b'$ over $10W$, tries $x=iD$ for $1\le i<5q$ at unramified places over $q\mid W$, and uses the displayed dyadic samples in the script. A sample contributes only with nonzero locally square right side. Omitting any other local points can only weaken the bound. The script keeps original independent rows, with bit zero for $-1$, and checks them against the Lean declarations. Lean enumerates all 256 or 512 masks per side.

| $W$ | $u$ index | $h\le$ | $k'\le$ | rank at most | $p$ | disks at most | $\#C_u(\mathbb Q)$ at most |
|---|---|---|---|---|---|---|---|
| 7 | 0 | 4 | 8 | 3 | 7 | 2 | 6 |
| 31 | 0 | 8 | 8 | 4 | 31 | 4 | 12 |
| 71 | 0 | 4 | 8 | 3 | 71 | 0 | 0 |
| 71 | 1 | 4 | 8 | 3 | 71 | 4 | 8 |
| 111 | 0 | 4 | 8 | 3 | 37 | 2 | 6 |

## Chabauty at a prime dividing W

Take the largest prime $p\mid W$. Work over a local splitting field containing $s,\zeta,\beta$. Its ramification index is two. Indeed $s$ gives a ramified quadratic extension, $\zeta$ is unramified and $\lambda$ reduces to one, so its fifth roots lift by Hensel. Write $v_p(p)=1$. In coordinates $A,sB$ the forms $t_i$ above have distinct zeros even after reduction. The units $u_i$ stay invertible. The same smooth diagonal construction over the valuation ring gives good reduction. More explicitly the line is a direct summand since two forms have unit determinant, and pulling back under the finite flat squaring map gives a flat projective model with smooth fibres.

For a $\mathbb Q_p$-point, if $sB$ dominates $A$, choose $d_i$ reducing to a nonidentity fifth root. Then $v_p(t_i)=v_p(B)+1/2$, impossible since $u_i$ is a unit and $2v_p(r_i)$ is integral. Equality of the two input valuations is impossible as well. Thus $z=B/A\in\mathbb Z_p$. All $L_i=d_i+d_i^{-1}$ are units. At the index reducing to $d_i=1$, the embedding of $F$ lands in $\mathbb Q_p$ by uniqueness of this root and conjugation taking it to its inverse. Hence $v_p(A)$ is even. Scale $r$ by an integral power of $p$ to make $A$ a unit.

Now all $r_i$ are units and $N^2\equiv 2A^5$ by the product formula. Thus $2A$ is a residue square, and each $2L/u$ must be a square locally over $p$. This fails at one prime for index zero at 71. Otherwise normalize the reductions by a square root of $2A$ in the ground residue field. They are square roots of $L_i/(2u_i)$. Relative to any one such reduction, signs are constant on each decomposition orbit by Galois equivariance, one orbit per prime of $F$ above $p$. Simultaneous negation is projectively trivial. This gives at most $2^{\#\{Q\mid p\}-1}$ disks, as in the table.

If a rational point exists, base the Abel–Jacobi map there. Over the local extension use the subgroup $J(\mathbb Q)$, of rank bounded above by the descent. By [Stoll, section 6, especially Lemma 6.1 and Proposition 6.3](https://arxiv.org/pdf/math/0603557#page=11), the annihilating differentials have dimension at least $5-\operatorname{rank}$. Reduction of the saturated lattice preserves this dimension. At a disk where their minimum reduced vanishing order is $n$, there are at most $1+n$ rational points if $p>n+3$, since the ramification index is two.

For rank at most four the sum of these minima is at most eight by the canonical degree. This suffices at 31. For rank at most three, take two independent reduced differentials. Their common zeros are the intersection of the canonical curve with a plane. On that plane the three quadrics have finite common locus, since the curve is irreducible and spans $\mathbb P^4$. Over the algebraic closure take a nonzero restricted quadric and a linear combination avoiding its finitely many components. Bézout gives common length at most four, bounding the sum of the minima.

At 7 we also need $n\le3$ individually. All our reductions lie above $sB/A=0$. In this parameter the canonical coordinates are nonzero constants times $\sqrt{1+e_i(sB/A)}$ with distinct slopes $e_i=(d_i-d_i^{-1})/L_i$ in the residue field. Terms of orders zero through three have coefficients $1,1/2,-1/8,1/16$ times the corresponding powers of $e_i$. Any four columns form an invertible Vandermonde matrix up to unit factors. At most one independent differential vanishes to order four. This gives the strict inequality required even at 7. Summing over the indicated disks proves the last column.

## The four deep congruences

For a remaining Beal solution [the earlier exclusions](QuarticTracePower.md#endpoints-and-remaining-cases) give $a\ge503$, hence $p^{251}\mid Y$ from $Y=W^{(a-1)/2}D_0^a$ with $U=WD_0^2$. Here $z=B_1/A_1$ belongs to $\mathbb Z_p$ and $A_1$ is a unit since $p\nmid Z$. Write $\lambda^k$ as $C+Ds$ times a signed power of two, taking the relatively prime numerator pair with $C>0$. Expanding the coefficient of $s$ yields
$$
 G(z)=D(1-10Wz^2+5W^2z^4)+C(5z-10Wz^3+W^2z^5)
       \equiv 0\bmod p^{251}.
$$
In fact $v_p(G(z))=v_p(Y)$. The divided difference is $5C$ modulo $p$, a unit, so there is exactly one root at every precision by Hensel. The root in $\mathbb Z_p$ is the direction giving zero imaginary part. The [Lean constants](../lean/QuarticDescent.lean) give the entire required residue, uniquely verified by the kernel.

| $W$ | $p$ | $C$ | $D$ | $z\bmod p^3$ | Lean theorem |
|---|---|---|---|---|---|
| 7 | 7 | 3 | $-1$ | 176 | `unique7` |
| 31 | 31 | 97 | $-15$ | 18438 | `unique31` |
| 71 | 71 | 2761495 | $-374661$ | 352874 | `unique71` |
| 111 | 37 | 106097 | $-7305$ | 33153 | `unique111` |

Each of the at most twelve disks therefore needs only the part above this one slope class for its field. This still allows infinitely many rational slopes locally. To try to exclude them, compute independent points on $E(F)$ and certify that their logarithms span the global image over $\mathbb Q_p$, for example by attaining the rank bound. Test the image of each small neighbourhood against that span using the five coordinates of $F\otimes\mathbb Q_p$. A nonzero annihilating logarithm throughout a neighbourhood would exclude it. The rank bounds alone supply no such values.

## Why the tangent class loses information

On $C_u$ put $P=t^2-5H$, $Q=2H$ and $w=4N/r$. Then $w^2=u(P^2-5Q^2)$. Choose $\eta^2-5\theta^2=u$ in $F$ and set $A'=\eta P+5\theta Q$, $B'=\theta P+\eta Q$. The replay checks existence by exact substitution. The tangent construction tries to constrain $\alpha=A'+w$ since $A'^2-w^2=5B'^2$. Use the opposite sign of $w$ if necessary to keep $\alpha\ne0$.

In $F(\sqrt5)$ one has
$$
 (A'+w+\sqrt5 B')^2=2\alpha(\eta+\sqrt5\theta)(P+\sqrt5 Q).
$$
Choose $i$ with $\zeta^{2i}+\zeta^{-2i}=(-1+\sqrt5)/2$. Direct multiplication gives
$$
 t_i t_{-i}=t^2-(5-\sqrt5) Z_0/2=(3+\sqrt5)(P+\sqrt5 Q)/8 .
$$
For a rational point, $t_i t_{-i}=u_i u_{-i}(r_i r_{-i})^2$. The unordered pair of embeddings is fixed over $F(\sqrt5)$. Indeed an automorphism fixing the central trace generator takes $\beta$ to itself or its inverse, and fixing $\sqrt5$ takes $\zeta$ to itself or its inverse. Hence the product of the two $r$ coordinates belongs to that field. The restricted class of $\alpha$ is already fixed by $u$ and the chosen norm representation. The kernel on square classes from $F$ to $F(\sqrt5)$ is $\{1,5\}$ by squaring $a+b\sqrt5$. This test in the extension cannot distinguish directions. The ambiguity over $F$ and other descents remain separate questions.

## Verification scope

Run `uv run scripts/verify_quartic_descent.py` and `lake build QuarticDescent`. The script regenerates the rows and centre declarations and compares them with Lean. Lean checks the elliptic reduction, norm witnesses, tangent identities, jet calculation, finite mask counts, conditional rank and disk inequalities, and uniqueness of the concrete roots modulo $p^{251}$. Field certification, construction of the local rows, the geometric isogeny, the two-isogeny exact sequence and the Chabauty theorem enter the written proof. The bounds do not enumerate the rational points or resolve the five degree-seven fields.
