# Counting septic triples by divided differences

[General criterion](../research/results/quartic.md#dyadic-divided-differences-for-septic-traces) · [Application](../research/results/quartic.md#nine-septic-triples-below-512) · [Replay](../scripts/verify_quartic_uniform.py) · [Lean](../lean/QuarticUniform.lean)

**Result.** Suppose $V,U,Z>1$ are pairwise coprime integers,
$V^4+U^a=Z^7$, $a\ge3$, and $Z$ is even. Write $U^a=WY^2$ with $W$ squarefree and $Y>0$.
For $W<512$ the following table gives **upper bounds** on the number of distinct triples $(V,Y,Z)$. All omitted pairs are excluded.

| $W$ | $z=Z\bmod8$ | Bound |
|---|---|---|
|183|2|1|
|199|0|1|
|311|4|1|
|367|2|1|
|367|6|1|
|383|6|1|
|439|4|1|
|479|2|2|

Thus $W<183$ is excluded and there are at most nine triples below 512, with no height or exponent cutoff. A triple could label more than one representation of $WY^2$ as a power. No row asserts existence.

## A criterion independent of the size of W

Start with $V^4+WY^2=Z^7$, positive integers, $\gcd(V,WY)=1$, squarefree $W\equiv7\bmod8$ and even $Z$. Assume $7\nmid j=h(\mathbb Q(\sqrt{-W}))$. Fix the [trace field and orientation](QuarticTraceUnits.md#fixing-the-field), a square class $[2t]=[u]$ in $F$ with dyadic unit representative, and $z=Z\bmod8$. Use the [direct curve](QuarticSeptic.md#trace-classes-and-elliptic-maps)
$$
 E_u:\ y^2=x^3+14ux^2+49u^2x+49u^3.
$$
In the **unscaled** convention $s^2=-W$, $b=\beta^k(A_1+sB_1)$, $b^7=f=V^2\pm Ys$, $t=b+Z/b$. The trace point has $x=uX$ with $X=-7Z/t^2$. Indeed doubling $A_1,B_1$ in the elliptic map multiplies both numerator and denominator of $X$ by four.

Let $D=F_2=\mathbb Q_2(\pi)$, $\pi^7=2$, $v(\pi)=1$. The cyclic cubic splitting field $K=F(\zeta_7+\zeta_7^{-1})$ stays a field over $D$ since two has order three modulo seven up to sign and $D$ is totally ramified. The three roots $e,e',e''$ are units there (divide by $u$ and reduce modulo $\pi$ to get $X^3+X+1$). In particular local doubling is injective. Use the [Kummer map](QuarticSeptic.md#descent-results) $\kappa(P)=[x(P)-e]$, with $\kappa(O)=0$, writing square classes additively.

Take any subspace $B$ of global square classes in $K$ containing $\kappa(E_u(F))$. Write $L_2$ for its dyadic image and $d_0$ for the dimension of the kernel on $B$. Define local classes
$$
 T(w)=[(1-e'w/u)(1-e''w/u)],\qquad
 T_1=T(\pi^{10}),\quad T_2=T(\pi^6(1+z/\pi^2)),\quad C_*=[-7u-e].
$$
Then in the fixed class and residue the following bounds hold.

* If $d_0=0$ and $T_1\notin L_2$, there is at most one triple.
* If $d_0=0$ and $T_2\notin L_2$, there are at most two triples.
* If $z=0$, $d_0=1$ and $C_*,T_1$ are independent modulo $L_2$, there is at most one triple.

The test compares hypothetical solutions with one another. It requires neither generators nor a known global point of the desired kind.

## One local parameter

Choose the embedding over the oriented prime where $\operatorname{ord}_2(f)=1$. Then $b/\pi$ is in $\mathbb Q_2^\times$ since $f/2$ is a unit with a unique seventh root in $\mathbb Q_2$ and $D$ contains no nontrivial seventh roots of unity. We have $f/2=V^2-\bar f/2\equiv1\bmod8$ since $\operatorname{ord}_2(\bar f/2)\ge5$. Hence $b/\pi\equiv1\bmod8$. Put
$$
 q=Z/(b/\pi)^2,\qquad R=q/\pi^2,\qquad X(R)=-7R/(1+R)^2.
$$
Thus $q\in z+8\mathbb Z_2$, $v(R)\ge5$, and two parameters $R$ in this disk differ to order at least 19. The expression for $X$ follows from $t=b(1+R)$.

Distinct triples have distinct $q$. Otherwise $b/b'$ belongs to $\mathbb Q(s)$ and its square is $Z/Z'$, also its norm. Therefore $b/b'$ is rational. Comparing seventh powers makes the primitive integer pairs $(V^2,\pm Y)$ and $(V'^2,\pm Y')$ proportional, hence equal by positivity of the first entries. The equation determines $Z$.

Since $2t=\pi^8(b/\pi)(1+R)$, its local class equals $[1+z/\pi^2]$. Here and below a unit congruent to 1 to order at least 15 is square by Hensel since $v(2)=7$. Choose a **local** unit $d$ with $U_0=u/d^2=1+z/\pi^2$. Set $H=y/(ud)$ so
$$
 H^2=U_0 f_0(X),\qquad f_0(X)=X^3+14X^2+49X+49,\qquad
 f_0(X(R))=49(1+R^7)/(1+R)^7.
$$
We may choose the sign of each global point so its normalized ordinate follows the same analytic branch on this disk. Around any base $r$ with a point, the ratio of the squared ordinates is $1+O(\pi^{19})$, with the bound holding coefficientwise in $(R-r)/\pi^{19}$. The binomial square root converges there (the $n$th coefficient loses at most $14n$ orders), giving $H-H(r)=O(\pi^{12})$.

## Two divided differences

In the formal group at infinity take $t_f=-X/H$ and differential $dX/(2H)$. These are unit rescalings of the original parameter and invariant differential, normalized so the leading coefficient is one. The [formal group construction and logarithm, Silverman IV ``4–6](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=145) give an integral differential, even in $t_f$ because inversion negates $t_f$. Integration divides only by odd integers. Consequently the logarithm $\ell=t_f+O(t_f^3)$ and its compositional inverse are integral and converge on the whole maximal ideal, where they are inverse isometries. In particular this argument works at orders three and five.

Writing $P(R)$ for the local point, let
$$
 G(h)=\ell(P(r+h)-P(r)),\qquad v(h)\ge19.
$$
This is a single convergent power series on the disk. Indeed the inverse slope $m=(X(r+h)-X(r))/(H(r+h)+H(r))$ has order at least 12 there, also coefficientwise in $h/\pi^{19}$ since the denominator divided by $2H(r)$ is 1 to order at least five. The reciprocal difference abscissa is $U_0 m^2/(1-U_0 m^2(14+X(r+h)+X(r)))$ by the chord formula. Substituting the line into $-X/H$ at the difference gives $m$ times a unit series, including at zero. This places the differences inside the formal group.

Translation invariance and the substitution for $f_0$ give
$$
 G'(h)=A(r+h),\qquad A(R)=\frac{X'(R)}{2H(R)},\qquad
 4U_0A(R)^2=\frac{(1-R)^2(1+R)}{1+R^7}.
$$
Write $A(r+h)/A(r)=\sum_{j\ge0}c_jh^j$. Then $c_0=1$, $v(A(r))=-7$, and
$$
 c_1=-\frac1{1-r}+\frac1{2(1+r)}-\frac{7r^6}{2(1+r^7)},\qquad
 2c_1\equiv-1\bmod\pi^5.
$$
The square of the series has integral coefficients $b_j$ by the rational formula. For $j\ge1$,
$2c_j=b_j-\sum_{i=1}^{j-1}c_i c_{j-i}$ gives $v(c_j)\ge7-14j$ by induction. **At $j=3$ use $2c_3=b_3-2c_1c_2$ to get $v(c_3)\ge-28$.**

For nonzero distinct offsets $h,k$ in the disk, define
$$
 D_1=\frac4{\pi^2}\frac{G(h)}h,\qquad
 D_2=\frac{16}{\pi^4}\frac{G(h)/h-G(k)/k}{h-k}.
$$
They are respectively 4 and 16 times the divided differences in **$q$**. Hence their coefficients on the global point differences' logarithms belong to $\mathbb Q_2$. Termwise integration yields
$$
 D_1=\frac{4A(r)}{\pi^2}(1+O(\pi^5)),\qquad
 D_2=\frac{8A(r)c_1}{\pi^4}(1+O(\pi^5)).
$$
Indeed let $d_j$ be the stated lower bound on $v(c_j)$. Relative to the leading term the first error has order at least $d_j+19j-7v_2(j+1)$ for $j\ge1$. The second has order at least $d_j+19(j-1)+14-7v_2(j+1)$ for $j\ge2$ by factoring $h^j-k^j$. There is no loss when $h,k$ are very close. Both bounds are at least five. For $j=1,3$ substitute directly, and otherwise use $7v_2(j+1)+3\le5j$ for $j\ge2$, $j\ne3$, from $7n+8\le5\cdot2^n$ for $n\ge3$ and the small cases. These errors tend to zero since $v_2(j+1)\le\log_2(j+1)$.

Let $Q_i$ be the local formal points with logarithms $D_i$ of orders five and three respectively. For $w=1/X(Q_i)$ we have
$$
 w=U_0t_f^2(1+14w+49w^2+49w^3)\equiv U_0D_i^2\bmod\pi^{15}.
$$
Indeed $v(w)=2v(t_f)\ge6$ and $t_f-D_i$ has order at least nine. Squaring a relative factor $1+O(\pi^5)$ gives $1+O(\pi^{10})$. With $B_1=4U_0 A(r)^2\equiv1+r\bmod\pi^{10}$, the two leading squares times $U_0$ are $\pi^{10}B_1$ and $\pi^6 B_1(2c_1)^2$. Thus
$$
 1/X(Q_1)\equiv\pi^{10},\qquad 1/X(Q_2)\equiv\pi^6(1+z/\pi^2)\pmod{\pi^{15}}.
$$
Since the three root factors multiply to a square, the class of $x-e$ equals that of $(x-e')(x-e'')/x^2$. Hensel now gives $\kappa(Q_i)=T_i$.

## Passing from local comparisons to a global obstruction

Write $\Gamma=E_u(F)\subset E_u(D)$. Call a subgroup $S$ saturated here if $2P\in S$ implies $P\in S$. When $d_0=0$, $\Gamma$ is saturated. Indeed the global class of a local double in $\Gamma$ must vanish by injectivity, so it has a global half. Local halves are unique.

If $S$ is saturated and contains $\Gamma$, any formal point $Q$ whose logarithm is a $\mathbb Q_2$-linear combination of logarithms of formal points of $\Gamma$ satisfies $\kappa(Q)\in\kappa(S)$ locally. To see this, multiply by $2^n$ to clear denominators and approximate the resulting coefficients by integers modulo $2^{n+1}$. The formal logarithm is an isomorphism onto the maximal ideal, so the integer combination is $2^n(Q+2J)$ for some local formal $J$. Cancel $n$ doublings inside $S$. This proves the assertion using just finite precision. Two or three distinct triples would supply $Q_1$ or $Q_2$ respectively. Taking $S=\Gamma$ proves the first two tests.

### A one-dimensional kernel

Suppose $z=0$ and a triple exists, giving a global point $P$. Now $U_0=1$. In the normalized coordinates take $C=(0,\pm7)$ on the same branch at $q=0$. Its local half is $(-7,\mp7)$ by the horizontal tangent, of class $C_*$. Apply the first comparison with base $0$ and the given $q$. The resulting point $Q_1$ has class $T_1$ and
$$
 \ell(P-C)=(q/4)\ell(Q_1).
$$
Since $q\in8\mathbb Z_2$, a local half $p$ of $P$ is the half of $C$ plus the formal point with logarithm $(q/8)\ell(Q_1)$. Consequently $\kappa(p)=C_*+\epsilon T_1$ with $\epsilon=(q/8)\bmod2$.

Independence modulo $L_2$ puts this class outside $L_2$. Thus $P$ has no global half, and its global class spans the one-dimensional kernel. The subgroup $S=\Gamma+\mathbb Zp$ has two cosets over $\Gamma$ and is saturated. In fact $2J\in S$ must lie in $\Gamma$ since the other coset has nonvanishing local class. Its global class is zero or that of $P$, so $J$ is in $\Gamma$ or $\Gamma+p$ by uniqueness of halves. Independence also gives $T_1\notin L_2+\langle\kappa(p)\rangle$. Two distinct **global** triples now contradict the first comparison with this $S$. The point $C$ was needed only locally.

## Replay below 512

The [previous theorem](QuarticDyadic.md) covers $W<128$. In the Beal setting $W\mid Y$ and $W\equiv7\bmod8$. Run `uv run scripts/verify_quartic_uniform.py` with assertions enabled. The following disjoint steps account for all 39 squarefree candidates in $[128,512)$.

1. In 11 cases $7\mid j$ but $W\ge2^{j/7+2}$, contradicting the [ideal class bound](QuarticTraceSupport.md#how-many-fields-need-to-be-tested).
2. At $231,399,455$ the [ramified test](QuarticTracePower.md#a-prime-dividing-the-squarefree-part) requires $7\mid d$ in $a_0^2+Wd^2=2^{j+2}$. The values $5,25,3$ fail.
3. The [unit symbol test](QuarticTraceUnits.md#the-finite-symbols) eliminates 12 more. The script constructs integral unit witnesses, checks their characteristic polynomials and uses all shifts and allowed valuation patterns.
4. For the remaining 13 fields certify the class group and fundamental units with `bnfcertify`. The class numbers are one except at 479, where $h_F=7$. The [trace class enumeration](QuarticTracePower.md#two-power-conditions-in-one-field) works because an ideal whose square is principal is principal in an odd class group. Where the two exceptional primes over seven occur the script checks their generators directly. Test all signs and products of the six units modulo squares, check $[u]=[1+z/\pi^2]$ at two, and impose the [necessary square condition](QuarticSeptic.md#trace-classes-and-elliptic-maps) on $2L/u$ at every prime above $W$, with $L=\beta^k+\beta^{-k}$. This eliminates $143,247,255,295,319,471$. Each displayed row retains exactly one class, an integral unit of norm one.

For the seven surviving fields use the [degree-21 regulator proof](QuarticSeptic.md#certifying-the-degree-21-class-group-at-2) with the following adjustment. The same affine permutation identity applies because $W\ne7$ and $7\nmid j$. With $B_0=\mathbb Q(\zeta_7)^+$ of class number one, the exact ratio is
$$
 \frac{R'}{R_{B_0}R_F^3}=\frac{I h_F^3}{h_K}.
$$
The script certifies that its distance from $h_F^2$ is less than $1/(2^{21}D_K)$ with Arb. Since $h_K<2^{21}D_K$ the two integers $I h_F^3$ and $h_K h_F^2$ agree. Thus $h_K=Ih_F$ is odd, including at 479. Here $I$ is the certified odd index of the candidate units including $-1$.

There is only one prime of $K$ over each of two and seven. By the [local valuation argument](QuarticSeptic.md#global-columns-and-local-conditions), take $B$ to be the classes of units with square norm and matching signs at the two largest roots at every real place. These conditions suffice **as an upper bound**. The fourteen independent norm-kernel unit columns are tested by seven sign rows and 22 dyadic unit rows. The latter use units modulo eight modulo squares, which detect local square classes since $v(8)=21>14$. The lift of $\pi$ satisfies $v(\pi_{\rm lift}^7/2-1)>14$, sufficient by Hensel for both targets. The matrix kernel has dimension $d_0$. Append each target as a column with zero sign entries and its local unit bits. Nullity stays constant precisely when the new target is independent modulo $L_2$ and the earlier targets.

| Rows | Initial nullity | After $T_1$ | After additional target |
|---|---|---|---|
|183, 311, both 367, 383, 439|0|0| |
|199|1|1|1 with $C_*$|
|479|0|1|1 with $T_2$|

Thus at 479 the linear test alone is inconclusive. The second divided difference excludes a third triple. This gives the bounds in the opening table.

## Verification scope

`lake build QuarticUniform` verifies the substitution and differential identity, integration losses, cubic improvement, divided monomial estimate, precision transfer to reciprocal abscissas, cancellation and the saturation repair under the specified hypotheses. It evaluates the elimination algorithm on all eight matrices with `decide +kernel`. The script compares the rows to Lean and checks every rank independently with PARI. The trace construction, analytic and Kummer theory, number field certificates, interpretation of the matrices and final count use the written argument and computation. The next question is whether even a **first** triple exists in any row. Comparing distinct global solutions alone cannot answer it.
