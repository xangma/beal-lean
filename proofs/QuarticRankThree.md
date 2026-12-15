# Primitive quintic sums at 31 and 71

[Descent and rank](../research/results/descent.md#rank-three-in-the-last-two-quintic-fields) · [Classification](../research/results/descent.md#primitive-quintic-sums-at-31-and-71) · [Lean](../lean/QuarticRankThree.lean) · [Replay](../scripts/verify_quartic_rank_three.py)

**Theorem.** Let $V,Y,Z$ be positive integers with $\gcd(V,WY)=1$ and $Z$ even. The complete list for $V^4+WY^2=Z^5$ at $W=31,71$ is

| $W$ | $V$ | $Y$ | $Z$ |
|---|---|---|---|
| 31 | 1 | 1 | 2 |
| 71 | 44059 | 1107503003 | 9810 |

Here $W$ is a coefficient. If $WY^2=U^a$ with $a\ge3$, every prime dividing the squarefree part $W=\operatorname{sf}(U^a)$ must divide $Y$. Neither row passes that test. Together with the [earlier prime exclusions](QuarticTracePower.md#scope) and [rank-one cases](QuarticChabauty.md), this excludes every primitive Beal sum $V^4+U^a=Z^5$ with $Z$ even and $\operatorname{sf}(U^a)<128$, for all $a\ge3$ at any height. The classification of arbitrary $Y$ here concerns just the two rows.

**Why the list is complete.** The [elliptic Chabauty method](https://doi.org/10.1515/crll.2003.076) tests a rational slope against the logarithms of global points on an elliptic curve over a number field. Here the field has degree five and the curve has rank three. The three completions above $W$ give five scalar coordinates. Three independent global points give two linear constraints on these coordinates, even without knowing generators of the full group. The [local calculation](#from-a-finite-calculation-to-all-slopes) leaves just $-1$ at 31 and $-373/409$ at 71. [Recovering the triples](#recovering-the-triples) then uses coprimality.

The [precision check](#exact-arithmetic-and-precision) explains how the finite residue tables and lifting obstruction checked in Lean combine with the field computations and the written logarithm argument.

## The elliptic curves and their ranks

Write $p=W$ and let $j$ be the class number of $\mathbb Q(\sqrt{-p})$. Use the [trace construction](QuarticDescent.md#the-curve-of-global-directions) with $s^2=-p$, $\lambda=(a+s)/(a-s)$, $\beta^5=\lambda$, $k=j^{-1}\bmod 5$ in $[1,4]$, $\xi=2^c(\beta+\beta^{-1})$, $F=\mathbb Q(\xi)$, $L=\beta^k+\beta^{-k}$ and $M=s(\beta^k-\beta^{-k})$. Here $a$ in the definition of $\lambda$ is a field parameter.

| $p$ | $j$ | $c$ | $a$ | polynomial of $\xi$ |
|---|---|---|---|---|
| 31 | 3 | 1 | 1 | $x^5-20x^3+80x+60$ |
| 71 | 7 | 2 | 21 | $x^5-80x^3+1280x-1480$ |

In each field a single unit $u$ survives as a representative of the trace modulo squares, so $2(LA_1+MB_1)/u$ must be a square in $F$. At 71 the first of the two initial choices fails the [local square test](QuarticDescent.md#chabauty-at-a-prime-dividing-w). The same local chart gives $A_1\ne0$ and $z=B_1/A_1\in\mathbb Q\cap\mathbb Z_p$ with
$$
 V^2\pm Ys=\lambda^k(A_1+sB_1)^5 .
$$
Put $D=pu$ and write $E_b$ for $y^2=x(x^2+bDx+5D^2)$. By the [elliptic map](QuarticDescent.md#an-elliptic-curve-over-the-quintic-field) the abscissa
$$
                x(z)=5u\left(\frac{M-pLz}{L+Mz}\right)^2
$$
must give a point of $E_{-10}(F)$. The previous rank-one proof used one degree-four place. Here the local degrees over $p$ are $1,2,2$, and all three places enter the comparison.

### Second descent and the extra dyadic test

The [companion descent](QuarticChabauty.md#a-second-descent) cannot eliminate the remaining companion classes in these two cases. In fact we exhibit global representatives for all eight. On $E_{-10}$ at 31 one more local test is effective. In the notation and column order of the [isogeny sieve](QuarticDescent.md#two-isogeny-descent), let $\pi_2$ generate the prime over two. At $x=1+\pi_2+\pi_2^3$ the right side on $E_5$ is a nonzero local square. Pairing with $x$ gives the row 129, removing masks $77,85$ and their translates by 137. Here $E_5$ uses the rescaled model, so its abscissa differs from the standard dual abscissa by a square factor.

| $p$ | $E_{-10}$ masks | $E_5$ masks | mask of 5 |
|---|---|---|---|
| 31 | 0,24,137,145 | 0,3,92,95,137,138,213,214 | 137 |
| 71 | 0,23,129,150 | 0,7,80,87,129,134,209,214 | 129 |

The two-isogeny index formula gives rank at most three since $2^{r+2}\le4\cdot8$. For exact witnesses take $P_0$ with abscissa $x(z_*)$ and the two points $P_1,P_2$ obtained from companion abscissas $x'$ by $x=x'+5D+5D^2/x'$. The replay lists $x'$ in the certified integral basis, checks the companion equation for squareness, and factors the ordinate polynomials in $F$. The full point equations with denominators cleared are in Lean.

| $p$ | $z_*$ | class of $P_0$ | companion classes giving $P_1,P_2$ |
|---|---|---|---|
| 31 | $-1$ | 145 | 3,92 |
| 71 | $-373/409$ | 150 | 7,80 |

The replay checks that the two-torsion class and the indicated classes generate exactly the mask lists under XOR. This certifies the second descent outcome without relying on failure to find local obstructions. The search that produced the points used degree-one residue tests on $d A^4+5D A^2B^2+(5D^2/d)B^4$ for the companion class $d$, with additional congruences at 2 and 71. Only the exact witnesses enter the proof.

## Three local logarithms

Work in $K=\mathbb Q_p(s)$ with $v(s)=1$ and $\mathcal O_K=\mathbb Z_p+\mathbb Z_p s$. Let $\beta_0$ be the fifth root of $\lambda$ reducing to 1. Take the fifth root of unity $\zeta$ lifting the least nonidentity fifth root modulo $p$. For $i=0,1,2$ evaluate $\xi$ at $2^c(\beta_i+\beta_i^{-1})$ where $\beta_i=\beta_0\zeta^i$. These embeddings represent the three places. Conjugation takes $\beta_0$ to $\beta_0^{-1}$ and fixes $\zeta$, thus pairing $i$ with $-i$ on traces. Reduction separates the three orbits. At each place write $N=M/s$, so $L^2-N^2=4$ and $L$ is a unit.

Divide $x,y$ by $s^2,s^3$ respectively. In these coordinates
$$
       Y_E^2=X(X^2+10uX+5u^2),\qquad
       U(z)=\frac{N+sLz}{L+sNz},\quad X(z)=5uU(z)^2 .
$$
This is good reduction since $u$ is a unit and $p\nmid10$. Use the elliptic logarithm with differential $dX/(2Y_E)$ and divide it by $s$. To evaluate at a point, multiply into the formal group by an integer $n$ prime to $p$, take the [formal logarithm](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=145), and divide by $ns$. Such an $n$ always exists. The reduction group has even order by the visible point of order two and order below $2p$ by Hasse. The formal logarithm is additive, so the result is independent of $n$ and belongs to $\mathcal O_K$. At the simple place conjugation negates the scaled point and $s$, so the normalized logarithm is in $\mathbb Z_p$.

Write $\ell_i=a_i+b_i s$ for the normalized logarithms. Use the row
$$
                        (a_0,a_1,b_1,a_2,b_2).
$$
The replay obtains the following values modulo $p^2$. Each row has a fixed global sign before taking its three images.

| $p$ | point | row |
|---|---|---|
| 31 | $P_0$ | 380,797,887,538,585 |
| 31 | $P_1$ | 226,860,446,856,267 |
| 31 | $P_2$ | 485,250,435,586,913 |
| 71 | $P_0$ | 2842,1521,3786,4880,3615 |
| 71 | $P_1$ | 1083,1499,4681,371,977 |
| 71 | $P_2$ | 585,248,3094,40,4728 |

Write $\mathcal A$ for the matrix of the three $a$ columns and $\mathcal B$ for the two $b$ columns. The determinants of $\mathcal A$ reduce to 12 and 53 respectively, so the three points are independent. This proves rank exactly three. For every global point its row $(a,b)$, grouped in the same way, must satisfy
$$
             b=a H,\qquad H=\mathcal A^{-1}\mathcal B\in M_{3,2}(\mathbb Z_p).
$$
Indeed a nonzero multiple of the point is an integral combination of our points up to torsion. Logarithms kill torsion. Clearing the multiplier gives $\det(\mathcal A)b=a\operatorname{adj}(\mathcal A)\mathcal B$ before reduction, even if the multiplier is divisible by $p$. There is no assumption about the index of the three points. The rows of $H$ modulo $p^2$ are

| $p$ | row 0 | row 1 | row 2 |
|---|---|---|---|
| 31 | 356,507 | 613,837 | 932,668 |
| 71 | 3181,2502 | 4680,4650 | 4061,3002 |

## From a finite calculation to all slopes

Use $h=z-z_*$ in $\mathbb Z_p$. For each embedding choose the analytic ordinate
$$
 Y_E=U(z)V_0(z),\qquad V_0^2=5u(X(z)^2+10uX(z)+5u^2)
$$
matching $P_0$ at $h=0$. The replay checks that the radicand is a unit square there and that $U(z_*)\ne0$. Since $L+sNz$ is a unit and the radicand is a power series in $sh$ with integral coefficients, Hensel gives a single square-root series with that initial value, valid on the whole disk. The scaled point has constant reduction. At the simple place $U$ is anti-invariant and $V_0$ invariant by the initial choice and uniqueness. The simple logarithm thus stays in $\mathbb Z_p$. A global point with the specified abscissa must match these choices up to independent signs. Simultaneous reversal preserves the linear relations, so keep the simple sign positive and test the four choices at the other two places.

For the analytic logarithm at any of the three places, the derivative with respect to $h$ is
$$
 \ell_i'(h)=\frac{20u}{(L+sNz)^2 V_0(z)}.
$$
This follows from $U'=4s/(L+sNz)^2$ and the invariant differential, including at $U=0$ by continuation. The series is valid throughout $\mathbb Z_p$. Indeed translation by $-P_0$ sends the disk to the formal group at the identity. Over the formal variable $sh$ the point and translation are defined over $\mathcal O_K$ and the translated parameter has zero constant term. Composing with the formal logarithm and then setting the variable to $sh$ converges throughout the disk. Hence the derivative determines the nonconstant coefficients of this single series.

The coefficient of $h^j$ in the derivative has valuation at least $j$. After integration the coefficient of $h^{j+1}$ has valuation at least $j-2v_p(j+1)$, which tends to infinity and is at least two for $j\ge2$. Since $s^2=-p$, **the normalized log row modulo $p$ is quadratic, with the same precision for divided differences**. For the last assertion use that $(x^n-y^n)/(x-y)$ is integral on integral inputs and the coefficient bounds still tend to infinity.

Write $f(h)$ for the five entries with the reference signs. Modulo $p$ compute $f(h)=f(0)+lh+qh^2$ by evaluating at $0,1,2$. The interpolation matrix has determinant two.

| $p$ | $l$ | $q$ |
|---|---|---|
| 31 | 22,14,21,7,8 | 0,0,4,0,16 |
| 71 | 5,4,62,59,64 | 0,0,48,0,30 |

For each sign choice write $R(h)=b(h)-a(h)H$ after applying the signs. Enumerating all $4p$ possibilities gives precisely these simultaneous zeros modulo $p$.

| $p$ | $h\bmod p$ | signs at 1,2 | $R'(h)\bmod p$ |
|---|---|---|---|
| 31 | 0 | $+,+$ | 23,19 |
| 31 | 3 | $-,-$ | 6,21 |
| 71 | 0 | $+,+$ | 40,8 |

On the first-sign branch $R(0)=0$ exactly because $P_0$ is global. For any nonzero $h\equiv0\bmod p$, the divided difference $R(h)/h$ reduces to the displayed nonzero derivative. Thus $h=0$ is the sole zero there.

At 31 on the other branch evaluate at $h=3$ to obtain $R(3)=(620,31)\bmod31^2$. A lift $h=3+31j$ would require
$$
                 20+6j=0,\qquad 1+21j=0\pmod{31}.
$$
These are incompatible. This proves $z=z_*$ in both fields, with no height bound.

## Exact arithmetic and precision

Run `uv run scripts/verify_quartic_rank_three.py` and `lake build QuarticRankThree`. The replay constructs the field via [the original unit enumeration](QuarticTracePower.md#two-power-conditions-in-one-field). For each prime the calculations are in pairs representing $\mathbb Z_p[s]$ modulo the ideal $(p^5)=(s^{10})$. The two initial Hensel lifts satisfy their defining equations to that precision with unit derivative. The generator and all coefficients used have $p$-integral polynomial representatives, checked on conversion. The replay also checks the identities for $L,M$ after embedding. Divisions by $s$ for scaling cost at most three digits in $s$. The remaining divisions in the local group calculation before the final normalization have unit denominators.

For a point reduced into the formal group use $t=-X/Y_E$. On $Y_E^2=X^3+A X^2+B X$ with $A=10u$,
$$
                   \log(t)=t+A t^3/3\bmod s^5 .
$$
Indeed $X=t^{-2}-A+O(t^2)$ gives differential $(1+A t^2+O(t^4))dt$. Terms of degree $j\ge5$ have valuation at least $j-2v_p(j)\ge5$. For affine repeated addition, stop at the first multiple reducing to infinity. If $r$ is the reciprocal final slope and $(x,y),(X,Y_E)$ the two summands, the exact parameter is
$$
             t=r\frac{1-r^2(A+x+X)}{1-r^2(A+2x+X)+r^3 y}.
$$
The expression extends to the vertical case. For points already formal after scaling at the simple place, the replay uses their original coordinates with Jacobian coordinate $Z=s$.

Lean independently computes the same multiples by binary doubling and addition in Jacobian coordinates $(X:Y_E:Z)$ modulo $p^3$, with affine coordinates $(X/Z^2,Y_E/Z^3)$. It checks the final ordinate is a unit, $Z$ reduces to zero and $p\nmid n$. Substituting $t=-XZ/Y_E$ and clearing the unit denominator verifies each normalized logarithm modulo $s^4=p^2$ after division by $s$. The 36 checks cover three global points and the three samples $h=1,2,3$ at each of three places for both fields. The script compares the generated certificates, including the matrices and interpolation inputs, with the Lean source.

Lean also checks the global point equations, finite Kummer bounds, denominator cancellation, interpolation and residue tables, lifting obstruction and primitive arithmetic. The field and embedding computations, descent theorem, elliptic group law and the analytic passage to the logarithm series remain inputs from the replay and written proof. This is a partial formalisation.

## Recovering the triples

Up to rational factors $\lambda^k$ equals $97-15s$ and $2761495-374661s$ respectively. At the forced slopes,
$$
 (97-15s)(1-s)^5=2^{17}(1-s),\qquad
 (2761495-374661s)(409-373s)^5=-2^{47}(44059^2+1107503003s)
$$
in the respective quadratic fields. Therefore the ratio $V^2:Y$ equals $1:1$ or $44059^2:1107503003$. Each displayed pair is primitive, so equality of ratios gives equality of coordinates. Direct substitution gives $Z=2$ and $9810$ respectively and verifies the required coprimalities. Neither $31\mid1$ nor $71\mid1107503003$. If $U^a=pY^2$ then $p\mid U$ and $p^2\mid U^a$ for $a\ge3$, forcing $p\mid Y$.

For the combined Beal conclusion, the parity-compatible squarefree $W<128$ are $7,15,23,31,39,47,55,71,79,87,95,103,111,119,127$. The [unit test](QuarticTraceUnits.md#exclusions) removes 23 and 39. The [prime tests](QuarticTraceSupport.md#new-exclusions-and-checks) remove 47,79,87,103,119,127. The [ramified test](QuarticTracePower.md#a-prime-dividing-the-squarefree-part) removes 15,55,95 under the Beal power condition. The [rank-one argument](QuarticChabauty.md) removes 7 and 111. This proof removes 31 and 71. A [subsequent comparison at two places](QuarticSeptic.md) treats the degree-seven case. The [Lean series estimates](../lean/QuarticLogSeries.lean) now verify convergence and the divided difference bound above from the derivative coefficient bounds.
