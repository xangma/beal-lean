# A perfect power in the quartic trace field

[Ramified prime record](../research/results/quartic.md#ramified-exponent-in-quartic-sums) · [Power test record](../research/results/quartic.md#perfect-powers-in-nine-quartic-trace-fields) · [Replay](../scripts/verify_quartic_power.py) · [Second finite-field calculation](../scripts/check_quartic_projection.py)

**Subsequent result.** [Elliptic Chabauty](QuarticChabauty.md) excludes $W=7,111$ for $m=5$ with arbitrary positive $Y$. The [rank-three argument](QuarticRankThree.md) classifies $W=31,71$ and completes the quintic Beal exclusions for $W<128$ with even target. The [septic descent](QuarticSeptic.md), [rank-three comparison](QuarticSecond.md) and [dyadic descent](QuarticDyadic.md) now exclude every $W<128$ for $m=7$ in the same setting.

## Scope

Consider positive pairwise coprime bases $V,U,Z>1$ with
$$
                 V^4+U^a=Z^m,\qquad Z\text{ even},\quad m\ge5\text{ prime}.
$$
Write $U^a=WY^2$ with $W$ squarefree. Necessarily $W\equiv7\pmod8$, so $a$ must be odd. For $a\ge3$, $U=WD^2$ and $Y=W^{(a-1)/2}D^a$. In particular $W\mid Y$.

**There are no solutions at any height** for the following parameters.

* For $m=5,7$ and $W<128$, it suffices that $a$ have a prime divisor at most 499.
* For $m=5,7$ in that range, the only pairs left open by this sieve for unrestricted $a\ge3$ are $m=5$ with $W=7,31,71,111$ and $m=7$ with $W=15,47,79,95,127$.
* The [previous unit proof](QuarticTraceUnits.md#exclusions) already covers $m=11,13$ with $W<128$ and $m=17$ with $W<64$ for all $a\ge3$.

These ranges cover 67 parity-compatible pairs. The [unit and prime tests](QuarticTraceSupport.md#new-exclusions-and-checks) left 14 of them open without using the power condition on $WY^2$. The next argument removes five. A second argument uses two different powers in the same degree-$m$ field for the other nine.

## A prime dividing the squarefree part

More generally suppose $m\mid W$, $j=h(E)$ for $E=\mathbb Q(s)$ with $s^2=-W$, and $a\ge3$. Choose $\omega=(A+ds)/2$ generating $\mathfrak p^j$ at one of the primes over two. Thus $A,d$ are odd and $A^2+Wd^2=2^{j+2}$. Orient $f=V^2\pm Ys$ to have valuation one at $\mathfrak p$. By the [ideal identity](QuarticTraceSupport.md#how-many-fields-need-to-be-tested),
$$
         f^j=\lambda y^m,\qquad \lambda=\omega/\bar\omega,\quad y\in E.
$$
Indeed the ideal remaining after division by $\lambda$ is the $m$th power of a principal ideal because $j$ kills every ideal class. The sign unit can be absorbed into $y^m$. This step does not require $m\nmid j$.

**Necessarily $m\mid d$.** Work modulo $m$ in the ring of integers localized at the prime over $m$. The quotient is $\mathbb F_m[s]/(s^2)$ since $m\mid W$. Here $f\equiv V^2$ is a nonzero scalar since $m\mid Y$ and $m\nmid V$. Also $y$ is a unit and $y^m$ is a scalar in this quotient. Therefore $\lambda$ must be a scalar. Its coefficient of $s$ is $2d/A$ modulo $m$, with $A$ invertible.

| $m$ | $W$ | $j$ | $A$ | $d$ |
|---|---|---|---|---|
| 5 | 15 | 2 | 1 | 1 |
| 5 | 55 | 4 | 3 | 1 |
| 5 | 95 | 8 | 13 | 3 |
| 7 | 7 | 1 | 1 | 1 |
| 7 | 119 | 10 | 55 | 3 |

All five fail. The replay uses the previous reduced-form calculation of $j$. Odd $A,d$ and the norm identity ensure the chosen element generates the indicated power of one prime over two.

## Two power conditions in one field

For the nine other pairs $m\nmid jW$. Fix a prime divisor $p$ of $a$ with $5\le p\le499$ and $p\ne m$. Keep $U^a$ unchanged. We need only $p\mid a$. Use the [trace field construction](QuarticTraceUnits.md#fixing-the-field)
$$
 b^m=f,\quad c'=Z/b,\quad t=b+c',\quad F=\mathbb Q(t),
 \quad \beta=b^j/y,\quad T=\beta+\beta^{-1},\quad X=2^c T,\quad c=\lceil j/m\rceil .
$$
The fixed monic defining polynomial for $X$ is $g$ from that construction. The replay uses [PARI's full certification](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html#bnfcertify) for each $F$. It verifies class number one and a system of fundamental units $e_1,\ldots,e_{m-1}$. The torsion is $\{\pm1\}$ because $F$ is totally real. Write $\pi_2$ for a generator of the unique prime over two.

We will show that for a finite list of pairs $(u,C)$ determined before any auxiliary prime is chosen there must be $r,z\in F^\times$ and **one global vector** $n\in\mathbb F_p^{m-1}$ with
$$
           2t=u r^2,\qquad H=4Z-t^2=C z^p\prod_{i=1}^{m-1}e_i^{n_i}.   \tag{1}
$$
Representatives of $n_i$ differing by $p$ are absorbed into $z$. These conditions are simultaneous.

For the first equation use the [orders of the trace](QuarticTraceUnits.md#the-finite-symbols). At two $2t$ has integral order $m+1$ since $v_2(b)=1/m$ and $v_2(c')=v_2(Z)-1/m$. At odd primes all orders are even except when $m\mid V$, in which case exactly two primes above $m$ have odd orders. Call these $Q,R$ with ramification indices $1,m-1$, both of residue degree one. In that case include their generators $\pi_Q\pi_R$ in $u$. Otherwise start with 1. Multiply by each possible sign and each squarefree product of the fundamental units. Keep all choices with the real signs of one of the [previous surviving shifts](QuarticTraceUnits.md#the-order-of-the-real-signs) for the appropriate $m\mid V$ case. This is exhaustive by principality of the remaining ideal square root.

For the second equation, $H=-(b-c')^2$ is integral and
$$
                  N_{F/\mathbb Q}(H)=-(f-\bar f)^2=4U^a.
$$
Indeed the product of $\xi^i b-\xi^{-i}c'$ over the $m$ indices is $b^m-(c')^m$ for a primitive $m$th root $\xi$. The prime at two has order two in $H$. For any odd $q\mid U$ different from $m$, only one conjugate of $H$ has positive $q$-adic valuation. Both $b,c'$ are units and $(b/c')^m\equiv1$. Exactly one shift gives $\xi^{2i}b/c'\equiv1$ since the roots remain distinct. Thus the selected prime of $F$ has local degree one and order $a v_q(U)$, a multiple of $p$.

If $m\nmid U$ this proves the second equation with $C=\pi_2^2$. If $m\mid U$, write $l=v_m(Y)=a v_m(U)/2\ge3$ since $m\nmid W$. In a completion of $E$ above $m$ we have $v_m(f/\bar f-1)=l$. By Hensel lifting, one $m$th root has distance from one of valuation $l-1$ and all the others have valuation $1/(m-1)$ for the difference from one. For the first assertion lift at 1 and use the binomial expansion. For the others use the Eisenstein polynomial of $\xi-1$. Consequently the valuations of conjugates of $H$ are $2l-2$ once and $2/(m-1)$ otherwise. The unique first embedding gives a degree-one prime and there must be at least two primes. For the nine fields the script verifies either a single prime or exactly $Q,R$ with indices and degrees as above. Only the latter case is possible here. The integral orders are $a v_m(U)-2$ at $Q$ and 2 at $R$. Therefore allow
$$
                     C=(\pi_2\pi_R/\pi_Q)^2
$$
when this decomposition occurs and $m\nmid V$. The remaining ideal is a $p$th power, so (1) follows by principality and oddness of $p$.

## A projective line at a split prime

Let $k$ be the inverse of $j$ modulo $m$, $1\le k<m$. Then $b=\beta^k(A_1+B_1s)$ with $A_1,B_1\in\mathbb Q$, since $b/\beta^k=y^k/f^{(jk-1)/m}$. Conjugation gives
$$
 Z=A_1^2+WB_1^2,\qquad t=L A_1+M B_1,\qquad
 L=\beta^k+\beta^{-k},\quad M=s(\beta^k-\beta^{-k}).
$$
For exact computation $L=D_k(T,1)$ and $M=-WAd P_k(T)/(2^j P_m(T))$, where $P_0=0,P_1=1,P_{i+1}=T P_i-P_{i-1}$. This follows by taking the ratio of the differences of powers at $k$ and $m$ and using $\beta^m=\lambda$.

Choose an odd prime $q\nmid mW$, $q\equiv1\pmod p$, with $m$ distinct roots of $g$ modulo $q$, avoiding all denominators used. Each root gives a degree-one reduction of $F$. At all primes over $q$, $b$ is integral and $\beta$ is a unit. Thus $A_1,B_1$ are $q$-integral since $q\nmid2W$. They cannot both vanish modulo $q$, for then $q\mid Z$ and $f$ would vanish at every prime over $q$, contrary to primitivity.

Test every $(A':B')\in\mathbb P^1(\mathbb F_q)$. Let $t_i'=L_i A'+M_i B'$ and $H_i'=4((A')^2+W(B')^2)-(t_i')^2$ in the $m$ reductions. The actual $t_i,H_i$ are these residues scaled by one common nonzero scalar and its square, respectively.

* At nonzero $t_i'$, all ratios $t_i'/u_i$ must have the same quadratic character. The common scalar absorbs the factor two. A zero imposes no test.
* Take discrete logs modulo $p$ at nonzero $H_i'/C_i$. The resulting column must be the matrix of unit log columns times $n$ plus a constant column accounting for the scalar. At a zero we allow **every** log value. At most one component vanishes, checked for every direction.

Use primes where adjoining the all-ones column makes the matrix invertible. Its inverse recovers the $m-1$ unit exponents and a last, disposable scalar coordinate. For each fixed $(u,C)$ intersect the resulting sets of exponent vectors over the chosen primes. Although the projective direction and scalar may vary at every prime, $n$ must belong to the intersection by (1).

## Exact replay and endpoints

Run `uv run scripts/verify_quartic_power.py --cross-check`. The main calculation uses a checked primitive root table and the chart $(1:x)$ plus its omitted point. The second calculation uses $(x:1)$ and its omitted point, a table of nonzero squares, Euler's criterion for class representatives, the $(q-1)/p$ power map and row reduction on differences from the last coordinate. It compares the entire set of vectors for each pair of classes at each selected prime. The calculations share the certified number fields and the algebraic reduction. All vectorized modular arithmetic uses signed 64-bit integers. The search has $q<3\cdot10^6$, and the largest unreduced quadratic expression is bounded by $4(1+127q^2)+q^2<2^{63}$. Matrix products have dimension at most seven and entries reduced modulo $p$ or differences of such entries.

| $m$ | $W$ | Pairs $(u,C)$ tested | Prime projections for 43 exponents | Largest $q$ |
|---|---|---|---|---|
| 5 | 7 | 1 | 92 | 165569 |
| 5 | 31 | 1 | 94 | 159161 |
| 5 | 71 | 2 | 95 | 188711 |
| 5 | 111 | 1 | 90 | 155009 |
| 7 | 15 | 1 | 87 | 842311 |
| 7 | 47 | 2 | 86 | 258119 |
| 7 | 79 | 1 | 86 | 326171 |
| 7 | 95 | 6 | 87 | 344987 |
| 7 | 127 | 1 | 86 | 741509 |

All 387 cases through 199 give empty intersections for every allowed pair. The two implementations agree on all 803 projections covering 42,424,786 projective directions before multiplication by the number of class choices. This computation enumerates residues, with no bound on the bases.

## Extension through 499

Run `uv run scripts/verify_quartic_range.py --cross-check` with the [recorded primes and counts](../data/quartic_power_211_499.json). This covers all 49 primes from 211 to 499 in each field, completing 92 distinct prime labels per field together with the first run. Both finite-field implementations agree on the entire local sets for 886 more projections, covering 171,091,622 directions.

| $m$ | $W$ | Projections | Largest $q$ |
|---|---|---:|---:|
| 5 | 7 | 98 | 680209 |
| 5 | 31 | 101 | 505201 |
| 5 | 71 | 98 | 1437959 |
| 5 | 111 | 99 | 707981 |
| 7 | 15 | 98 | 1611079 |
| 7 | 47 | 98 | 1923293 |
| 7 | 79 | 98 | 1208521 |
| 7 | 95 | 98 | 1359329 |
| 7 | 127 | 98 | 1394177 |

Every one of the 441 cases has a two-prime exclusion. In 437 the first two primes suffice. For $m=5$ with $(W,p)=(31,211),(31,251),(31,379),(111,251)$ the first two leave one vector each. In all four cases the first and third alone have empty intersection. The [size estimates](QuarticProjectionBounds.md) explain the small local sets. A [second approach](QuarticExponentPlace.md) also excludes each of these 441 cases with one suitably chosen split prime together with the prime $p$ itself.

## Endpoints and remaining cases

If $p=m$, write $Z^m+(-U^{a/m})^m=(V^2)^2$ and apply [Darmon–Merel, Main Theorem (2)](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2). For $3\mid a$ and $m=5$, apply [Siksek–Stoll, Theorem 1.1](https://arxiv.org/pdf/1103.1979#page=2) with signed fifth base $-Z$. For $3\mid a$ and $m=7$, the positive nonzero triples in [Poonen–Schaefer–Stoll, Theorem 1.1](https://arxiv.org/pdf/math/0508174#page=1) have odd seventh base, whereas $Z$ is even. Thus the smaller and repeated prime cases are covered separately.

The sieve gives no upper bound on $p$. The nine pairs for which all prime factors of $a$ exceed 499, odd $Z$, and other ranges of $m,W$ are outside this exclusion.
