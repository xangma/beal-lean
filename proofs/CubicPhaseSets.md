# How many cubic phases can help in one comparison?

[Research record](../research/results/phase.md#cancellation-of-larger-cubic-phase-sets) · [Triple comparison](CubicTriple.md) · [Checks](../scripts/verify_cubic_phase_sets.py)

Use the [same surviving exponent-23 branch](CubicTriple.md#an-inequality-from-three-phases), with $P=8388607$, $H_i=\log V_i$, $T_i=H_i/23>100000$, $X_i=a_i\log P/3$, $D_i=H_i-X_i$ and distinct phase labels $k_i$ modulo 23. Set aside the [at most one candidate](CubicCrossPhase.md#one-candidate-in-a-common-size-interval) with $H_i\le46X_i/19$. Thus $D_i>13.5T_i$ throughout. Index any subset in increasing height order.

## The product comparison

For nonzero integers $r_i$ on this subset satisfying $\sum r_i=0$, $\sum r_i k_i\equiv0\pmod{23}$ and $n=\sum |r_i|\le10$,
$$
                D_1+\min_i X_i\le\sum_i |r_i|T_i+n.                  \tag{1}
$$
For four candidates, only lengths four and six can add restrictions to the earlier pair bounds. Both do so on formal weights. For five or more candidates, even dropping the $+n$ cannot improve those bounds at this direct cost.

Indeed the [pair theorem](CubicPairTrace.md#pair-obstruction) gives for every $i<j$
$$
 D_i+3\min(X_i,X_j)<6(T_i+T_j)+\log2,
 \qquad T_j>5T_i/4.                                                 \tag{2}
$$
Here $D_j>13.5T_j$ cannot be the smaller error exponent in that theorem. In particular $D_j-D_i>1.5T_j-\log2$.

To extend the triple proof the only new issue is the nonvanishing of $\prod u_i^{r_i}-1$ for more than three terms. With $t_i=\theta h_i^{23}/V_i$, $|t_i|=e^{-D_i}$, put $F(t)=\log(1+t)-\log(1+\zeta t)$ as in the [nonvanishing step](CubicTriple.md#why-cancellation-is-nonzero). For $|t|<1/100$ the linear coefficient has modulus $\sqrt3$ and the remaining series has modulus at most $2|t|^2/(1-|t|)$. Thus $|t|\le|F(t)|\le3|t|$. The first term $r_1 F(t_1)$ dominates all others together since $|t_j|/|t_1|<2e^{-100}$ and $27\cdot2e^{-100}<1$. The sum also has modulus below $20/99$, so cannot lie in $2\pi i\mathbb Z$. Raising the product to power 23 proves the required nonvanishing. The [product formula estimates](CubicTriple.md#savings-at-all-embeddings) depend only on $n$ and the two cancellations. They give (1).

## Why the cost stops helping

Every ordered triple obeys $T_3>(85/24)T_1$. If $X_1\le X_2$, use $T_2>(17/6)T_1$ by the [ordered exponent gap](CubicPairTrace.md#pair-obstruction), then $T_3>5T_2/4$. If $X_1>X_2$, (2) gives
$$
 3X_2<6T_2-7.5T_1+\log2,
 \qquad
 6T_3>15T_2+2.5T_1+3\min(X_2,X_3)-(4/3)\log2.
$$
The last two terms together are positive because $a_i\ge70$. Hence $T_3>(5/2)T_2+(5/12)T_1>(85/24)T_1$.

Write $u=5/4$, $v=17/6$, $w=85/24$. With five or more terms the direct cost is at least
$$
 T_1+(1+u+w+uw)T_2>6(T_1+T_2)>D_1+\min_i X_i,
$$
using the triple bound on $T_2,T_3,T_4$ and (2). With four terms at length eight or ten, the cost is at least $4T_1+2T_2+T_3+T_4$. Indeed the last three weights sum to at least four since each individual weight is at most half the length. The last two sum to at least two. Now use increasing heights.

* If $X_1\le X_2$, the cost exceeds $[4+(2+u+w)v]T_1>23T_1\ge D_1+\min_i X_i$.
* Otherwise it exceeds $(4+5/12)T_1+(2+5/2+w)T_2>6(T_1+T_2)$ by the stronger triple bound above.

The same cost comparisons hold at greater lengths without requiring any further nonvanishing result. They concern this leading gain and direct sum of heights only.

## Four candidates can add a restriction

For example, suppose four phases can be paired with equal sums modulo 23. The weights $1,1,-1,-1$ in that pairing have length four. If $X_1=\min X_i$ and $X_2\le X_3$, then
$$
  23T_1\le T_1+T_2+T_3+T_4+4,\qquad
  T_2<6T_3/17,\quad T_3<4T_4/5.
$$
Consequently $T_4/T_1>10.56$.

The following exact decimal weights are normalized by $T_1$. They each satisfy (2), the finite difference and finite interpolation inequalities, and all length-at-most-ten triple bounds. Take common ideal norm one in the pair test.

| Phases | Heights $T/T_1$ | $X/T_1$ | Four weights | Leading cost divided by $T_1$ |
|---|---|---|---|---|
| $1,2,6,5$ | $1,2.85,8.10,10.30$ | $.01,.01,76,.01$ | $1,-1,1,-1$ | 22.25 |
| $1,2,10,8$ | $1,2.85,3.60,10.30$ | $.01,26.9,.01,.01$ | $2,-2,1,-1$ | 21.6 |

The left side in each is 23 after normalization, and $n/T_1<0.0001$. The second row has no length-four relation on all four phases. The [replay](../scripts/verify_cubic_phase_sets.py) enumerates the relations. For the [interpolation bound](CubicCrossPhase.md#a-pair-inequality), either $X_j\le T_i$ or $7X_i<23T_i$, enough since $k\le5n+4\le7n$ in its notation.

Finally assign all 22 distinct nonzero phases $a_i=70$, $T_i=10^6\cdot100^{i-1}$ as abstract weights, with common ideal norms one. The pair and finite inequalities hold directly. The gain in (1) on any subset with at least two indices is $23$ times the smallest $T$, whereas the cost is at least the largest $T$, at least 100 times the smallest. Thus these inequalities alone leave the count 22 possible. None of the real-weight controls assert the existence of any integral candidate.
