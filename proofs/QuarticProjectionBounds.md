# How much can a split prime exclude?

[Research record](../research/results/quartic.md#size-of-the-split-prime-trace-test) · [Simultaneous test](QuarticTracePower.md) · [Test at the exponent](QuarticExponentPlace.md)

Fix any one of the nine fields and one allowed pair $(u,C)$ in the [power test](QuarticTracePower.md#two-power-conditions-in-one-field). Let $p\ge5$ be any prime different from $m$. A good split prime $q$ is odd, prime to $mW$, congruent to 1 modulo $p$, with $g$ split into distinct linear factors and all reductions in the test defined, with $u,C$ and the units invertible. We require invertibility of the log matrix only where stated.

Three facts distinguish the supply of primes from their usefulness. Full rank has positive relative density. At a small full-rank prime the number of possible vectors is controlled by a count on a line. For fixed $p$, **all sufficiently large good split primes admit every vector**.

## Two families of simple zeros

Use projective coordinates $(A:B)$ for the coefficients of $b/\beta^k$ and put
$$
 t=LA+MB,\qquad K=MA-WLB,\qquad H=4(A^2+WB^2)-t^2=K^2/W .
$$
The identity follows from $M^2=W(4-L^2)$. In an algebraic closure choose $s^2=-W$ and a primitive $m$th root $\zeta$. With $v=A+sB$ and $v'=A-sB$, the reductions can be indexed so that
$$
 b_i=\zeta^i\beta^k v,\quad c_i=\zeta^{-i}\beta^{-k}v',\quad
 t_i=b_i+c_i,\quad K_i=s(b_i-c_i).
$$
Indeed the conjugates replace $\beta$ by $\zeta^j\beta$ and multiplication by $k$ permutes the indices. The zeros have $v/v'=\pm\zeta^{-2i}\beta^{-2k}$. All $2m$ are distinct since $m$ is odd and the characteristic is prime to $2mW$. This argument works also at a nonsplit prime of good reduction over its algebraic closure.

## Counting the directions

Let $N$ count directions passing the square test, $T$ those passes with a zero $t_i$ and $h$ those with a zero $H_i$. Write $d=2^{m-1}$. Then
$$
 \left|N-\frac T2-\frac{q+1}{d}\right|
 \le \left(\frac m2-2+\frac2d\right)\sqrt q,\qquad
 0\le T\le m,\qquad h\in\{0,1,m\}.
$$
To prove the estimate let $\chi$ be the quadratic character extended by zero. Average $\prod_{i\in I}\chi(t_i/u_i)$ over the $d$ even subsets $I$. This is independent of projective scaling. Expanding the sum of the two products of $1\pm\chi(t_i/u_i)$ shows that the average is one on a pass without a zero, one half on a pass with a zero, and zero otherwise. A nonempty even subset defines a double cover of the projective line branched at exactly $|I|$ simple zeros. Its genus is $(|I|-2)/2$ by Riemann–Hurwitz. The character sum over the whole line equals its point count minus $q+1$, so the [Hasse–Weil bound](https://www.ctnt-summer.math.uconn.edu/wp-content/uploads/sites/1632/2020/06/Notes__Curves_over_Finite_Fields_Final.pdf#page=8) bounds the absolute sum by $(|I|-2)\sqrt q$. Each index occurs in $d/2$ subsets. Removing the empty subset from the error gives the displayed constant.

At the zero of $K_j$ one has $b_j=c_j\ne0$ and
$t_i=b_j(\zeta^{i-j}+\zeta^{j-i})$. Both $b_j=t_j/2$ and the bracketed values are rational over the residue field and nonzero. Thus a pass means the sign list of $u_i$ agrees up to overall sign with a cyclic shift of one fixed list. Two different shifts would make that list invariant up to sign under a generator of the cyclic group. Its odd order rules out a sign change, so the list is constant and all shifts pass.

When the unit log columns together with the ones column are invertible, the local set $S_q$ satisfies
$$
 |S_q|\le N+(p-1)h.
$$
Every passing direction yields one vector unless a power residue vanishes, in which case the test allows $p$ choices. In the [211 to 499 replay](../scripts/verify_quartic_range.py), every individual class test is nonempty. The largest fractions $|S_q|/p^{m-1}$ are below $7.301\cdot10^{-6}$ in degree five and $8.042\cdot10^{-11}$ in degree seven. Small fractions alone do not imply disjointness.

## A finite ceiling for each exponent

Fix any vector $n$ and put $B_i=C_i\prod_l e_{l,i}^{n_l}$. Remove the $2m$ zeros. On this open line impose for $1\le i<m$
$$
 y_i^2=\frac{t_i/u_i}{t_0/u_0},\qquad
 z_i^p=\frac{K_i^2/B_i}{K_0^2/B_0}.
$$
A rational point meets both projective conditions. The common scaling can realize the two required characters simultaneously since 2 and $p$ are coprime. At the zero of its numerator every displayed function has order 1 or 2, respectively, and all other functions are units. Thus within each family the classes are independent over the algebraic closure of the constant field. By [Kummer theory](https://math.mit.edu/classes/18.785/2018fa/LectureNotes20.pdf#page=5) and coprime degrees the smooth projective model is geometrically connected of degree $D=(2p)^{m-1}$ over the line.

At each trace zero the ramification index is 2, and at each $K$ zero it is $p$. This includes the two common poles, since over the geometric completed local field all unit factors have the required roots by tame lifting and only a root of the uniformizer is needed. There is no other ramification. Hence the genus $G$ and the number $B_*$ of geometric points removed satisfy
$$
 2G=2+D\left(\frac m2+m(1-1/p)-2\right),\qquad
 B_*=D\left(\frac m2+\frac m p\right).
$$
If $q+1>2G\sqrt q+B_*$, Hasse–Weil supplies a rational point off the deleted fibres. This bound is independent of $n,u,C$. In particular $\sqrt q\ge2G+B_*$ suffices. The result applies even when the log matrix is singular. It bounds the search in $q$ separately for each $p$ and supplies no upper bound on $p$.

## Frequency of full rank

For each fixed $p$ the relative density of good split primes with invertible augmented matrix is
$$
                 \prod_{i=1}^{m-1}(1-p^{-i}).
$$

Let $N_g$ be the splitting field of $g$. Its permutation group on the roots is the full affine group on $\mathbb F_m$. Indeed $E$ and $\mathbb Q(\zeta)$ are disjoint because $E$ ramifies at a prime dividing $W$ different from $m$. Over $E(\zeta)$ the valuation of $\lambda$ at two is prime to $m$ by the [field construction](QuarticTraceUnits.md#fixing-the-field). Thus adjoining $\beta$ gives degree $m$ and translations on the root indices. All multipliers occur by lifting the automorphisms of $\zeta$ over $E$. The traces are distinct, and an automorphism conjugating $E$ replaces $\beta$ by a root of $\lambda^{-1}$, still acting affinely on traces.

Set $N'=N_g(\mu_p)$. Its degree divides $m(m-1)(p-1)$, prime to $p$ here. Consequently $F^\times/F^{\times p}$ injects into $N'^\times/N'^{\times p}$ by taking norms back to $F$. In particular the fundamental units remain independent there.

Each unit defines an equivariant map from the permutation module $\mathbb F_p^m$ to these power classes by sending the basis vectors to its conjugates. The constant vector maps to zero by the norm $\pm1$. Its complementary sum-zero space $V$ is absolutely irreducible. Over an algebraic closure, translations have distinct eigenlines indexed by the nontrivial characters, and the multipliers permute them transitively. An equivariant endomorphism must therefore be scalar. The combined map from $m-1$ copies of $V$ is injective. Otherwise a simple submodule of its kernel would project isomorphically to one copy, and its other projections would be scalars. This would yield a linear relation between the maps on $V$, hence on the full permutation module. Evaluation at the original embedding contradicts unit independence.

Adjoin the $p$th roots of all conjugates of the units to $N'$. This extension is Galois over $\mathbb Q$. By the perfect Kummer pairing its group over $N'$ gives exactly all matrices of $m-1$ columns of sum zero, on identifying $\mu_p$ with $\mathbb F_p$ additively. Outside finitely many exceptions the good split primes are precisely those splitting completely in $N'$. At such a prime Frobenius on the radicals gives the residue symbols $e_{l,i}^{(q-1)/p}$, hence the log columns up to a common nonzero scalar. Conjugation preserves rank by permuting rows and scaling. [Chebotarev's theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6) therefore gives the relative fraction of ordered bases among all tuples of $m-1$ vectors in $V$, as displayed. The ones column complements $V$ since $p\ne m$.

This density is asymptotic. It gives no uniform supply of discriminating primes below the ceiling and no independence of the sets $S_q$ at different primes.
