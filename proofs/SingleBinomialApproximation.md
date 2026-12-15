# What one large candidate would approximate

[Research record](../research/results/binomial.md#small-targets-for-one-binomial-ratio) · [Two-candidate gap](BinomialHeightGap.md) · [Height question](../research/results/abc.md#uniform-height-for-binomial-difference-units)

Use the [binomial classes](BinomialHeightGap.md#binomial-classes) with $T$ the actual prime support of $N$, $m>k$ prime and $A\notin K^{\times m}$. Write $d=\log\operatorname{rad}N$, $G=d+\log k$, $b=[K:\mathbb Q]$, $S$ for infinity and the places over $N$, and $\lambda_v=[K_v:\mathbb Q_p]/b$ for $v\mid p$.

**Reduction.** There exist $y\in K^\times$ and $\beta$ of degree exactly $m$ over $K$ with
$$
 \beta^m=y^m/A\in K,\quad h(\beta)\le4G,\quad
 |h(w)-m h(y)|\le4mG+\log2 .
$$
At each $v$ take all roots in an algebraic closure of the completion. Put
$$
 L(y,\beta)=\sum_{v\in S}\lambda_v
 \max_{\eta^m=\beta^m}\log^+|1-y/\eta|_v^{-1}.
$$
Then
$$
 h(w)-\log(16m)\le L(y,\beta)\le h(w)+\log(12m).                   \tag{1}
$$
In particular the target height is bounded independently of $H$ and $m$. The conjugate approximated may change from place to place.

## Choosing a small target

Write $(A)=I^m E$ with $I$ a fractional ideal and $E$ integral with exponents between zero and $m-1$. The valuation calculation in the linked proof gives support of $E$ over $k$, so $\mathrm N E\le k^{bm}$. At each infinite place use a disk of radius
$$
 2|\Delta_K|^{1/(2b)} |A|_v^{1/m}.
$$
The field is totally imaginary. With ordinary complex area the product of disks has volume
$\pi^{b/2}2^b\sqrt{|\Delta_K|}\,\mathrm N I\,(\mathrm N E)^{1/m}$.
This exceeds $2^b$ times the covolume $2^{-b/2}\sqrt{|\Delta_K|}\,\mathrm N I$ of $I$. Thus [Minkowski's theorem and the fractional ideal covolume, Theorem 14.13 and Corollary 14.17](https://math.mit.edu/classes/18.785/2025/LectureNotes14.pdf#page=3) supply a nonzero $y\in I$ inside the disks. The factor $2^{-b/2}$ converts the normalized complex measure to ordinary area.

Take $\beta^m=y^m/A$. The denominator ideal of $\beta^m$ divides $E$ because $(y)I^{-1}$ is integral. Dividing the height of $\beta^m$ by $m$ gives
$$
 h(\beta)\le\log2+\frac{\log|\Delta_K|}{2b}+\log k\le4G
$$
by the [discriminant bound](BinomialHeightGap.md#binomial-classes). The missing root forces degree $m$ by taking norms and using Bézout if the degree were smaller. Finally $|h(A)-m h(y)|\le m h(\beta)$ and $|h(A)-h(w)|\le\log2$ by the fractional linear map and its inverse.

## Local precision

For a finite place with $|w|_v>1$, $|1-A|_v\le1/|w|_v$. Choose $t$ closest to one among the roots of $X^m=A$. For each $\xi^m=1$, $|t-\xi|_v\ge|t-1|_v$, hence $|t-\xi|_v\ge|1-\xi|_v$. Factoring $t^m-1$ yields
$$
 |1-A|_v\ge |1-t|_v |m|_v .
$$
Every such $t$ equals $y/\eta$ for one of the allowed $\eta$. At infinity when $|w|_v\ge16$, $|1-A|_v\le2/(|w|_v-1)$, so the principal logarithm has modulus at most $4/(|w|_v-1)$. Taking $t=\exp((\log A)/m)$ gives $|1-t|_v\le16/|w|_v$. For smaller $|w|_v$ at infinity allow loss $\log16$. Since all of $h(w)$ is supported on $S$, summing proves the lower bound in (1).

Conversely when $|1-t|_v<1$ at a finite place, $|1-A|_v\le|1-t|_v$. At infinity, either $|1-t|_v\ge1/m$ or factoring $1-t^m$ gives $|1-A|_v\le3m|1-t|_v$ by $(1+1/m)^{m-1}<3$. Thus $L\le h(1-A)+\log(3m)\le h(w)+\log(12m)$.

## What saving would suffice

The elementary upper estimate has leading coefficient $m$ on $h(y)$. It would suffice to show, on these inputs, for effective absolute $C,c>0$,
$$
 L(y,\beta)\le (m-1)h(y)+\exp(C k^c d+C\log m).
$$
Indeed (1) then bounds $h(y)$ by the error plus $4mG+\log(32m)$. Recover $h(w)$ by the reduction and use $\log H\le k h(w)+\log2$. For the original three powers this gives the [desired height rate](BinomialDifferenceUnits.md#the-quantitative-question). Conversely that height rate would bound $L$ itself at the allowed scale, so this reformulation leaves the main difficulty intact. The [gap proof](BinomialHeightGap.md) needs a second point. Here the missing estimate must apply even to one approximation.
