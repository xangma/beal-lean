# Four local coordinates on septic trace curves

[Rank and exclusion record](../research/results/descent.md#four-coordinates-on-septic-trace-curves) · [Pairing record](../research/results/descent.md#second-descent-at-95-and-127) · [Search record](../research/results/descent.md#eight-septic-cover-searches) · [Replay](../scripts/verify_quartic_second.py) · [Input](../data/quartic_second.json) · [Lean](../lean/QuarticSecond.lean)

**Theorem.** Let $V,Y,Z$ be positive integers with
$$
 V^4+WY^2=Z^7,\qquad \gcd(V,WY)=1,\qquad 2\mid Z.
$$
Then $5\nmid Y$ at $W=15$ and $19\nmid Y$ at $W=95$.

Both conclusions obstruct $WY^2=U^a$ with $a\ge3$, since each prime dividing the squarefree part $W$ must then divide $Y$. Combined with the [preceding exclusions](QuarticSeptic.md), they leave only $W=127$ below 128 in the three-power problem. The [dyadic argument](QuarticDyadic.md) treats that case separately.

**Why four coordinates?** The [trace map](QuarticSeptic.md#trace-classes-and-elliptic-maps) gives two elliptic curves over a field $F$ of degree seven for each surviving square class $u$. For the two direct curves needed here, 2-descent bounds the rank over $F$ by three. At $p=5$ or $19$ we extract three coordinates of the elliptic logarithm at a ramified place and one at the degree-one place. If $p\mid Y$, the trace point and three known points would have independent images modulo $p$. That would force rank at least four.

The [second descent](#second-descent) is a separate calculation using [Fisher's pairing formula](https://www.dpmms.cam.ac.uk/~taf1000/papers/bq-ctp.pdf#page=3). It gives rank one for the reverse curve of index 3 at 95. The [bounded search at 127](#bounded-search) leaves the exact ranks there undetermined. Lean checks the determinant and series steps under the local inputs [specified below](#verification-boundary).

## Two direct curves of rank three

Use the [two-descent and trace notation](QuarticSeptic.md#trace-classes-and-elliptic-maps). We only need index 0 at 15 and index 3 at 95. The earlier argument already excludes index 0 at 95 when $19\mid Y$, and the trace conditions exclude its other two indices. The direct curves
$$
 E_u:\ y^2=x^3+14ux^2+49u^2x+49u^3
$$
have rank at most three over their respective fields $F$ by two-descent. We exhibit three independent points and show that $p\mid Y$ would supply a fourth, where $p=5,19$ respectively.

Write $\xi=2^c(\beta+\beta^{-1})$ with $c=1,2$ respectively. The replay checks that $p$ does not divide the power basis index and that the defining polynomial reduces to $(T+l)C(T)^2$, with $C$ irreducible.

| $W$ | $p$ | $l$ | $C(T)$ | Reference direction |
|---|---|---|---|---|
| 15 | 5 | 1 | $T^3+2T^2+2T+2$ | $7:1$ |
| 95 | 19 | 11 | $T^3+4T^2+6T+12$ | $1:1$ |

There is one simple place with completion $\mathbb Q_p$ and one place $Q$ with ramification index two and residue degree three. Use $s^2=-W$ and normalize $v_s(s)=1$ in the compositum of $\mathbb Q_p(s)$ with an unramified extension containing the necessary roots of unity and residue square roots. Hensel lifting puts the seventh roots of $\lambda$ here. Untwist by
$$
 X=x/u,\qquad Y_E=y/(u\sqrt u)
$$
onto $E_0:Y_E^2=X^3+14X^2+49X+49$, which has good reduction. At the simple place $u$ is a square since $2L/u$ is a square and $L$ reduces to 2. At $Q$ the square root of the unit $u$ may require an unramified extension of the ramified field.

Write $\ell$ for the elliptic logarithm with differential $dX/(2Y_E)$, using the formal parameter $t=-X/Y_E$. We use the [formal group logarithm](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=145) on the kernel of reduction and extend it additively by multiplying into this kernel and dividing by the multiplier. It vanishes on torsion. For $v_s(t)\ge1$ it agrees with $t$ modulo $s^2$ and preserves its order. Indeed the invariant differential is integral and even in $t$ since inversion negates $t$. Terms of degree $n+3$ in the logarithm lose at most $2v_p(n+3)$ units of $s$-order. For $p\ge5$, $4v_p(n+3)\le n+2$ by $p^k\ge4k+1$. This also gives convergence. Lean verifies this estimate and the first residue.

### The three ramified coordinates

Let $\sigma$ fix the unramified field and send $s$ to $-s$. For a global point $G$, write $G'$ for its local untwist. The additive map
$$
 R(G)=\ell(G'-\sigma G')/s\bmod s
$$
is defined because inertia fixes reductions. It kills torsion. At a finite integral point with unit ordinate its value is
$$
 R(G)=\frac{X-\sigma X}{2Y_E s}\bmod s.
$$
Indeed the local parameter of the difference has first term $(X-\sigma X)/(2Y_E)$ by translation invariance of the differential. Equivalently, the chord slope against the negative conjugate is $(Y_E+\sigma Y_E)/(X-\sigma X)$, and $t$ of the sum agrees to first order with the reciprocal slope. When the abscissas agree the points agree by the unit ordinate and equal reduction.

For our points $X=Z_G(\xi)$ with $Z_G$ a polynomial integral at $p$. Hence $R(G)$ equals the residue of
$$
 \frac{u\sqrt u}{2}\frac{\xi-\sigma\xi}{s}\cdot\frac{Z'_G(\xi)}{y}.
$$
The first two factors are common and nonzero. Indeed the reduction $\zeta$ of $\beta$ at $Q$ lifts to a nontrivial seventh root of unity, and
$\beta=\zeta(1+2ds/(7a_0))+O(s^2)$, so the linear coefficient of $\xi$ is $2^c(\zeta-\zeta^{-1})2d/(7a_0)$, a unit. After removing the common factor we use coordinates in $1,\bar\xi,\bar\xi^2$ over $\mathbb F_p$.

The six points are specified by their full polynomials in the [Lean file](../lean/QuarticSecond.lean). In each declaration $X,Y,D$ stand for the global $x,y,u$ multiplied by the displayed common denominator. The first point in each field is the reference above. For the other two the replay starts from the following abscissas in PARI's integral basis.

| $W$ | Numerator vector | Denominator |
|---|---|---|
| 15 | $(43049,-619,-358,14792,-1276,18619,-6879)$ | 121 |
| 15 | $(47913,3799,10004,5214,14614,5085,9922)$ | 289 |
| 95 | $(4223,247,-1309,-612,-428,1255,-823)$ | 2 |
| 95 | $(26252,-4977,-13212,-14430,-18526,6352,-4950)$ | 2 |

The replay takes exact square roots in $F$, checks the unit ordinates and computes the last factor above. The rows, one per point, are
$$
 M_{15}=\begin{pmatrix}2&4&0\\4&3&2\\0&3&1\end{pmatrix},
 \qquad
 M_{95}=\begin{pmatrix}12&18&11\\0&16&12\\17&9&18\end{pmatrix}.
$$
Their determinants are $3\bmod5$ and $9\bmod19$. Changing any ordinate sign just negates that row. The three points are independent modulo torsion, since any primitive integral relation modulo torsion would give a nontrivial relation modulo $p$. This proves both ranks are three.

### The fourth coordinate

For the hypothetical point $P$ use the [trace formula](QuarticSeptic.md#a-comparison-at-two-places)
$$
 h=\beta^{2k}\frac{1+sB_1/A_1}{1-sB_1/A_1},\quad
 h^7=\frac{V^2\pm Ys}{V^2\mp Ys},\quad
 X=\frac{-7h}{(1+h)^2}.
$$
If $p\mid Y$ then $h\equiv\eta\bmod s^3$ for a seventh root $\eta$ by Hensel. At $Q$ the point agrees modulo $s^3$ with an unramified point at $h=\eta$, choosing the sign of the unit ordinate as in the preceding proof. Thus $R(P)=0$.

At the simple place $\eta=1$, and $X+7/4=7(h-1)^2/(4(h+1)^2)$ gives agreement modulo $p^3$ with $C_0=(-7/4,\pm7/8)$. In particular $\ell(P')-\ell(C_0)\in p^3\mathbb Z_p$. The reduction orders and exact formal parameter orders are

| $p$ | $n=\#E_0(\mathbb F_p)$ | $v=v_p(t([n]C_0))$ |
|---|---|---|
| 5 | 7 | 1 |
| 19 | 19 | 2 |

In both cases $C_0$ generates the prime order reduction group. Every $G'$ is a multiple of $C_0$ plus a formal point $T$. Therefore $n\ell(G')\in p^v\mathbb Z_p$ since $v_p(n)+1=v$ and $\ell(T)\in p\mathbb Z_p$. This verifies integrality even at 19. The homomorphism
$$
 S(G)=n\ell(G')/p^v\bmod p
$$
kills torsion and has $S(P)\ne0$. The three known points and $P$ now have independent images under $(R,S)$ by the two nonsingular matrices and the nonzero last entry. A relation in the free quotient could be divided by the gcd of its coefficients, contradicting this independence modulo $p$. This contradicts the upper bound three and proves the theorem. Neither the reverse ranks nor saturation of the known subgroup are needed.

## Second descent

At index 3 of 95 and index 0 of 127, each quotient has 2-Selmer dimension three. We compute the Cassels–Tate pairing on each of these four groups. On the reverse curve at 15 the dimension is two and there is already a nonzero global class. Alternation alone forces the pairing to vanish there.

### Constructing the covers

Write the cubic as $x^3+a x^2+b x+c$ with a root $e$ in the cyclic cubic extension $K/F$ of the [first descent](QuarticSeptic.md#descent-results). The [input file](../data/quartic_second.json) gives pairs $(m,k)$ for $z=m-ke$. Each field entry is a denominator followed by the seven coefficients of its numerator in ascending powers of $\xi$. The replay verifies square relative norm (a square in $K$ lying in $F$ is already a square in $F$ by odd degree). It checks the real, dyadic and exceptional split local images as in the first descent, and even valuations elsewhere. For the reverse curve at 127 the exceptional triple is over the simple place above 127. The other places above 127 have even order of the twist.

In each dimension-three case the first two classes and the reference class $x_0-e$ are independent by seven exact nonsquare tests. The third supplied class is the product of the first two modulo squares. At 15 the two supplied reverse classes multiply to the reference and either one completes it to a basis.

Let $[e^i]$ denote the coefficient in $1,e,e^2$. The conic $Q(v)=[e^2](zv^2)=0$ has the point $v=1$ and is nonsingular by the trace pairing, since the coefficient functional is trace after multiplication by the inverse derivative of the cubic at $e$. With $w=eX+e^2Z$, the other intersection on a line through 1 is represented by
$$
 v=Q(w)-2[e^2](zw)w .
$$
Take the binary quartic $f=-[e](zv^2)$ and rescale it by a square in $F$ to invariants
$$
 I=a^2-3b,\qquad J=9ab-27c-2a^3.
$$
The replay checks the rescaling and both invariants exactly. Local solubility follows directly from the Kummer test. Locally choose $x-e=zv_0^2$ on the curve away from the finitely many exceptional parameters, using continuity and the open subgroup of doubles. Then $v_0$ lies on the conic and scaling it to the parametrization multiplies 1 by a square in the quartic equation. Conversely a nonzero square value gives the abscissa $e+zv^2/(-[e](zv^2))$ in $F$ and square cubic value by the norm condition.

### Pairing calculation

Use [Fisher, §§2–3, Theorem 3.1 and Remark 3.3](https://www.dpmms.cam.ac.uk/~taf1000/papers/bq-ctp.pdf#page=3). The Jacobian model is $y'^2=x'^3-27Ix'-27J$, with $x'=9x+3a$, $y'=27y$ and resolvent root $\phi=-3e-a$. For each $f_i$ the replay forms Fisher's covariants $G_i,H_i$ and verifies $H_i^2=G_i(1,0)G_i$ and $G_i(1,0)/z_i\in K^{\times2}$. Set $b_i=G_i(1,0)$, choose $m_0^2=b_1b_2b_3$ and take
$$
 \gamma=[\phi^2]\left(b_2 b_3 H_1/m_0\right).
$$
Here $[\phi^2]=[e^2]/9$. It matters that the actual $b_i$ enter before coefficient extraction. An exploratory shortcut omitted a factor involving $z_1$ and gave incorrect nontrivial direct pairings. The replay uses the full formula and checks proportionality over $F$ with $[e^2](v_1 v_2(1,0)v_3(1,0)\sqrt{z_1z_2z_3})$.

The pairing of the first two classes is the product of Hilbert symbols $(f_2(1,0),\gamma(X,Z))$ at local points where $f_1(X,Z)$ is square and $\gamma(X,Z)\ne0$. At places where the first argument is square the symbol is automatically positive. We include all places above $2,3,5,7$ and primes of $W$, all denominators of $f_1,\gamma$, and the supports of $f_2(1,0)$ and the coefficient ideal of $\gamma$. This covers the discriminant since $4I^3-J^2$ is 27 times the cubic discriminant. Elsewhere Remark 3.3 applies. For the remaining finite places the replay verifies local samples before taking symbols. At the real places it checks signs by certified intervals, using $(1,0)$ except on the reverse curve at 127 where $(-1674,10000)$ works for both negative first arguments.

The table gives **all negative factors** for the replay's choice of square root. Real indices start at zero in increasing root order. Finite indices in PARI's prime decomposition are zero except where indicated.

| $W$ | Curve | Real indices | Rational primes below negative symbols | Product |
|---|---|---|---|---|
| 95 | direct | none | 2, 13, 29, 1693, 14897, 71993 | $+1$ |
| 95 | reverse | 3 | 2, 13, 15300767, 1165124042377 | $-1$ |
| 127 | direct | 0, 5 | 2, 61, 113, 2713 | $+1$ |
| 127 | reverse | 1 | 2, 7, 41 (index 2), 461 (index 2), 16937, 2326283, 539434053561277513 | $+1$ |

The reference is global and hence in the radical. Alternation and bilinearity now determine the whole pairing. At 95 reverse the radical has dimension one, so the rank is exactly one since there is no rational 2-torsion and the reference is nontorsion. In the other three cases the pairing vanishes on the entire group. At 95 direct the independent points above show why no rank drop was possible. At 127 both ranks remain between one and three.

## What remains at 127

The same four-coordinate argument gives a target for the direct curve. Here the defining polynomial modulo 127 is
$$
 (T-4)(T-5)^2(T-48)^2(T-72)^2
$$
and the power basis index is prime to 127. Use one coordinate at each of the three ramified places, removing the nonzero factor separately at each. The reference direction $1:-1$ gives
$$
 (62,17,32)
$$
in the order $5,48,72$. The replay and Lean check the first variation $24T^2+121T$ on these roots. At the simple place the reduction group has order 120 and $[120]C_0$ has formal parameter order one, so use $120\ell/127$ modulo 127. The argument above gives zero ramified coordinates and a nonzero simple coordinate for a solution with $127\mid Y$. Thus **such a solution would force direct rank at least two**. Finding two more global points whose ramified rows complete this reference to a basis would exclude it by the rank bound three. A rank-one proof would also suffice.

### Bounded search

The [direction data](../data/quartic_directions.json) fix fourteen pairs of elements of $F$ for each of eight covers, in the same order and coefficient convention as the cover file. These were chosen by reducing the quartics locally and using short lattice vectors for a positive definite form at the real embeddings. Only the resulting exact vectors enter the search claim.

On each cover take the linear combinations with coefficients in $\{-1,0,1\}$, excluding the zero vector and identifying opposite signs. The replay checks that the fourteen vectors are independent over $\mathbb Q$ and tests $(3^{14}-1)/2=2,391,484$ coefficient choices per cover. It rejects nonsquare reductions at degree-one primes of integrality, keeping zero residues, and tests any survivors exactly in $F$. No square value occurs on either reverse cover at 15 or the three selected covers on each curve at 127. This gives no height bound and no upper bound on rank. The second independent reverse point at 15 remains unverified, with rank between one and two. The direct argument bypasses that question.

## Verification boundary

Run `uv run scripts/verify_quartic_septic.py`, `uv run scripts/verify_quartic_second.py` and `lake build QuarticSeptic QuarticLogSeries QuarticSecond`. Lean checks seven cleared point equations and their first variations in a ring with a square-zero element. The replay matches those polynomials to the number-field coordinates, including the conversion to $x/u$. Lean also checks the central multiples, integrated-series estimate, determinants, linear independence criterion, conic identity, Fisher covariant identity and the radical calculation in coordinates.

The construction of the local maps and their connection with the formal logarithm, the elliptic descent and pairing theory, the number-field inputs, the Hilbert symbols and the search remain in the written proof and computation. This is a partial Lean formalisation.
