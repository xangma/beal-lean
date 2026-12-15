# Two elliptic quotients in the five septic trace fields

[Descent record](../research/results/descent.md#two-descent-in-five-septic-trace-fields) · [Exclusion record](../research/results/descent.md#two-places-on-septic-trace-curves) · [Series record](../research/results/descent.md#integration-of-ramified-logarithm-series) · [Replay](../scripts/verify_quartic_septic.py) · [Lean descent](../lean/QuarticSeptic.lean) · [Lean series](../lean/QuarticLogSeries.lean)

**Theorem.** Suppose $V,Y,Z$ are positive integers with
$$
 V^4+WY^2=Z^7,\qquad Z\ \text{even},\qquad \gcd(V,WY)=1.
$$
For $W=47,79$ one has $W\nmid Y$. For $W=95$ with $19\mid Y$ one must have $7\nmid V$ and $Z\equiv6\bmod8$.

The triple $(V,Y,Z)=(3,1,2)$ works at 47. The divisibility restriction matters because if $WY^2=U^a$ with $a\ge3$ and $W$ squarefree, then $W\mid Y$. The [earlier sieve](QuarticTracePower.md#scope) reduced this three-power problem with even $Z$ and $W<128$ to $W=15,47,79,95,127$. After this note, [four local coordinates](QuarticSecond.md) handle 15 and 95 and [dyadic descent](QuarticDyadic.md) handles 127.

**How to read the rank table.** Each trace square class gives two elliptic curves over the same degree-seven field. The five values of $W$ give six rows because two classes survive at 95. The [2-descent](#descent-results) uses the [square-class description of Barrera Salazar, Pacetti and Tornaría](https://sweet.ua.pt/apacetti/papers/2selmer.pdf#page=4). Its dimensions bound the ranks from above. A point of infinite order on each curve makes every entry of one an exact rank.

The [two-place comparison](#a-comparison-at-two-places) uses the three rank-one **direct** curves. A single rational multiplier must relate the logarithms of a candidate and a reference point at both places, up to sign. For $p\mid Y$ one place forces the multiplier to have $p$-adic valuation at most zero and the other at least one. [Lean checks](#what-lean-verifies) include the two maps and series estimates. The local fields, Selmer computations and interpretation of the logarithms also require the replay and written proof.

## Trace classes and elliptic maps

Use the [trace field](QuarticTraceUnits.md#fixing-the-field) and [unit enumeration](QuarticTracePower.md#two-power-conditions-in-one-field) with $m=7$. Write $s^2=-W$, $\lambda=(a_0+ds)/(a_0-ds)$, $\beta^7=\lambda$, $j=h(\mathbb Q(s))$, $1\le k\le6$ with $kj\equiv1\bmod7$, and
$$
 F=\mathbb Q(\beta+\beta^{-1}),\quad L=\beta^k+\beta^{-k},\quad M=s(\beta^k-\beta^{-k}).
$$
As in the [quintic construction](QuarticDescent.md#the-curve-of-global-directions), there are rational $A_1,B_1$ with
$$
 V^2\pm Ys=\lambda^k(A_1+sB_1)^7,\qquad
 Z=A_1^2+WB_1^2,\qquad 2(LA_1+MB_1)=u r^2,\quad r\in F^\times .
$$
The last condition uses only the trace square class. Indices below count distinct representatives $u$ in replay order starting at zero. These are units except for indices 0 and 1 at 95, of norm 49, corresponding to $7\mid V$. At 95 the [finite symbols](QuarticTraceUnits.md#the-finite-symbols) give $(Z\bmod8,1_{7\mid V},\text{shift})=(0,1,4)$ or $(6,0,2)$.

For every prime $p\mid W$, $A_1$ is a $p$-adic unit and $B_1$ integral by the norm equation, since the two summands have opposite valuation parity and $p\nmid Z$. Over $p$, $\beta$ reduces to a seventh root of unity. Thus $L$ is a unit, $M$ reduces to zero and the product of the seven reductions of $L$ is 2. Taking the norm of the trace square condition shows that $(2A_1)^7 2$ is a residue square since $\operatorname{Norm}(u)$ is a square. It follows that $A_1$ is a residue square, so $2L/u$ must be a square at every place above $p$ by Hensel. This removes indices 1 and 2 at 95 and leaves the six rows below.

Set $A=2A_1,B=2B_1,t=LA+MB=u r^2$, $Z_0=A^2+WB^2$, $J=MA-WLB$. We have $J^2=W(4Z_0-t^2)$, and $J\ne0$ since $M/L$ is irrational (its seven conjugates are distinct by the fractional linear expression in $\beta^{2k}$). Taking the norm of $t$ gives
$$
 t^7-7Z_0t^5+14Z_0^2t^3-7Z_0^3t=N^2,\qquad
 N=\sqrt{\operatorname{Norm}(u)}\operatorname{Norm}(r).
$$
Indeed the conjugates of $t$ run through the seven roots of this Dickson polynomial with the constant term subtracted. We get points on both curves over $F$.

| Curve | Right side of $y^2$ | $D$ | $x$ | $y$ |
|---|---|---|---|---|
| Direct | $x^3+14Dx^2+49D^2x+49D^3$ | $u$ | $-7uZ_0/t^2$ | $7uN/(rt^3)$ |
| Reverse | $x^3-6Dx^2+5D^2x-D^3$ | $Wu$ | $uW^2 Z_0/J^2$ | $uW^3 N/(rJ^3)$ |

[Lean](../lean/QuarticSeptic.lean) verifies both substitutions. These two elliptic quotients suffice for the comparisons below. We make no rank claim for the full genus-49 Jacobian.

## Descent results

The entries in the last two columns are **exact 2-Selmer dimensions**, each an upper bound on the Mordell–Weil rank over $F$. Every curve has rank at least one. In particular five ranks are exactly one.

| $W$ | $j$ | $a_0,d$ | $u$ index | reference $(A:B)$ | direct | reverse |
|---|---|---|---|---|---|---|
| 15 | 2 | 1,1 | 0 | $7:1$ | 3 | 2 |
| 47 | 5 | 9,1 | 0 | $9:-1$ | 1 | 1 |
| 79 | 5 | 7,1 | 0 | $7:-1$ | 1 | 1 |
| 95 | 8 | 13,3 | 0 | $1:0$ | 1 | 2 |
| 95 | 8 | 13,3 | 3 | $1:1$ | 3 | 3 |
| 127 | 5 | 1,1 | 0 | $1:-1$ | 3 | 3 |

Let $b^3+b^2-2b-1=0$, $B_0=\mathbb Q(b)=\mathbb Q(\zeta_7)^+$ and $K=FB_0$. Both cubics split over this cyclic cubic extension of $F$. A root $e$ is $-7D/(2-b)$ on the direct curve and $D/(2+b)$ on the reverse. The discriminants are $7^4D^6$ and $7^2D^6$. Neither curve has $F$-rational 2-torsion. Use the [Kummer description and local image sizes, §1](https://www.famaf.unc.edu.ar/~apacetti/papers/2selmer.pdf#page=4). The Selmer group consists of square classes in $K$ of square norm to $F$ lying in each local image, with a point of abscissa $x$ mapping to $x-e$. For each reference direction the replay substitutes the displayed abscissas, verifies both nonzero right sides are squares in $F$ and both classes are nonsquares in $K$. Thus both points have infinite order, since every odd-order point is divisible by two. A direction here need not itself give a primitive Beal triple.

### Certifying the degree-21 class group at 2

Only oddness of $h_K$ is needed. We give a regulator certificate so the large-field calculation does not assume GRH. The splitting group on the seven traces is the full affine group of the line over $\mathbb F_7$. Indeed $\mathbb Q(s)$ is disjoint from $\mathbb Q(\zeta_7)$ and adjoining $\beta$ over their compositum has degree seven by the valuation at two. The actions fixing $s$ already give all translations and all multipliers on the traces. Those negating $s$ act by affine permutations too. On $b$ the action is the multiplier modulo sign, since $b$ is a sum of inverse seventh roots. In particular $B_0$ lies in the trace splitting field.

The permutation character of $K$ is the product of the characters of $F$ and $B_0$ by coprimality of their degrees. It equals the character of $B_0$ plus three times that of $F$ minus three trivial characters. Indeed multipliers different from one fix exactly one trace index and multiplier one fixes every cubic index. By [Artin formalism and the class number formula](https://pub.math.leidenuniv.nl/~smitbde/papers/2001-desmit-brauerkuroda.pdf#page=1),
$$
 \zeta_K=\zeta_{B_0}(\zeta_F/\zeta_{\mathbb Q})^3,\qquad
 h_K R_K=R_{B_0} R_F^3 .
$$
The replay verifies $D_K=D_{B_0}D_F^3$ for absolute discriminants and certifies class number one and fundamental units for both smaller fields. All fields are totally real, so the powers of two cancel.

Take the 20 candidate units returned for $K$ together with $-1$. We check integrality, absolute norm one and independence of their square classes by signs, dyadic unit residues and additional quadratic Hilbert symbols as needed. Thus their index $I$ is finite and odd by Dirichlet's theorem. The absolute logarithmic minor $R'$ of these 20 units satisfies
$$
 \left|R'/(R_{B_0}R_F^3)-1\right| < (2^{21}D_K)^{-1}.
$$
All five inequalities use Arb ball arithmetic at 900 bits. Exact sign changes in disjoint rational intervals of width $2^{-640}$ certify all real roots before evaluation. In particular the ordering of the three real roots above any embedding is checked by disjoint enclosures. A preliminary floating-point ordering at 127 lost precision for a small conjugate and gave a spurious smaller bound. Only the certified order is used here.

Minkowski gives an integral ideal of norm at most $\sqrt{D_K}$ in each class. Summing over these ideals gives $h_K\le D_K\zeta_K(2)<2^{21}D_K$. The ratio in the inequality is $I/h_K$, so $|I-h_K|<1$. Consequently $h_K=I$ is odd. When a prime generator in $K$ is used below, the replay checks integrality, valuation and absolute norm directly.

### Global columns and local conditions

For a finite place of $F$ where $K$ stays a field, the square norm condition forces even valuation because the residue degree is odd. At odd such places it also forces a local square since restriction on square classes is injective and both local square class groups have order four. At a split odd place away from 7 with even valuation of $D$, scale out the square factor in $D$ first. The roots are integral with pairwise unit differences. The three factors $x-e_i$ have even valuations, since either only one can have positive order or all have the same negative order, and their product is square. This also holds at a root by continuity. Conversely the unit classes of square norm form a group of dimension two, the local image dimension because the 2-torsion splits. Thus no further conditions are needed there.

The only possible odd valuations occur over a split place above 7 or a split place with odd order of $D$. At two there is a single inert place over $F$. There is one exceptional split place for each curve at 47 and 95 (over 7), and for the reverse curve at 127 (over 127). All other rows have none. The replay checks the decompositions and uses that $u$ is integral of norm 1 or 49.

The global unit classes of square norm have dimension $21-7=14$, since restriction splits the norm modulo squares. We select 14 independent products $v\sigma(v)$ from the candidate units, with $\sigma(b)=b^2-2$. At the exceptional split place add two such products from prime generators with independent parity vectors. This covers all allowable parity patterns by the norm condition. A class with all valuations even is a unit times a square by oddness of $h_K$. Thus there are exactly 14 or 16 columns.

* At each real place the two largest roots must give matching signs. With positive norm this is precisely the local image.
* At two the local image has dimension seven, the local degree plus the dimension of rational 2-torsion, which is zero here. After removing even valuations, compute unit classes modulo squares modulo 8. This is exact since every element of $1+8\mathcal O$ is square by Hensel. The replay finds seven independent local point classes. It uses Newton steps from $x=0$ with proposed ordinates $1+\pi^i$, $1\le i\le7$, and the additional abscissas in the script, encoded by binary digits in powers of the uniformizer $\pi$. Each right side is tested for local squareness before use. Reduce every global column modulo the span of the seven classes.
* At the exceptional odd place use the three embeddings into one completion. Record the parity and unit square bit for each coordinate with a common uniformizer. The latter bit is the Hilbert symbol of the unit part against that uniformizer. The torsion point at $e_i$ gives $e_i-e_j$ for $j\ne i$ and the product of those two entries in position $i$, by continuity and square norm. The replay checks dimension two for their span, so they fill the local image. Again reduce the global columns modulo it.

The finite local dimensions used here also follow from the index of doubling on a sufficiently small formal subgroup, where it is multiplication by two on the local additive lattice. Passing to the full compact group adds the dimension of the kernel.

The replay outputs the column count, then cumulative binary ranks after the real, dyadic and exceptional odd tests, and finally the kernel dimension. It checks ranks with PARI and by bit elimination. The [Lean tables](../lean/QuarticSeptic.lean) encode each row with bit zero for the first column. Replacing $x$ by $\min(x,x\mathbin{\mathrm{xor}}y)$ clears the highest bit of pivot $y$ if present. Each new pivot vanishes in all earlier pivot positions, so the number of pivots is the rank.

## A comparison at two places

Use only the direct curve for the three rank-one rows. Put $p=47,79,19$ respectively. The places over $p$ have $(e,f)=(1,1),(2,3)$. Indeed $\lambda$ reduces to one, and Hensel lifts its seventh roots in the compositum of $\mathbb Q_p(s)$ with the unramified field containing $\zeta_7$. The root reducing to 1 gives the simple trace. The other six form a single orbit under inversion and the $p$-power action on seventh roots. In the larger local field use $v_s(s)=1$, $v_s(p)=2$.

Suppose $p\mid Y$. Write $z=B_1/A_1$ and set
$$
 h=\beta^{2k}\frac{1+sz}{1-sz},\qquad
 h^7=\frac{V^2\pm Ys}{V^2\mp Ys},\qquad
 X=x/u=\frac{-7h}{(1+h)^2}.
$$
The last formula follows from $t^2/Z_0=2+h+h^{-1}$. Locally divide the ordinate by $u\sqrt u$, adjoining the square root of the unit $u$ by at most an unramified extension. We work on the good model
$$
 E_0:\quad y^2=X^3+14X^2+49X+49 .
$$
Denote the image of the hypothetical point by $P$, and that of the global reference point by $G$. At each place $\eta$ denotes the seventh root of unity reducing to $h$. Since $p\mid Y$ and $p\nmid V$, we have $h^7\equiv1\bmod s^3$, hence $h\equiv\eta\bmod s^3$ by the unit derivative. The point $C$ obtained at $h=\eta$ lies in an unramified extension of $\mathbb Q_p$. Indeed its abscissa is unramified and its ordinate is a unit. At $\eta=1$ it is $(-7/4,\pm7/8)$. Otherwise equality of the abscissa with a root modulo $p$ would give $\eta+\eta^{-1}=-(\zeta+\zeta^{-1})$ for some seventh root $\zeta$, forcing $\eta=-\zeta^{\pm1}$ in odd characteristic.

For the reference slope $z_*=B/A$ the corresponding value satisfies
$$
 h_*/\eta\equiv 1+2s\left(z_*+\frac{2kd}{7a_0}\right)\pmod{s^2}.
$$
This follows by expanding $\beta^7=(a_0+ds)/(a_0-ds)$ at its residue root. The three numerators $7a_0 B+2kd A$ are $-9,-7,6$ respectively. Thus $v_s(h_*-\eta)=1$. Subtracting two abscissas gives the numerator $7(h-h_*)(hh_*-1)$ over a unit denominator.

Use the elliptic logarithm $\ell$ with respect to the invariant differential of $E_0$, defined by multiplying into the formal group and dividing the formal logarithm by the multiplier. The multiplier can be divisible by $p$. On the formal group the [logarithm](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=145) preserves the order of the parameter since $p\ge19$ and the absolute ramification index is at most two. Its kernel on the full group is torsion. For points with equal reduction and unit ordinate, the order of the parameter of their difference equals that of the abscissa difference, by the chord with the negative of the second point. Choose signs locally to match reductions.

### The simple place

Here $\eta=1$ and $X+7/4=7(h-1)^2/(4(h+1)^2)$. Consequently $\ell(P)-\ell(C)$ has $p$-order at least three and $\ell(P)-\ell(G)$ has $p$-order at least one. The following multiples of $C$ are formal.

| $p$ | $n$ | $v_p(-X([n]C)/y([n]C))$ | $v_p(\ell(P))=v_p(\ell(C))$ |
|---|---|---|---|
| 47 | 43 | 1 | 1 |
| 79 | 79 | 1 | 0 |
| 19 | 19 | 2 | 1 |

The replay uses exact rational multiplication. Lean uses the integral rescaling $(4X,8y)$ and a Jacobian ladder modulo $p^3$, starting from $(-7,7)$. The final numerator coordinates are units, so the order of the projective denominator is the formal parameter order. The rescaling uses only units. Subtracting $v_p(n)$ gives the last column.

In particular $P$ is nontorsion. Since $G$ is also nontorsion and the rank is one, $\ell(P)=q\ell(G)$ with the same nonzero $q\in\mathbb Q$ at both places up to sign. Here **$v_p(q)\le0$** since $\ell(G)$ has order at least the smaller of 1 and $v_p(\ell(P))$.

### The ramified place

Here $\eta^2\ne1$. The difference formula gives
$$
 v_s(\ell(P)-\ell(G))=1,\qquad v_s(\ell(P)-\ell(C))\ge3 .
$$
The first difference is nonzero. The ratio $\ell(P)/(\ell(P)-\ell(G))=q/(q-1)$ is rational by rank one, using the local choice of sign for $q$, so $v_s(\ell(P))$ is odd. This uses the ratio with the **difference**, since two logarithms of equal order can cancel. The logarithm of $C$ belongs to an unramified field, hence has even order if nonzero. The second inequality forces $v_s(\ell(P))\ge3$. It follows that $v_s(\ell(G))=1$, giving **$v_p(q)\ge1$**, a contradiction. This proves the stated exclusions.

## What Lean verifies

Run `uv run scripts/verify_quartic_septic.py` and `lake build QuarticSeptic QuarticLogSeries`. The replay regenerates all twelve input matrices and checks them against the Lean file. The kernel checks the elliptic maps and cubic roots, the binary elimination evaluations, abscissa identity, first-order power expansion, reference offsets, formal parameter orders and the contradiction from the two sets of valuation hypotheses.

[QuarticLogSeries](../lean/QuarticLogSeries.lean) also addresses the analytic step of the [quintic slope calculation](QuarticRankThree.md#from-a-finite-calculation-to-all-slopes). In a complete ultrametric normed field take $0<\rho<1$ with $\rho^4=|p|$ and $|n|=\rho^{4v_p(n)}$ for positive integers. For $p\ge7$ and $n\ge0$ we have $4v_p(n+3)\le n$. Integrating a derivative coefficient of order $n+2$ bounded by $\rho^{2(n+2)}$ therefore gives an order-$n+3$ coefficient bounded by $\rho^{n+4}$. Lean derives the integer norm identity in $\mathbb Q_p$ and takes it as a hypothesis over an extension.

For a tail $T(x)=\sum_{n\ge0}a_n x^{n+3}$ with $|a_n|\le\rho^{n+4}$, Lean proves convergence on the closed unit disk and
$$
 |T(x)-T(y)|\le\rho^4|x-y|.
$$
Thus $bx+cx^2+T(x)$ is injective within a residue class if $|c|\le1$ and its quadratic part has unit derivative there. The formal logarithm norm lemma applies the coefficient estimate to the integral of $(1+\sum_{n\ge0}a_n t^{n+2})\,dt$ with integral coefficients. The resulting logarithm has norm $|t|$ for $|t|\le\rho^2$.

The curve-to-series identification, global and local descent theory, class number argument, construction of the local data and passage from rank to rational logarithm ratios remain in the written proof and replay. The Lean results do not constitute an end-to-end formalisation.
