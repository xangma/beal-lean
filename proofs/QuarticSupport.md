# A forced prime in the square part of a quartic sum

[Research record](../research/results/quartic.md#forced-outside-prime-in-nine-quartic-fields) · [Lean](../lean/QuarticSupport.lean) · [Finite calculation](../scripts/verify_quartic_support.py)

## Statement

Let $V^4+U^a=Z^m$ with pairwise coprime positive bases greater than one, $a\ge3$, $Z$ even, $m=5$ or $7$ and $W=\operatorname{sf}(U^a)<128$. Write $U^a=WY^2$. Then $W\equiv7\bmod8$, $a$ is odd and $U=WD^2$. Let $r$ be the largest prime of $W$.

**At every exponent** there must be a prime $q>17$ with
$$
             q\nmid W,\qquad q\mid D,\qquad r\nmid v_q(D).
$$
For $(m,W)=(5,7)$ we can take $q>23$. In particular this excludes $U$ supported on the primes of $W$ and the primes through 17, even with any additional factors raised to $2r$-th powers. It also excludes squarefree $U$ throughout this range. The [previous exclusions](QuarticTracePower.md#scope) leave only the nine pairs below. For them we prove the stronger statement for
$$
 V^4+WY^2=Z^m,\quad V,Y,Z>0,\quad Z\text{ even},\quad
 \gcd(V,WY)=1,\quad r\mid Y.
$$
The conclusion here is $q\nmid W$ and $r\nmid v_q(Y)$ with the same bound on $q$. For Beal, $Y=W^{(a-1)/2}D^a$ supplies $r\mid Y$, and at the prime obtained $v_q(Y)=a v_q(D)$. Thus also $r\nmid a$.

## The fixed prime and the variable primes

Retain the [trace construction](QuarticTraceUnits.md#fixing-the-field) and the [square classes](QuarticTracePower.md#two-power-conditions-in-one-field) $2t=u x^2$. They apply to the equation with $WY^2$ before any perfect power assumption. In the certified principal field $F$ put
$$
 H=4Z-t^2=-(b-c')^2,\qquad N_{F/\mathbb Q}H=4WY^2,\qquad C=\pi_2^2 .
$$
The order at the unique prime over two is two. At any odd $\ell\mid WY$ different from $m$ there is just one prime of $F$ dividing $H$ over $\ell$, with $e=f=1$. Indeed $b,c'$ are units there and exactly one of the $m$ shifts has $\zeta^i b-\zeta^{-i}c'$ zero on reduction, since $(b/c')^m\equiv1$ and $\ell\ne m$. Counting embeddings into an algebraic closure of the local field gives local degree one. Its order in $H$ is $v_\ell(WY^2)$.

Write $B_0=23$ for $(5,7)$ and 17 otherwise. Collect in a list $\Pi$ a generator of **each** prime with $e=f=1$ over the odd primes through $B_0$ or dividing $W$. This includes all possible choices even when several exist. Above $m$ the verified types are either $(m,1)$ alone or $(1,1),(m-1,1)$. Allow an arbitrary rational factor $m^h$. As $r\nmid m(m-1)$ in the table, choose $h$ modulo $r$ to account for the order at the totally ramified prime or at the prime of index $m-1$. In the latter case the other prime is already in $\Pi$. This handles every order above $m$.

Consequently with fundamental units $e_j$ there is a factorisation
$$
 H=C m^h\prod_j e_j^{n_j}\prod_i\Pi_i^{y_i}\cdot
       \prod_{q\in T} \pi_q^{2v_q(Y)}\cdot z^r, \qquad z\in F^\times, \tag{1}
$$
where $T$ consists of the primes $q>B_0$ outside $W$ dividing $Y$, and $\pi_q$ generates the prime selected by $H$. We may absorb multiples of $r$ in any exponent into $z^r$. This follows by taking the remaining ideal root in the principal field and absorbing the sign since $r$ is odd. All $n,y$ below are over $\mathbb F_r$.

## A linear equation in characteristic r

The replay verifies that above $r$ there is one simple prime of degree one and all other primes have index two. Let $R$ be the product of the factors of $\mathcal O_F/r$ at the latter primes. Its radical has square zero. In $R$ all the factors in (1) are units, including $z$, since $H$ vanishes only at the simple prime above $r$. Put
$$
 d=\operatorname{lcm}\big(m(m-1),\, f_{\mathfrak r}\ (\mathfrak r\mid r)\big),
 \quad P=r^d,\quad N=P-1.
$$
We have $m(r-1)\mid N$ by the checked divisibility in each field. Because $r\mid Y$, in the ring of integers of a field containing $b,c'$ reduced modulo $r$ we have
$b^m=(c')^m=V^2$, a nonzero rational scalar. Thus $b^P=b$, $(c')^P=c'$ and $H^P=H$ by Frobenius. This descends to $\mathcal O_F/r$ since an element of $F$ integral in a larger number field is integral in $F$, applied after division by $r$. Hence $H^N=1$ in $R$.

For a unit $x$ put $\delta(x)=1-x^N$. This lies in the radical by the residue degrees. Since products of two such differences vanish, $\delta(xy)=\delta(x)+\delta(y)$. It kills $r$-th powers and rational units. In the computation, multiplying by $\pi_r^{rN}$ projects onto $R$ in the integral basis, where $\pi_r$ here generates the simple prime over $r$. Its value is zero at the simple factor and one at the others, checked at the full ramification depths.

Use row matrices $A,B$ with rows $\delta(e_j),\delta(\Pi_i)$, and $c=\delta(C)$. Ignoring the outside product for a moment the resulting condition is
$$
                          nA+yB+c=0 . \tag{2}
$$

## Split primes and the outside contribution

At each auxiliary prime $l$ in the table compute the [projective set](QuarticTracePower.md#a-projective-line-at-a-split-prime) $S_l$ with exponent **$r$** and class $(u,C)$. The scalar factor $m^h$ disappears with the constant column. For an $l$-unit $x$ let $d_l(x)$ be the first $m-1$ entries after applying the same inverse augmented unit matrix to the log column of $x$. Thus $d_l(e_j)$ is the $j$th basis vector. Put $D_l$ equal to the rows $d_l(\Pi_i)$. In the absence of the outside product we require
$$
                       n+yD_l\in S_l\quad\text{for all }l. \tag{3}
$$
Zeros of $H$ at a split prime still receive all possible log values.

Write $\nu_q$ for ordinary valuation. For $q\in T$ outside the auxiliary list assign the vector
$$
        v_q=2\big(\delta(\pi_q),(d_l(\pi_q))_l\big)
$$
modulo the joint span of the unit and $\Pi$ rows in the same coordinates. Changing a generator adds only a combination of unit rows, since the sign is an $r$-th power. For each $q\in T$ on the auxiliary list use a separate independent basis vector instead. **The sum $\sum_{q\in T} \nu_q(Y)\,v_q$ is nonzero**. If the sum vanished, the separate coordinates would force the auxiliary-prime terms to have multiplicities divisible by $r$. Absorb these terms into $z^r$. The other outside factors together would then have a vector in the joint span. Adding its coefficients to $n,y$ gives (2) and (3) simultaneously. The computation below contradicts this for every allowed $u$. In particular some $q\in T$ has multiplicity indivisible by $r$ and a nonzero vector. For an auxiliary prime this last condition uses only its separate coordinate.

## Certificate

For each class and $x\in S_1$, $z'\in S_2$, the first two primes and (2) give
$$
 y M=(-c-xA,\ z'-x),\qquad
 M=[B-D_1A\mid D_2-D_1],\qquad n=x-yD_1 .
$$
The script checks a right inverse $J$ by $MJ=I$. Thus only $y=(-c-xA,z'-x)J$ needs testing. It substitutes back and applies (3) at each later prime. The last column gives total survivors across classes after the first two primes and after each additional prime.

| $m$ | $W$ | $r$ | Rational primes under $\Pi$ | Split primes in order | Survivors |
|---|---|---|---|---|---|
| 5 | 7 | 7 | 3,7,13,17,23 | 491,2591,3571,3851,5881 | 764,55,4,0 |
| 5 | 31 | 31 | 3,7,11,13,17,31 | 311,12401,13331,23251 | 14346,23,0 |
| 5 | 71 | 71 | 3,7,11,13,17,71 | 12071,12781,18461,39761 | 1251922,61,0 |
| 5 | 111 | 37 | 3,7,11,13,17,37 | 2221,20129,35521,43291 | 178788,192,0 |
| 7 | 15 | 5 | 3,5,11,17 | 6761,6971,7561 | 1,0 |
| 7 | 47 | 47 | 3,5,7,11,17,47 | 10529,26321 | 0 |
| 7 | 79 | 79 | 3,5,11,13,17,79 | 18803,25439 | 0 |
| 7 | 95 | 19 | 3,5,7,11,13,17,19 | 1217,4789,7867 | 18,0 |
| 7 | 127 | 127 | 3,5,11,13,17,127 | 90679,96013,106681 | 1,0 |

Run `uv run scripts/verify_quartic_support.py --cross-check`. The two split implementations share the field data and agree on every local set. The added matrix calculations use signed 64-bit integers, reduced entries below 127 and inner dimension at most 13, with reduction before the next multiplication. PARI uses exact number-field arithmetic. No exponent range is searched.

## Formal scope and gap

Run `lake build QuarticSupport`. The [Lean file](../lean/QuarticSupport.lean) checks the nine parameter triples and proves Frobenius fixation from the two equal powers, the unit period, the square-zero digit identity on finite products, the pair elimination with a right inverse, removal of contributions in the joint span, extraction of a nonzero contributor and the arithmetic implication for $U^a=WY^2$. The [matrix certificates](../lean/QuarticMatrices.lean) check the nine actual identities $MJ=I$ by kernel reduction and prove recovery for every row. The Python replay compares both matrices in each field with the Lean inputs. The [ramified product lemma](../lean/QuarticRay.lean) proves the square-zero input for units modulo a squared maximal ideal from the residue field size. Run `lake build QuarticMatrices QuarticRay` to check both. The main algebraic theorems are parametric. In particular, the implication from zero class to membership in the span and the exact local memberships are hypotheses of the formal sieve. The trace and ideal construction, identifying the residue rings, deriving the matrix entries from the fields, and rejecting the individual finite sets are written or computational inputs. The full nine-field theorem has no end-to-end Lean proof here.

The earlier cutoff of 499 still applies with unrestricted support. This result removes it for the indicated restricted family. With arbitrary support a prime outside the table can contribute a new independent column. Even for $(5,7)$ the first four split primes allow four vectors when 23 is admitted. The fifth eliminates them. The [ray class construction](QuarticRay.md) shows that a single outside prime can supply arbitrary tested characters even when it is required to split in the auxiliary field for the square conditions.
