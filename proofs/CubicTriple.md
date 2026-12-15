# Comparing three cubic phases at 23

[Record](../research/results/phase.md#cancellation-of-three-cubic-phases) · [Pair theorem](CubicPairTrace.md) · [Replay](../scripts/verify_cubic_triple.py)

## An inequality from three phases

Use three distinct candidates on the [surviving branch](CubicPairTrace.md#pair-obstruction), with
$$
 P=8388607,\quad \theta=\sqrt[3]P,\quad j_i\ge1,\quad a_i=1+69j_i,
 \quad h_i=\pm P^{j_i},\quad V_i^3+Ph_i^{69}=Z_i^{23},
$$
where $V_i,P,Z_i$ are positive and pairwise coprime for each $i$. Assume
$(1+\theta)c_i^{23}=V_i+h_i^{23}\theta$, $c_i\in\mathbb Q(\theta)$, $2N(c_i)=Z_i$,
$H_i=\log V_i>2.01X_i$, $X_i=a_i\log P/3$, $T_i=H_i/23$ and $T_1\le T_2\le T_3$.
The [finite certificates and ratio estimates](CubicCrossPhase.md#common-finite-roots) give $T_i>100000$.
Write $k_i\bmod23$ for the [phase](CubicPadeInfinity.md#one-phase-determines-all-embeddings) called $t$ there. These are distinct by [uniqueness per phase](CubicPhaseUniqueness.md#uniform-decision).

For every nonzero integer vector $r$ satisfying
$$
       \sum r_i=0,\qquad \sum r_i k_i\equiv0\pmod{23},
       \qquad n=\sum |r_i|\le10,
$$
one has
$$
 \boxed{\min_i(H_i-X_i)+\min_i X_i\le\sum_i |r_i| T_i+n.}            \tag{1}
$$
There is always such a vector. Put $k=(k_3-k_1)/(k_2-k_1)$ modulo 23. Write $r=(-x-y,x,y)$ and reverse signs to take $y>0$. No component vanishes by distinctness. Each has magnitude at most 5 since the sum is zero. Checking $-5\le x\le5$, $1\le y\le5$ with $x+ky\equiv0$ gives minimum lengths $4,6,8,10$ for respectively $3,6,6,6$ of the 21 ratios. Length four corresponds to a three-term arithmetic progression in some order modulo 23.

## Why cancellation is nonzero

Let $\zeta=\exp(2\pi i/3)$, $\sigma\theta=\zeta\theta$ with $\sigma\zeta=\zeta$, $u_i=c_i/\sigma c_i$ and $R=\prod u_i^{r_i}$. Put $t_i=\theta h_i^{23}/V_i$ and $D=\min_i(H_i-X_i)$. The real $t_i$ are distinct by coprimality and the equation, and $|t_i|\le e^{-D}<1/100$. If $R=1$, raising to the power 23 and cancelling the common ratio gives
$$
 \sum r_i F(t_i)\in2\pi i\mathbb Z,\qquad F(t)=\log(1+t)-\log(1+\zeta t)
$$
using logs near one. The sum has modulus at most $20/99$, hence vanishes. As $\sum r_i=0$, the three complex values must be collinear. But
$$
 F'(t)=\frac{1-\zeta}{(1+t)(1+\zeta t)}
$$
has positive real part, and its argument decreases strictly with derivative $-\operatorname{Im}(\zeta)/|1+\zeta t|^2$. The imaginary coordinate as a function of the real coordinate is strictly concave. This excludes collinearity.

## Savings at all embeddings

At every infinite embedding the common factor and phase cancel in $R$ by the [phase formula](CubicPadeInfinity.md#one-phase-determines-all-embeddings). The offsets there are the same multiple of $k_i$ for all three candidates. What remains is an exponential whose exponent has modulus at most
$$
              \frac{2n}{23}\frac{100}{99} e^{-D}.
$$
This follows by bounding both logarithms for each candidate by $|t_i|/(1-|t_i|)$. Since $n\le10$ and $e^{-D}<1/100$, $|R-1|\le e^{-D}$ by the exponential series.

At every place above $p=47,178481$ the [common finite root](CubicCrossPhase.md#common-finite-roots) cancels by $\sum r_i=0$. The remaining factors are units differing from one by at most $p^{-a_i/3}$. Their product with the indicated integer powers therefore earns at least $\min_i X_i$ in total negative log over those places with standard product formula weights. At all other finite places the cost is at most $\sum |r_i|h(u_i)$ since the absolute logarithmic height is invariant under inversion. As $h(u_i)<T_i+1$, the product formula on $R-1\ne0$ gives (1).

## Spacing for arithmetic progressions

Set aside the [at most one candidate](CubicCrossPhase.md#one-candidate-in-a-common-size-interval) with $H\le(46/19)X$. If three remaining phases form an arithmetic progression modulo 23 in any order, then
$$
                         \boxed{H_3/H_1>5.27.}                          \tag{2}
$$
Put $A=T_2/T_1$, $B=T_3/T_1$, $x_i=X_i/T_1$, $\eta=10^{-5}$. Every remaining $H_i-X_i>13.5T_i$. For $i<j$ the second term $H_j-X_j$ cannot be the minimum in the [pair inequality](CubicPairTrace.md#pair-obstruction), since $13.5T_j>6(T_i+T_j)+\log2$. Thus $D=H_1-X_1$ and
$$
             6T_j>17T_i-X_i+3\min(X_i,X_j)-\log 2.
$$
Also $A<4B/5$ by the preceding pair gap. The progression weights are a permutation of $(1,-2,1)$, so (1) implies $D/T_1\le1+A+2B+10\eta$.

* If $x_1\le x_2$, the first pair gives $2x_1<6A-17+\eta$. Hence $D/T_1>31.5-3A-\eta$. Substituting $A<4B/5$ rules out $B\le5.27$.
* If $x_1>x_2$, the first pair gives $3x_2<6A-7.5+\eta$ since $x_1<9.5$. The second pair gives $B>2.5A+5/12-\eta$. With $D/T_1>13.5$ this again rules out $B\le5.27$.

## What this adds to the pair bounds

For a control on inequalities alone take normalized real weights
$$
   (T_i/T_1)=(1,1.4,4),\qquad (X_i/T_1)=(9.4,0.05,0.05).
$$
With common ideal norm one, these pass the pair trace, common finite difference and finite interpolation inequalities for all sufficiently large $T_1$. The last follows since $X_j<T_i$ for $i<j$. The left side of (1) divided by $T_1$ is 13.65. At $k=2$ the minimum leading cost is 7.8. At $k=7$ it is 19.8. Thus the triple inequality detects configurations missed by those pair bounds and leaves others. The control uses real weights only and supplies no integral candidates. The absolute ceiling of 22 is unchanged.
