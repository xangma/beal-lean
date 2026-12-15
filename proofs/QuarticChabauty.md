# Two quintic exclusions by elliptic Chabauty

[Rank record](../research/results/descent.md#rank-one-in-two-quintic-trace-fields) · [Exclusion record](../research/results/descent.md#two-quintic-exclusions-by-elliptic-chabauty) · [Lean](../lean/QuarticChabauty.lean) · [Replay](../scripts/verify_quartic_chabauty.py)

**Theorem.** For $W=7$ or $111$, there are no positive integers $V,Y,Z$ satisfying
$$
             V^4+WY^2=Z^5,\qquad Z\text{ even},\quad \gcd(V,WY)=1 .
$$
There is no power condition on $WY^2$. For comparison, [Pacetti and Villagra Torcomian, Theorem 7.3](https://arxiv.org/pdf/2007.11486#page=33) treat $x^4+7y^2=z^p$ for primes $p>349$. The exponent here is five.

**Why rank one helps.** The [trace construction](QuarticDescent.md) maps a putative triple to a point on an elliptic curve over a quintic field. Its abscissa depends on one rational slope $z$. We use [elliptic Chabauty](https://doi.org/10.1515/crll.2003.076) to test which slopes can give global points. A second descent gives rank one in each field. Hence the logarithms of global points are rational multiples of a single logarithm. At a place above 7 or 37 this forces one slope, and [primitivity rules it out](#returning-to-primitive-integers).

The [verification notes](#verification-scope) separate the Lean checks of the finite tables and identities from the number-field computations and the written descent and logarithm arguments. The [cases 31 and 71](QuarticRankThree.md) require a rank-three comparison.

## From the equation to an elliptic point

Put $s^2=-W$ and let $j$ be the class number of $\mathbb Q(s)$. For the [chosen prime](QuarticTraceUnits.md#fixing-the-field) $\mathfrak p$ above two, take $(\omega)=\mathfrak p^j$, $\lambda=\omega/\bar\omega$, $\beta^5=\lambda$ and $1\le k\le4$ with $kj\equiv1\bmod5$. The [trace construction](QuarticDescent.md#the-curve-of-global-directions) uses
$$
 F=\mathbb Q(\beta+\beta^{-1}),\qquad L=\beta^k+\beta^{-k},\qquad M=s(\beta^k-\beta^{-k}).
$$
The generator $\xi$ of $F$ used in all tables has polynomial
$$
 g_7(T)=T^5-20T^3+80T+48,\qquad
 g_{111}(T)=T^5-80T^3+1280T+1948
$$
respectively. In each field one unit $u$ survives as a representative of the trace modulo squares. Set $D_0=Wu$. A solution supplies a rational direction $(A_1:B_1)$ with
$$
 V^2\pm Ys=\lambda^k(A_1+sB_1)^5,\qquad 2(LA_1+MB_1)=u r^2,\quad r\in F.
$$
Take $p=7,37$ respectively and the prime $Q$ of $F$ over $p$ with $e=f=2$. The [local chart argument](QuarticDescent.md#chabauty-at-a-prime-dividing-w) gives $z=B_1/A_1\in\mathbb Z_p$. Equivalently at $Q$, $L$ is a unit and $M$ has valuation one. If $A_1=0$ or $v_p(B_1)<v_p(A_1)$, the trace would have odd valuation. The [elliptic map](QuarticDescent.md#an-elliptic-curve-over-the-quintic-field) gives a point over $F$ on
$$
 E_{-10}:\quad y^2=x(x^2-10D_0x+5D_0^2),\qquad
 x=5u\left(\frac{M-WLz}{L+Mz}\right)^2 .
$$

## A second descent

The [first descent](QuarticDescent.md#two-isogeny-descent) bounds the class image on $E_{-10}$ by four and on its two-isogenous companion $E_5$ by eight. The subscript replaces the coefficient $-10$ in the model. In the same column order the eight surviving masks on $E_5$ are the four masks $0,d_1,d_2,d_3$ and their XOR translates by the mask of 5.

| $W$ | $d_1$ | $d_2$ | $d_3$ | 5 |
|---|---|---|---|---|
| 7 | 14 | 19 | 29 | 131 |
| 111 | 14 | 23 | 25 | 262 |

Here and below $d_i$ also denotes the unit product specified by that mask. The replay checks the square classes, including the translate by 5. Since 5 is the class of rational two-torsion, it suffices to exclude the three units. This descent uses the conic of each **companion** covering. It differs from the [tangent calculation on the original trace curve](QuarticDescent.md#why-the-tangent-class-loses-information).

For $d=d_i$ a point with abscissa $d(a/b)^2$ on $E_5$ gives a point on
$$
 q(A,B,w)=dA^2+5AB+(5/d)B^2-w^2=0,\qquad A=a^2,\quad B=D_0 b^2.       \tag{1}
$$
Indeed multiply the elliptic equation by $b^6/(d^2 a^2)$. Write $T$ for the polar $q(P+P')-q(P)-q(P')$. Choose a primitive integral tangent $\ell=T(R,\cdot)=h A+k' B-2w$ at a global conic point $R$. The script gives the coefficients in the integral basis, checks primitivity and verifies $R=((h-5\theta)/(2d),\theta,1)$ with $\theta=h-2dk'/5$. For a global point $P$ on (1) choose the sign so that $\ell(P)\ne0$. Indeed $w=0$ would give a root of a binary quadratic of discriminant 5 in $F$.

### Why local samples suffice

For any three null vectors,
$$
             \ell(P)\ell(P')T(P,P')=5\det(P,P',R)^2.                 \tag{2}
$$
This follows by taking the determinant of the polar Gram matrix. Fix a place and a unit $\epsilon$ in our list which is locally in the $E_5$ class image. We claim the Hilbert symbol $(\ell(P),\epsilon)$ is independent of the local point on (1) whenever the tangent value is nonzero.

Write $P'=(a'^2,D_0 b'^2,w')$, $T_-=T(P,P')$ and $T_+$ for the polar with $w'$ negated. If $\Delta=a^2b'^2-a'^2b^2\ne0$, then
$$
 T_-T_+=5D_0^2\Delta^2,\quad x=\frac{T_-}{(ab'-a'b)^2},\qquad
 x-10D_0+\frac{5D_0^2}{x}
       =\frac{4(wa'b'-w'ab)^2}{\Delta^2}.
$$
Thus $T_-$ represents an $E_{-10}$ class. If $\Delta=0$, the first two coordinates are proportional by a square $\kappa$, and $T_-$ is zero or $4\kappa w^2$. When the polar vanishes the two conic points are proportional by a square so the claim follows directly. Otherwise (2) gives the claim by the [local norm identity](QuarticDescent.md#two-isogeny-descent). Both $T_-$ and 5 pair trivially with $\epsilon$ since 5 is also the torsion class on $E_{-10}$.

At a finite place outside $10W$ the symbol is always $+1$. Scale $a,b$ to local primitives, which scales the tangent by a square. The polar is unimodular and $P,R$ are primitive. If the tangent vanishes modulo the prime, $P$ reduces proportional to $R$ since the reduced conic is smooth. Pick an integral vector $U$ with $T(R,U)$ a unit and replace it by $U-q(U)R/T(R,U)$ to make it null. Then $T(P,U)$ is a unit too. Equation (2) with $P'=U$ gives even valuation, which suffices since $\epsilon$ is a unit.

### Local certificates

At a real place a test is needed only for $\epsilon<0$. Here $D_0>0$ by the first sign test, so $A,B\ge0$. The identity
$$
 (hA+k'B)^2-4w^2=5\left(\theta A+\frac{5\theta-h}{2d}B\right)^2
$$
gives the sign of a nonzero tangent from $hA+k'B$. For $d>0$ the coefficients $h,k'$ have the same sign by $h^2-5\theta^2=4d$ and $2dk'=5(h-\theta)$. For $d<0$ the permitted ratios $A/B$ form an interval centred at $-5/(2d)$, with $w^2>0$ in its interior. The sign is therefore that of $k'-5h/(2d)$, including any endpoint with nonzero tangent.

At each retained finite place the replay supplies a local point on **each** of the three quartics, so each testing class is available. The cases $a=0$ and $b=0$ in (1) give locally the torsion class and the identity class respectively. The remaining samples give ordinary local points by (1). At omitted places over $10W$ all three units are squares. At odd primes only valuation parity matters. For one sign the tangent has valuation $\min(v(hA+k'B),v(w))$. At the dyadic place put $e=v(2)$, $s_0=v(w)$. For the approximation $w_0$ and chosen $\ell_0=hA+k'B\pm2w_0$ the replay checks local squareness and
$$
 v(w_0^2-w^2)>\max(2s_0+2e,\ v(\ell_0)+s_0+2e).
$$
One sign of $w$ then has $v(w_0-w)\ge v(w_0^2-w^2)-s_0-e$. The true tangent divided by $\ell_0$ is one modulo valuation greater than $2e$, hence a square.

Encode negative symbols against $d_1,d_2,d_3$ by bits of weights $1,2,4$. The first entry combines all real places. For 7 the other entries are the dyadic place and the primes over 7 of indices 1 and 2. For 111 they are the dyadic place, the primes over 3 of indices 1 and 2 and the index-two prime over 37.

| $W$ | tangent | negative masks | XOR |
|---|---|---|---|
| 7 | $d_1$ | 6,3,3,0 | 6 |
| 7 | $d_2$ | 5,3,3,0 | 5 |
| 7 | $d_3$ | 3,0,0,0 | 3 |
| 111 | $d_1$ | 0,3,5,0,0 | 6 |
| 111 | $d_2$ | 3,6,0,0,0 | 5 |
| 111 | $d_3$ | 3,5,5,0,0 | 3 |

Each row contradicts Hilbert reciprocity for a global point. Thus the two image sizes have product at most $4\cdot2=8$. By the [two-isogeny exact sequence](https://davidzywina.github.io/papers/Rank1WithStability.pdf#page=3) this bounds the rank by one. The next calculation attains it.

## A logarithm comparison for every slope

Let $\pi$ generate $Q$, and normalize $v(\pi)=1$, so $v(p)=2$. Scale $x,y$ by dividing by $\pi^2,\pi^3$, and put $D=D_0/\pi^2$. We now have good reduction since $D$ is a unit and $p\nmid10$. Write
$$
 R(X)=X^3-10DX^2+5D^2X,\quad
 X(z)=5u\left(\frac{M-WLz}{\pi(L+Mz)}\right)^2.
$$
A search on the original elliptic curves supplied global reference points. To verify them take $z_*= -1,-3/5$ respectively. Put $G=(X_*,Y_*)$ with $X_*=X(z_*)$. In the order $7,111$ the unscaled ordinates $\pi^3Y_*$ are
$$
 -1827\xi^4/2-2632\xi^3+10766\xi^2+31052\xi+15484,
$$
$$
 -9208190\xi^4+73506494\xi^3+149663964\xi^2-1194481804\xi-2246082780.
$$
The replay verifies $Y_*^2=R(X_*)$ in $F$. Take $n=30,82$ respectively. Below we check that $w_*=1/X([n]G)$ has valuation two, so $[n]G$ lies in the formal group with parameter of valuation one.

For a nonidentity formal point $T$, put $w(T)=1/X(T)$. With parameter $\tau=-X/Y$,
$$
                     \log(T)^2/w(T)\equiv1\pmod{Q^2}.
$$
Indeed $\tau^2/w=1/(1-10Dw+5D^2w^2)$ and $w$ starts in degree two. The [formal logarithm](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=150) is odd here since negation changes the sign of $\tau$. Its coefficients in degree $j$ have denominator dividing $j$ by integration of the integral invariant differential. For odd $j\ge3$, $j-1-2v_p(j)\ge2$ since $p\ge7$. Thus $\log(T)/\tau\equiv1\bmod Q^2$. In particular $G$ has infinite order, and the rank is exactly one.

Suppose $P=(X(z),Y_P)$ is a global point for $z\in\mathbb Q\cap\mathbb Z_p$. Set
$$
 t=L+Mz_*,\quad K=M-WLz_*,\quad
 J=X'(z_*)=-40uWK/(\pi^2t^3).
$$
The valuations of $L,M,t,K,J,Y_*$ are $0,1,0,1,1,0$. For $\delta=z-z_*\ne0$ one has the exact identity
$$
 \frac{X(z)-X_*}{J\delta}=
 \frac{1+(M/t-WL/K)\delta/2}{(1+(M/t)\delta)^2}.
$$
It follows by subtraction using $WL^2+M^2=4W$. The right side is a unit. Choose the sign of $P$ so that $Y_P\equiv Y_*\bmod Q$. Now $P-G$ is a nonidentity formal point. Rank one forces $\log(P-G)/\log([n]G)$ to be rational, since some integer multiples agree in the Mordell–Weil group and the logs are nonzero.

The chord through $P$ and $-G$ gives
$$
 w(P-G)=\frac{(X(z)-X_*)^2}
 {(Y_P+Y_*)^2-(X(z)+X_*-10D)(X(z)-X_*)^2}.
$$
The denominator is a unit. Modulo $Q^2$ it is $4Y_*^2+2R'(X_*)J\delta$, using $Y_P^2=R(X(z))$ and $(Y_P-Y_*)^2\equiv0$. Squaring the exact divided difference above and dividing by this denominator gives
$$
 \frac{w(P-G)}{\delta^2 w_*}\equiv B+C\delta\pmod{Q^2},
 \qquad
 B=\frac{J^2}{4Y_*^2w_*},\qquad
 C=BH,\quad H=-\frac{WL}{K}-\frac{3M}{t}-\frac{R'(X_*)J}{2Y_*^2}.
$$
The left side is a unit congruent to the square of the rational number $\log(P-G)/(\delta\log([n]G))$. Thus its image must be a scalar in $\mathbb F_p$ inside $\mathcal O_{F_Q}/Q^2$. The division by $\delta$ took place before reduction, so **the conclusion holds at every nonzero distance**, including arbitrarily close to $z_*$.

### Local arithmetic

The replay verifies that $p$ does not divide the index of $\mathbb Z[\xi]$. The local factor of $g$ at $Q$ has degree four and is separated from the linear factor. Hence $1,\xi,\xi^2,\xi^3$ is a power basis in the completion. The table gives coefficients in that order modulo $p$, equivalently modulo $Q^2$.

| $W$ | $w_*/p$ | $J^2/(4Y_*^2p)$ | $B$ | $C$ |
|---|---|---|---|---|
| 7 | 3,2,0,2 | 2,6,6,1 | 4,2,6,3 | 4,1,1,1 |
| 111 | 17,30,14,1 | 8,32,5,28 | 33,2,22,5 | 13,24,34,22 |

The minors from coefficients of $\xi,\xi^2$ in $B,C$ are 3 modulo 7 and 21 modulo 37. Thus no scalar $\delta\bmod p$ makes $B+C\delta$ a scalar. This proves $z=z_*$.

Two computations check the elliptic multiple. PARI multiplies the global point exactly. Lean works modulo $p^2$ in the degree-four factor, using the three reductions of $\xi^4,\xi^5,\xi^6$ and the reduced $D,X_*$. For projective abscissa $(x:z)$, with $a=-10D,b=5D^2$, doubling gives
$$
 ((x^2-bz^2)^2:4xz(x^2+axz+bz^2)).
$$
For consecutive multiples $(x:z),(y:v)$ their sum has abscissa
$$
                  ((xy-bzv)^2:X_*(xv-yz)^2).
$$
These follow from the tangent and secant laws, using the known difference $G$ for the second formula. They extend as homogeneous identities by cross multiplication. In the ladder a zero pair on the path to the final output would propagate to a zero pair. The output $(s_1:t_1)$ has $s_1$ a unit and $t_1$ divisible by $p$ with $t_1/p$ a unit. In the ring modulo $p$ a unit is detected by nonzero square because the maximal ideal has square zero. The kernel checks these tests, $B(t_1/p)=s_1 J^2/(4Y_*^2p)$ modulo $p$, the multiplication by $H$ and all scalar residues.

## Returning to primitive integers

Up to rational factors the two values of $\lambda^k$ are $3-s$ and $106097-7305s$, as in the [coefficient calculation](QuarticDescent.md#the-four-deep-congruences). At the forced slopes we obtain
$$
 (3-s)(1-s)^5=128(5-s),\qquad
 (106097-7305s)(5-3s)^5=137438953472(5-3s)
$$
in the respective quadratic fields. Thus $5Y=bV^2$ for $b=1,3$ respectively. Coprimality forces $V^2\mid5$ and $5\nmid b$ forces $5\mid V^2$. This is impossible.

The proof excludes the relaxed primitive equation for both $W$ without any choice of exponent. In the earlier $m=5,7$, $W<128$ range this leaves $W=31,71$ at $m=5$ and $15,47,79,95,127$ at $m=7$. The [previous bounds](QuarticDescent.md) now give at most $11+8=19$ quintic triples that could contribute to Beal.

## Verification scope

Run `uv run scripts/verify_quartic_chabauty.py` and `lake build QuarticChabauty`. The script checks the field data, class lists, tangent witnesses, real and finite local tests, exact global points and multiples, and the inputs to the corresponding Lean declarations. Lean checks the polar identities, both finite mask eliminations, rank implication, global point equations after clearing denominators, finite elliptic ladders, first-order algebra, coefficient tests and the final primitive contradiction. The number field computations, reciprocity, isogeny descent and passage through the formal logarithm are justified by the replay and written mathematics. This is a partial Lean formalisation.
