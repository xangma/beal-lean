# Individual deck translates at a primitive power sum

Let $A^r+B^s=C^u$ be primitive and positive with bases greater than one. Each exponent is independently $4$ or an odd prime. Write $t=A^r/C^u$ and $h=u\log C$. For $1/r+1/s+1/u<1$, use the marked three-point cover $\pi:X\to\mathbf P^1$ with deck group $G$ of order $d$ over its marked field $K$ of degree $k\le d^2$. For one point $P$ above $t$, put $L=K(P)$ and let $H=\{g\in G:gP\text{ is a }K\text{-conjugate of }P\}$. On this $G$-torsor the absolute Galois group of $K$ commutes with the deck action. Thus $L/K$ is Galois and the conjugates of $P$ are exactly the $h'P$ for $h'\in H$. [Cover, arithmetic model and previous index bound](LiftedPointHeight.md)

**Prime-power conclusion.** Suppose $C=\ell^a$ for any rational prime $\ell$, including $2$. Above a cutoff computable from the marked cover, the primes of the point field $L$ above $\ell$ fall into $b$ nonempty sets, one for each conjugate of a pole inertia subgroup in $G$. The sum of the absolute local degrees in **each** set is $[L:\mathbb Q]/b$. In particular $b\mid [L:\mathbb Q]$ and $\ell$ has at least $b$ primes above it in $L$. Over $K$ one can test this before choosing primes of $L$. Break the $b$ labels into orbits $O$ under conjugation by the actual $H$. Every place $v\mid\ell$ of $K$ supplies one such orbit $O_v$, and
\[
 b\sum_{\substack{v\mid\ell\\O_v=O}}[K_v:\mathbb Q_\ell]=k|O|
 \qquad\text{for every }O.                                                   \tag{1}
\]
Thus a single place above $\ell$ forces transitivity. For every mixed reduced signature with maximum exponent at least $7$, it forces $H=G=\mathrm{PSL}_2(\mathbb F_q)$, with $q$ the auxiliary prime of the cover. Even with several places, failure of the partition bounds the height for that candidate subgroup. The proof gives a bound on unequal shares for arbitrary supports of $C$.

## Which translates meet

Fix a generator $g_0$ of the stabilizer of one pole. Put $\mathcal I=\{g\langle g_0\rangle g^{-1}:g\in G\}$ and $b=|\mathcal I|$. For $I\in\mathcal I$, write $F_I$ for the reduced divisor of poles with stabilizer $I$ and choose a generator $g_I$. Each $F_I$ is defined over $K$ because all deck maps are. The action on poles is transitive. Thus
\[
 D=\pi^*[\infty]=u\sum_{I\in\mathcal I}F_I,\qquad \deg F_I=d/(ub).
\]
The part above infinity of the diagonal intersection of $\mathrm{id}$ and $g_I$ is $F_I$. Its multiplicity is one since a nontrivial tame stabilizer acts faithfully on the tangent line.

At $w\mid\ell$ in $L$ with $\ell\nmid2d$ and $\ell\mid C$, let $I_w$ be the stabilizer of the pole approached by $P$. For any nonidentity $g$, the intersection length of $P$ and $gP$ at $w$ is $v_w(C)$ if $g\in I_w$, and zero otherwise. Indeed, after an unramified extension splitting the cusp and the needed unit root, the local coordinate satisfies $z^u=1/t$ and $g$ in inertia acts by $z\mapsto\zeta z$. Then $1-\zeta$ is a unit. At primes of $A$ or $B$, the same calculation uses the actual zero or one cusp and gives $v_w(A)$ or $v_w(B)$ respectively. Other good primes have zero intersection. Restricting to $F_I$ singles out the pole contribution even when two branch orders agree. The argument at bad primes below uses the horizontal divisors on the generic curve.

For a place $v\mid\ell$ of $K$, fix an embedding into $\overline{K_v}$ above $v$. Changing the embedding on $L$ runs through the points $h'P$ with $h'\in H$. If $P$ approaches label $I$, then $h'P$ approaches $h'I(h')^{-1}$. Each label in that $H$-orbit occurs equally often. Write $O_v$ for this orbit. The same definition works at sufficiently deep bad places by the integral calculation below. At a shallow bad place assign any one $H$-orbit, independently of the subsets tested.

For $T\subseteq\mathcal I$, put
\[
 W_T=\sum_{\ell\mid C}v_\ell(C)\log\ell\,
 \sum_{v\mid\ell}\frac{[K_v:\mathbb Q_\ell]}k
                  \frac{|T\cap O_v|}{|O_v|}.
\]
The sum for $T$ and its complement is $\log C$. At good primes a singleton counts the normalized local intersection with one specified translate above infinity.

**Allocation bound.** For every integer $n\ge1$ there is a computable constant $E_{\pi,n}\ge0$ such that
\[
 \left|W_T-\frac{|T|}{b}\log C\right|
 \le \frac{\log C}{bn}+\frac{E_{\pi,n}}{ubn}                                  \tag{2}
\]
simultaneously for all $T$, bases, supports and choices at shallow places. In particular, if the absolute difference of the two shares $W_T/\log C$ and $|T|/b$ is at least $\eta>1/(bn)$, then $h\le E_{\pi,n}/(bn\eta-1)$. On this branch the excess index is also bounded above by $(3-1/r-1/s-1/u)E_{\pi,n}/(bn\eta-1)$. The total discriminant formula gives the same scalar for every allocation of a given contact. It does not impose (2) on its parts. [Index comparison](LiftedPointHeight.md#where-the-height-occurs-on-this-fibre)

For any actual prime $\ell\mid C$, let $U$ be the union of the orbits assigned to its places. Since $W_U\ge v_\ell(C)\log\ell$, (2) limits the share carried by that prime to
\[
 \frac{v_\ell(C)\log\ell}{\log C}
 \le \frac{|U|}{b}+\frac1{bn}+\frac{E_{\pi,n}}{bn h}.
\]
If the share is at least $1-1/(2b)$, then $h>E_{\pi,4}$ forces $U=\mathcal I$. Otherwise $|U|\le b-1$ and the share discrepancy is at least $1/(2b)$. When each place over $\ell$ is deep, its $b$ labels require at least $b$ distinct places in $L$, since reduction of the $K$-defined indicators at $P$ depends only on the place of $L$. Depth here is automatic when $h>2\max_v\log M_v$ with the constants below. With just one $K$-place over $\ell$, $H$ must also be transitive. This allows any number and multiplicities of other prime factors of $C$.

## Product formula with effective local constants

Take a nonempty proper $T$ and set $F_T=\sum_{I\in T}F_I$, $N=ubn$, $m=n|T|-1$. The divisor $NF_T-mD$ has degree exactly $d$. Moreover $d\ge2g(X)+1$ by Riemann–Hurwitz, since $d/r+d/s+d/u\ge3$. Its sections generate the line bundle at every point. Take a $K$-basis of its Riemann–Roch space and choose a member $f$ nonzero at $P$. As a rational function $f$ has poles only above infinity. It is nonzero at every actual conjugate of $P$. [Very ampleness in degree at least $2g+1$](https://stacks.math.columbia.edu/tag/0H2V) · [Hess, computing Riemann–Roch spaces](https://doi.org/10.1006/jsco.2001.0513)

Let $\mathcal A,\mathcal B$ be the integral closures of $K[t],K[x]$, respectively, in $K(X)$, with $x=1/t$. In $\mathcal B/x\mathcal B$ the factors supported on each $F_I$ have complementary idempotents. Lift their indicators to $e_I\in\mathcal B$, making them $G$-equivariant by averaging the translated family over $G$. One may start on the tame model over $\mathcal O_K[1/(2d)]$. The reduced pole scheme there is étale, the stabilizer strata are disjoint open and closed parts, and their idempotents lift uniquely across the nilpotents in the pole fibre. The inverse image of the affine $x$-chart is affine, so representatives lift to its coordinate ring. Division by $d$ in the averaging is integral on this model.

At a finite $v$ use the extension of the usual absolute value on $\mathbb Q_\ell$. Let $M_v\ge1$ bound the absolute values on $|x|_v\le1$ of the $e_I$ and the elements of $\mathcal B$
\[
 (\textstyle\sum_I e_I-1)/x,\qquad(e_I^2-e_I)/x,\qquad e_I e_J/x\quad(I\ne J).
\]
They are integral on the tame model, so $M_v=1$ is available there. At a bad $v$, they can be bounded using their monic characteristic polynomials over $K[x]$. If $\log|t|_v>\log M_v$, the values $e_I(P)$ are integral since $|e_I(P)^2-e_I(P)|_v<1$. Their reductions are orthogonal idempotents summing to one in a field. Exactly one has value one in the residue field. This defines the deep local label, agrees with the reduced cusp on the tame model and is equivariant under $G$. Two choices of representatives for the same indicators differ by $x$ times regular functions on this chart, so their labels agree at sufficiently large depth at each exceptional place.

The labels also recover the actual intersection on the normalized model at a bad denominator prime, up to a computable additive constant. Choose algebra generators $y_i$ of the normalization of $\mathcal O_K[x]$ in $K(X)$. On the generic affine chart with $1-x$ inverted, let $J_g$ be generated by $y_i-g^*y_i$ for $g=g_I$. Its zero divisor is precisely $F_I$, simple by the tangent calculation. The only remaining branch on this chart is the pole. At its selected points $1-e_I$ is divisible by $x$, and at the other poles it is a unit. Equality of ideals on this smooth affine curve gives
\[
                         J_g^u=(x,1-e_I).
\]
Express each set of ideal generators in terms of the other. Clearing constant denominators in these finitely many coefficients makes them integral in the localized arithmetic chart. At $|x|_v<1$ the inverted $1-x$ is a unit. Consequently the logarithms of $\max_i|y_i(P)-y_i(gP)|_v^u$ and $\max(|x|_v,|1-e_I(P)|_v)$ differ by at most the logarithm of this denominator bound. The negative of the first logarithm divided by $u$ is the intersection length in absolute logarithmic units. At a deep selected point $|1-e_I(P)|_v\le M_v|x|_v$ by the idempotent defect and $|e_I(P)|_v=1$. At a deep unselected point it equals one. At a shallow point $-\log|x|_v\le\log M_v$ and $|1-e_I(P)|_v\le M_v$. Thus the individual intersection is $\mathbf1_{\rm selected}\log|t|_v/u$ up to a model-dependent constant at each bad place, for every contact depth. At good places the local parameter calculation is exact.

Write $e=\sum_{I\notin T}e_I$. The three functions used in the product formula satisfy
\[
 f\in\mathcal A,\qquad f t^{m-N/u}\in\mathcal B,\qquad e^{N/u} f t^m\in\mathcal B.
\]
For the last inclusion $e$ vanishes to order at least $u$ at each selected pole because its residue is zero on the entire thickened factor. This clears the pole allowance $N$. Let $B_v(f)\ge1$ bound the three functions when their respective chart coordinate has absolute value at most one. Such bounds are effective. In a monic equation $Y^j+\sum_{i<j}c_i(X)Y^i=0$, at a finite place take the maximum of $1$ and the absolute values of all coefficients of the $c_i$. At an archimedean place one plus the sum of those absolute values suffices. Use the largest bound for the three equations. Only finitely many finite places contribute.

At each archimedean place $0<t<1$. At finite places away from $C$ one also has $|t|_v\le1$. There $\log|f|\le\log B_v(f)$. At places over $C$, the second function gives the upper bound $(N/u-m)\log|t|_v+\log B_v(f)$. On a deep label outside $T$ the third improves it to $-m\log|t|_v+\log B_v(f)$ since $|e|_v=1$. At a shallow place using the weaker bound costs at most $(N/u)\log M_v$ for any assigned orbit.

Apply the product formula to $f(P)\in L^\times$. For each embedding of $K$, average only over its $[L:K]=|H|$ extensions. With $\log|t|_v=u v_\ell(C)\log\ell$ over $C$, this gives
\[
                   0\le N W_T-mh+E_{\pi,n}.
\]
With $v_0$ the place of $\mathbb Q$ below $v$ and $M_v=1$ at infinity, one may take the maximum over the finitely many $T$ and their basis functions of
\[
 \frac1k\sum_v [K_v:\mathbb Q_{v_0}]
       \big(\log B_v(f)+(N/u)\log M_v\big).
\]
The complement gives the opposite inequality in (2). The empty and full sets have zero discrepancy. For $b=1$ one can set $E_{\pi,n}=0$. Otherwise this specifies the constants from equations for the marked cover, finite algebra over its two affine charts, and coefficient bounds at all embeddings and denominator primes. The section depends on the point only through the choice among a fixed basis.

A common cutoff for a given signature can also be specified without matching a numerical dessin to the chosen matrices. Take the maximum over its finite set of marked $G$-covers with the three prescribed orders. The number of geometric marked covers is the number of generating product-one triples with these orders in the labelled group. One can enumerate algebraic models with their actions and marks until this count is reached, testing isomorphism on the tricanonical embeddings of the genus-at-least-two curves. A common normal coefficient field lets one compute the stabilizer of each marked isomorphism class. Its fixed field is the marked field of the fine moduli problem. Enumeration of models over this field terminates by marked descent. This gives effectivity with no estimate on the size of the resulting equations. [Marked cover construction](LiftedPointHeight.md#a-cover-and-a-field-chosen-from-the-exponents) · [Sijsling–Voight, explicit descent of marked maps](https://doi.org/10.1007/s40993-016-0057-3)

## When the right base is a prime power

Let $B_\pi=\max(E_{\pi,2k},\max_{v\ \mathrm{finite}}\log M_v)$. If $C=\ell^a$ and $h>B_\pi$, every $v\mid\ell$ is deep. For an $H$-orbit $O$, write $m_O=\sum_{v\mid\ell,\,O_v=O}[K_v:\mathbb Q_\ell]$. Then $W_O/\log C=m_O/k$. With $n=2k$, (2) gives
\[
                 2\bigl|b m_O-k\,\#O\bigr|\,h\le h+E_{\pi,2k}.
\]
A nonzero integer inside the absolute value would force $h\le E_{\pi,2k}$. This proves (1), also when there is just one orbit. In particular the number of $H$-orbits cannot exceed the number of places of $K$ over $\ell$.

For $I\in O$, averaging inside $O$ gives $W_{\{I\}}/\log C=m_O/(k|O|)=1/b$. At these deep places write $I_w$ for the unique label at $P$ at $w\mid\ell$ of $L$. The number of local embeddings inducing each $w$ gives the exact identity
\[
 \sum_{\substack{w\mid\ell\ {\rm in}\ L\\I_w=I}}[L_w:\mathbb Q_\ell]
          =[L:\mathbb Q]\frac{W_{\{I\}}}{\log C}=\frac{[L:\mathbb Q]}b.          \tag{3}
\]
Equivalently, at a fixed $v$ the decomposition subgroup at $w$ preserves $I_w$, and its index in $H$ counts the places over $v$. Formula (3) uses the actual point field even when $K$ has several places above $\ell$. For the lower bound of $b$ places alone one can already take $h>\max(E_{\pi,2},\max_v\log M_v)$, since a missing singleton in (2) with $n=2$ would give $h\le E_{\pi,2}$.

For a mixed reduced triple at least one inertia order is coprime to the other two. Hence its product-one triple of exact orders cannot lie in an abelian group. If $M=\max(r,s,u)\ge7$, Dickson's list for $\mathrm{PSL}_2(\mathbb F_q)$ gives $G=\mathrm{PSL}_2(\mathbb F_q)$. Here $q$ is prime, so there is no proper subfield subgroup. In a point stabilizer the cyclic diagonal quotient preserves all three orders because its kernel is a $q$-group. In a dihedral group all three elements have order greater than two and belong to its cyclic subgroup. The other possible maximal subgroups have largest element order at most five. [Dickson's classification, Giudici, Theorem 2.2](https://arxiv.org/pdf/math/0703685#page=4)

The distinct eigenlines of a generator of $I$ identify $\mathcal I$ with the unordered pairs in $\mathbf P^1(\mathbb F_q)$. Indeed $\mathrm{PSL}_2$ is doubly transitive there, and the split torus fixing the two lines individually is cyclic with one subgroup of order $u$. Thus $b=q(q+1)/2$. If $H$ is transitive on pairs then $q\mid |H|$, and it is transitive on points as well. An element of order $q$ generates the whole unipotent translation group fixing its point, since $q$ is prime. Moving that point gives another such group. In coordinates sending the two points to infinity and zero, the two groups consist of all upper and lower elementary unipotents, which generate $\mathrm{PSL}_2$. This proves the full-image assertion.

There is also a test using $k$ alone. If $H$ is proper and $q\nmid |H|$, every $|O|$ is prime to $q$, so (1) requires $q\mid k$. If $q\mid |H|$, a proper $H$ must fix the unique point of one of its translation groups, by the two-unipotent argument. The $q$ pairs through that point form one orbit, forcing $(q+1)/2\mid k$. These two divisibilities describe the exact limit of the weaker integer test $k|O|/b\in\mathbb Z$ when the local degrees are discarded. Translations alone have pair orbits of size $q$. If $q\mid k$ and $q\equiv1\bmod4$, the nonsplit torus of odd order $(q+1)/2$ acts freely on pairs. Its nonidentity elements have no fixed projective point and odd order precludes a swap. For $q\equiv3\bmod4$, its dihedral normalizer of order $q+1$ acts freely on points. The rotations are nonsplit and any reflection is an involution whose determinant-one lift has characteristic polynomial $X^2+1$. Hence each pair stabilizer has size one or two. These proper subgroups exhibit integral shares in the stated cases. Realization of the local degrees and of an actual specialization are further conditions.

## Reach for Beal

The equality supplies all three contact orders and the field-ramification bound of the preceding note. The distribution argument itself uses the pole contact, a bounded archimedean parameter, and a point on this very cover. It applies for dispersed support in (2), for repeated exponents, and for every placement of a fourth power. The group strengthening assumes a mixed triple with $M\ge7$. Equal-exponent solutions are already excluded by Fermat's Last Theorem.

In the dyadic index-one diagnostic $C^u=2^j$, once $j\log2>B_\pi$ the actual field $L$ must have at least $b$ dyadic primes with the equal weights (3), even if both left primes exceed $\ell'+1$ at every $\ell'\mid AB$. In the stated mixed range $b=q(q+1)/2$. A single dyadic place of $K$ would additionally force full image. The diagnostic alone leaves the splitting of $2$ in $K$ and the comparison of height with $B_\pi$ open. [Index-one diagnostic](LeastHeightDescent.md#the-two-real-orderings-of-the-same-pair)

For a full specialized image there is just one orbit. Its contribution to each $W_T$ is exactly $|T|/b$ times the denominator logarithm at every place. Even perfect control of the error in (2) on that branch leaves $\log C$ free. More generally $N_{L/K}f(P)$ evaluates $\prod_{h'\in H}(f\circ h')$ at $P$. When $H=G$, this product belongs to $K(t)$. For any $f$ whose divisor is supported on the three marked fibres, the product is therefore $c\,t^i(1-t)^j$ for $c\in K^\times$ and integers $i,j$. Its product formula only weighs the original three contacts. For a general $f$ the norm can acquire further zeros and poles, whose contributions would require independent arithmetic control.

For the other images, already at $n=2k$ the allowed pole order $N=2ubk$ and the heights of the functions and idempotents enter the bound. A polylogarithmic degree estimate for their effective metric error has not been established. Thus this comparison can exclude arithmetic images or bound height on a branch with unequal shares. The required upper bound for the **total** excess index, with radical coefficient $\beta<140/71$ and effective polylogarithmic degree error, remains open. [Full-conjecture threshold](LiftedPointHeight.md#the-remaining-inequality)

The local intersection argument, the product formula on the marked cover and the group argument are written proofs. Four Lean lemmas check the divisor-degree identity, uniqueness of the reduced pole label, the two-sided product inequality and the prime-power rounding. [Lean certificates](../lean/ThreePowers.lean)
