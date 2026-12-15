# A unit test in a fixed real trace field

[Research record](../research/results/quartic.md#unit-obstruction-in-even-quartic-sums) · [Certificates](../data/quartic_trace_units.json) · [Replay](../scripts/verify_quartic_trace_units.py) · [Trace square classes](QuarticTraceSquares.md)

## Exclusions

Let $V,Y,Z$ be positive integers, $Z$ even, $W$ positive and squarefree, and $\gcd(V,WY)=1$. Consider
$$
                         V^4+WY^2=Z^m.                                \tag{1}
$$
There are **no solutions**, at any height, for the following pairs.

| Prime $m$ | Excluded $W$ |
|---|---|
| 5 | 23, 39 |
| 7 | 23, 31, 39, 55, 103, 111 |
| 11, 13 | every squarefree $W<128$ |
| 17 | every squarefree $W<64$ |

Indeed $V,W,Y$ are odd, so $W\equiv7\pmod8$. For Beal take $WY^2=U^a$ and $W=\operatorname{sf}(U^a)$, the squarefree part modulo squares. The proof allows arbitrary positive $Y$, including 1. No assumption on the prime factors of $Z$ other than evenness is needed. In particular we allow $m\mid V$.

The [earlier class group quotient](QuarticTraceSquares.md#a-class-group-consequence-at-deep-even-targets) came from an unramified extension of a larger field when $8\mid Z$ and $m\nmid V$. Here the same square root defines a quadratic character in a totally real field of degree $m$. Its prescribed signs at infinity must be compatible with every global unit. We can test this directly, even when there is ramification at two or $m$.

## Fixing the field

Take $E=\mathbb Q(\sqrt{-W})$, $j=h(E)$ and assume $m\nmid j$. For each tested pair the replay finds positive odd integers $a,d$ with $a^2+Wd^2=2^{j+2}$. Then
$$
 \omega=(a+d\sqrt{-W})/2,\qquad \lambda=\omega/\bar\omega,
 \qquad \lambda+\lambda^{-1}=(a^2-2^{j+1})/2^j.
$$
Two splits in $E$ and $(\omega)=\mathfrak p^j$ for one of its primes, since the norm is $2^j$ and the trace is odd. The class number is computed by counting [reduced forms](https://math.mit.edu/classes/18.785/2021fa/ProblemSet9.pdf#page=8) of fundamental discriminant $-W$. These have $|B|\le A\le C$, $4AC=B^2+W$, $B\ge0$ on either equality, and $3A^2\le W$.

Choose $f=V^2\pm Y\sqrt{-W}$ so $v_{\mathfrak p}(f)=1$. Indeed $f+\bar f=2V^2$ and $f\bar f=Z^m$ give the two orders $1,mv_2(Z)-1$ at $\mathfrak p$. Away from two the conjugate factors are coprime by primitivity. Thus $(f^j/\lambda)$ is an $m$th power of an ideal. Its ideal root is principal since $m\nmid j$, and the only units of $E$ are $\pm1$. Hence
$$
              f^j=\lambda y^m,\qquad y\in E,\quad y\bar y=Z^j.
$$

Choose $b^m=f$, put $t=b+Z/b$ and $\beta=b^j/y$. We have $\beta^m=\lambda$, $|\beta|=1$ and $|b|=\sqrt Z$. The fields $E(b)$ and $E(\beta)$ coincide by Bézout and have degree $m$ over $E$ by the valuation at $\mathfrak p$. Both $t$ and $\beta+\beta^{-1}$ generate the same real subfield $F$ of degree $m$. Each is fixed by complex conjugation, and the original generators are at most quadratic over their respective real traces (also $E\subseteq\mathbb Q(b),\mathbb Q(\beta)$). All trace conjugates are real. With $c=\lceil j/m\rceil$, $X=2^c(\beta+\beta^{-1})$, the two monic defining polynomials are
$$
 D_m(t,Z)=2V^2,\qquad
 g(X)=D_m(X,2^{2c})-(a^2-2^{j+1})2^{mc-j}=0.
$$
Here $D_m(u+v,uv)=u^m+v^m$. Thus the field used for the unit test depends only on the given pair and the fixed choice of $\omega$.

## The order of the real signs

Write $\lambda=\exp(2\pi i u)$ with $0<u<1/2$, using the positive imaginary square root in $\omega$. Label embeddings by $i=0,\ldots,m-1$ according to $\beta_i=\exp(2\pi i(i+u)/m)$ over the chosen embedding of $E$. In increasing order of $X$ these indices are sorted by **decreasing** $\min(4i+1,4m-4i-1)$. Indeed the distances $\min(i+u,m-i-u)$ never tie for $0<u<1/2$, so take $u=1/4$.

For some shift $s$ modulo $m$, the corresponding conjugate of $b$ has argument
$$
          (\arg f+2\pi k)/m,\qquad k\equiv j^{-1}i+s\pmod m,
          \quad 0\le k<m.
$$
This follows from $b^j=y\beta$ under each embedding. Since $|\arg f|<\pi/2$ and $m$ is odd, $2t$ is negative precisely for $m<4k<3m$. For each shift and each test unit $e$ multiply the signs of $e$ in those embeddings. This is the product of the real Hilbert symbols $(2t,e)_v$.

## The finite symbols

By [Hilbert reciprocity](https://math.uchicago.edu/~may/REU2016/REUPapers/Kirsche.pdf#page=8) the product over all places of $F$ must be one for each unit. At any odd prime the symbol with a unit is trivial for even valuation of $2t$, and for odd valuation it is the quadratic residue character of the unit.

Only primes over $V$ can divide $t$ away from two by its norm. For $q\mid V$, $q\ne m$, the linear term $m(-Z)^{(m-1)/2}t$ in $D_m(t,Z)$ shows that any positive order is even. If $m\mid V$, the Newton polygon at $m$ has vertices
$$
             (0,2v_m(V)),\quad (1,1),\quad (m,0).
$$
All intermediate coefficients are multiples of $m$ by the Dickson identity in characteristic $m$, and $m\nmid Z$. The root valuations are $2v_m(V)-1$ once and $1/(m-1)$ with multiplicity $m-1$. The latter denominator forces a single totally ramified factor of degree $m-1$. Thus there must be exactly two primes, with $(e_v,f_v)=(1,1),(m-1,1)$, and both orders are odd in integral normalization. We allow this extra product of two unit characters only for that decomposition and $m\nmid W$. We always test the alternative $m\nmid V$.

At two the field is $\mathbb Q_2(b)$ by Eisenstein and odd degree, with residue field $\mathbb F_2$. Normalize $v(2)=1$ and put $B=2^{1/m}$ in this field. Such a root exists since $b^m/2$ is a unit and odd powers act bijectively on units. As in the [dyadic calculation](QuarticTraceSquares.md#the-dyadic-calculation),
$$
 (b/B)^m=f/2=V^2-\bar f/2\equiv1\pmod8.
$$
Consequently $v(b/B-1)\ge3$, since the complementary factor of the difference of powers is a unit. Also $2b$ is a square since $(2b)^m=2^{m+1}(f/2)$. The square class of $2t$ is therefore represented by
$$
   1+z/B^2,\qquad z=0,2,4,-2\quad\text{for }Z\equiv0,2,4,6\pmod8
$$
respectively. Replacing $b$ by $B$ and $Z$ by $z$ in $1+Z/b^2$ changes it by a unit factor whose difference from one has valuation greater than two, hence a square. The replay may use $6$ for $-2$ by the same argument.

## Exact verification at two

The script finds $\pi\in F$ with $v(\pi^m/2-1)>2$ by lifting a uniformizer, and checks this inequality. Hence $v(\pi/B-1)>2$. The matrix of powers $1,\pi,\ldots,\pi^{m-1}$ in an integral basis has odd determinant, checked directly. Coordinates modulo 8 in this basis can be used with $B$ in place of $\pi$ modulo $B^{2m+1}$.

For $z\ne0$ let $w=1+z/B^2$. To test whether a unit is a norm from the local extension generated by $\sqrt w$, use the following Eisenstein quadratics $\alpha^2+A\alpha+C=0$.

| $z$ | $\alpha$ | $A$ | $C$ |
|---|---|---|---|
| $\pm2$ | $(\sqrt w-1)/B^{(m-3)/2}$ | $B^{(m+3)/2}$ | $\mp B$ |
| $4$ | $(\sqrt w-1)/B^{m-1}-1$ | $2+B$ | $B$ |

For $0\le i\le2m$ use the norms $1-AB^i+CB^{2i}$ of $1+B^i\alpha$ and the squares $(1+B^{i+1})^2$. At each depth $1\le l\le2m$ a unit congruent to one through depth $l-1$ has one binary digit to clear. Multiply by a stored norm of that leading depth if available, otherwise store the current norm at that depth. The digit for $l=mq+r$, $0\le r<m$, is bit $q$ of the coefficient of $B^r$ in the unit minus one, since $B^m=2$.

The replay finds $2m-1$ distinct leading depths in every nontrivial case. Their subset products are distinct modulo $B^{2m+1}$ by the first differing depth. This exhausts the norm units. Indeed the whole unit group has $2^{2m}$ residues, deeper units are squares, and norms have index two by [local reciprocity](https://math.mit.edu/classes/18.786/2018/LectureNotes31.pdf#page=6) since the quadratic extension is totally ramified and its norms attain valuation one. Thus reduction with these stored norms gives the symbol exactly. The optional second check uses [PARI's local Hilbert symbol](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html#nfhilbert) directly in $F$.

## Replay and scope

Run `uv run scripts/verify_quartic_trace_units.py`. Append `--pari-check` for the second dyadic check. Each certificate row is a denominator followed by numerator coefficients in descending order in $X$. PARI supplied candidate units via `bnfinit`. The verification uses no assumption that they generate all units. It checks each characteristic polynomial for integrality and constant term $\pm1$, isolates the $m$ roots of $g$ by disjoint rational sign changes and certifies unit signs by Sturm counts.

The replay tests squarefree $W\equiv7\pmod8$ below 128 for $m=5,7,11,13$ and below 64 for $m=17$, skipping $m\mid j$. The 61 fields use 566 unit witnesses. Of 2,696 combinations of shift, residue and allowed $m$-case, 21 survive in 16 fields. Each of the 45 excluded pairs above fails every combination. The following are the surviving residues of $Z$ modulo 8 in tested fields.

| $m$ | $W$ grouped by allowed residues |
|---|---|
| 5 | $7,31,71$ allow 2. $15$ allows 0 or 2. $55,87$ allow 0 or 6. $95$ allows 0 or 4. $111$ allows 4. |
| 7 | $7,119$ allow 6. $15$ allows 4. $47,79,87,127$ allow 2. $95$ allows 0 or 6. |

In particular $1+31=2^5$, $1+127=2^7$ and $3^4+47=2^7$ pass the necessary tests. These are controls for (1), without the Beal power requirement on $WY^2$. The test gives no general exclusion for odd $Z$, for unrestricted $W,m$, or for the surviving patterns.
