# Which coefficient keeps a prime of depth two modulo four?

[Question](../research/results/squares.md#projective-conductor-of-the-quartic-comparison) · [Local theorem and ordering](../research/results/quartic.md#quartic-inertia-and-the-common-ordering) · [Exponent bound](../research/results/quartic.md#odd-target-bound-from-one-quartic-coefficient)

Let $X+Y=H$ be a primitive equality in three positive nonunit powers, at any height. This includes a least counterexample. Write $D=\operatorname{sf}(XYH)$, the squarefree part modulo squares. Take **either** odd term $T$ which is not a fourth power and **any** actual prime label $r\ge5$ on it, so $T=z^r$. Call its companions $U,V$. For a whole term $W$ put
$$
 Z(W)=\{q\text{ odd prime}:v_q(W)\equiv2\bmod4\},\qquad
 Z_r(W)=Z(W)\setminus\{r\}.
$$
The sets on distinct terms are disjoint, and all their primes are outside $2D$.

**Theorem.** In the [quartic comparison](OddQuarticExponents.md#the-curve-and-its-places-away-from-the-coefficients) with $U$ first, projective residual inertia at an odd $q\nmid 2D$, $q\ne r$, has order **two exactly on $Z_r(U)$** and is trivial elsewhere. In particular every prime in $Z_r(V)$ disappears projectively. The simultaneous criterion in the question is
$$
 \boxed{ Z_r(U)=\varnothing\quad\text{or}\quad Z_r(V)=\varnothing. } \tag{1}
$$
One must put a companion with empty set first. A prime from each set obstructs both orders, irrespective of fourth-power redistribution, signs or scalar twists. This conclusion concerns this pair of comparisons and their projectivizations. Whether every actual Beal equality satisfies (1) remains open.

## Which choices change the curve?

Use positive fourth-power-free $a,b$ with $U=ax^4,\ V=by^4$. Write $U+\epsilon V=\sigma T$. For the height target the signs are both positive. For a summand target use the difference in either order, absorbing the sign of the right side in the odd root $z$ when needed. Put
$$
 d=-\epsilon ab,\quad K=\mathbb Q(\sqrt d),\quad
 u=ax,\quad w=ay^2,\quad h_\pm=u^2\pm w\sqrt d,\quad
 h_+h_-=a^3\sigma T.
$$
Use $K=\mathbb Q$ for a square $d$. In coordinates $\xi,\nu$ the curve is
$$
 \nu^2=\xi^3+A\xi^2+C\xi,\qquad A=4u,\quad C=2h_+,\qquad
 \Delta=2^9 h_+^2 h_- .
$$
The projective action on $G_K$ is that on the curve's $r$-torsion by [the rational extension (5)–(7)](OddQuarticExponents.md#extending-the-action-to-the-rationals). Either square root of $d$ works. Exchanging them gives the other curve related by a two-isogeny and the $-2$ twist, also in the split case by the same quotient formula. See [Pacetti–Villagra Torcomian, Proposition 2.2](https://arxiv.org/pdf/2007.11486v3#page=5).

More generally replace $(x,y)$ by $(m x,n y)$, $(a,b)$ by $(ka/m^4,kb/n^4)$, and $\sqrt d$ by $k\sqrt d/(m^2 n^2)$, for nonzero rational $k,m,n$. This includes root signs and allows an overall scaling or negation of the equation, even before requiring the new right side to be an $r$th power. It sends $(A,C)$ to $(cA,c^2 C)$ with $c=k/m^3$, a quadratic twist. The field is unchanged. Thus these choices and arbitrary scalar twists leave the projective inertia below unchanged. Once the order is fixed the two summands of the signed expression are fixed up to the common multiplier, so these rescalings exhaust rational choices of nonzero fourth roots with their compensating coefficients.

## Inertia at an odd coefficient prime

Take $q\in Z_r(U)\cup Z_r(V)$. In the normalized model $v_q(d)=2$, so $K$ is unramified or split at $q$ and $I_q\subset G_K$. At each place over $q$ use $v(q)=1$. In particular $v(\sqrt d)=1$. The following computations include $q=3$.

* **Second position.** For $q\in Z_r(V)$ we have $v_q(b)=2$, $u$ a unit, and $v(w\sqrt d)=1+2v_q(y)>0$. Both $h_\pm$ are units, and the model has good reduction.
* **First position.** For $q\in Z_r(U)$ we have $v_q(a)=2$, $v(u)=2+j$ with $j=v_q(x)\ge0$, and $v(w\sqrt d)=3$. Hence $v(h_\pm)=3$ with no cancellation. The three valuations of $A,C,\Delta$ are $2+j,3,9$.

For the first coefficient, pass over the maximal unramified extension to $\pi^4=q$. This is a tame cyclic extension of degree four. Substitute $\xi=\pi^6 x',\ \nu=\pi^9 y'$. In the valuation with $\pi$ of value one the new coefficients have values $2+4j,0$ and the discriminant has value $36-36=0$. The reduction is
$$
 y'^2=x'^3+\bar C' x',\qquad \bar C'\ne0.
$$
A generator sending $\pi$ to $i\pi$, $i^2=-1$, acts on reduced points by
$(x',y')\mapsto(-x',\bar i y')$. Indeed applying it to the original coordinates and then dividing by the chosen powers of $\pi$ gives the multipliers $i^6,i^9$ since inertia fixes residue classes. The square of this action is negation.

Reduction identifies geometric $r$-torsion with that on the good special fibre since $q\ne r$ (injectivity over each finite field of definition and order $r^2$ on both sides). The determinant on inertia is one by the Weil pairing. [Silverman VII.3.1 as stated in Genao, Proposition 7.3.1](https://tylergenao.com/wp-content/uploads/2025/07/notes-on-the-arithmetic-of-elliptic-curves-july-6-2025.pdf#page=122) · [Genao, Proposition 3.8.3](https://tylergenao.com/wp-content/uploads/2025/07/notes-on-the-arithmetic-of-elliptic-curves-july-6-2025.pdf#page=105)

Thus before scalar twisting a generator has square $-I$ and determinant one. Its eigenvalues are the **two distinct** square roots of $-1$ over $\overline{\mathbb F}_r$. Even semisimplification retains their ratio $-1$. The inertia image is cyclic of order four, projectively two, with untwisted Artin exponent two. A scalar cannot kill both characters. Among scalar twists of the normalized rational descent below by characters of $G_{\mathbb Q}$, the minimum exponent is one if $q\equiv1\bmod4$ (cancel either character using a quartic character modulo $q$), two if $q\equiv3\bmod4$ (a tame scalar invariant under Frobenius has order dividing $q-1$, and a wild scalar leaves no invariants).

For the remaining odd $q\nmid D$, $q\ne r$, the coefficients $a,b$ are units. There is good reduction unless $q\mid T$. At $q\mid T$ the multiplicative discriminant valuation is $v_q(T)$ or $2v_q(T)$, divisible by $r$, and the residual inertia is trivial by [the Tate calculation (4)](OddQuarticExponents.md#the-curve-and-its-places-away-from-the-coefficients). This proves the theorem, including the quantifier over a single ordering.

## A bound using only one set of depth-two primes

Write $P(1)=1$, let $P(n)$ denote the largest prime divisor for $n>1$, and put $m(W)=\max(\{1\}\cup Z(W))$. Let $t$ be the **least** prime divisor of $T$ and put
$$
 B_T=\max\{5,\ t,\ P(\operatorname{sf}(UV)),\ \min(m(U),m(V))\}.
$$
**Corollary.** Every such $r$ satisfies $r\le F(B_T)$, with exactly [the computable function (1) in OddQuarticExponents](OddQuarticExponents.md#exponents-on-both-odd-terms-from-the-fourth-power-free-part). Here $B_T\le P_4$. Indeed $T$ is odd and not a fourth power, and the [odd-term witness](FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term) ensures $P_4\ge5$. No bound on $Z$ of the other companion or on the largest prime of $Z(T)$ is needed.

To check the linear comparison, put the minimizing term first, say $U$. Use
$$
 S_0=\operatorname{supp}(2\operatorname{sf}(UV)),\qquad S=S_0\cup Z(U).
$$
These sets omit $t$ even if $t\mid D$. The quadratic characters for $\sqrt d$ and $\sqrt{-2}$ are unramified outside $S_0$, since $d$ has square class $-\epsilon UV$. Accordingly the [single global scalar normalization (6)](OddQuarticExponents.md#controlling-the-scalar-twist) works outside $S_0$ itself. Indeed the splitting cochain restricts there to conjugation-invariant inertia characters of 2-power order, cancellable simultaneously by characters modulo the individual odd primes. The final adjustment at 2 leaves its square of conductor dividing $4\prod_{q\in S_0,\ q>2}q$. Thus the same $M$ with $B=B_T$ suffices. For this choice, away from $r$ and $S_0$, **the linear conductor contribution is exactly $\prod_{q\in Z_r(U)}q^2$**.

Suppose $r>F(B_T)$, so in particular $r>B_T$ and $r\notin S$. If $r\mid T$ use the unit Tate class as before. If $r\in Z(V)$ the second-position unit discriminant gives good reduction even at $r$. Otherwise the coefficient units and $r\nmid T$ in the remaining case give good reduction. In all cases the unramified-extension finite-flat argument at $r$ applies. At $t$ both coefficients are units and the signed norm still gives splitting, so the trace is $\xi(1+t)$ with $\xi^M=1$.

Now [the bounded-inertia, irreducibility and trace proof](OddQuarticExponents.md#inertia-conductor-and-weight) applies verbatim with this $S$. At its primes the proof uses only the index at most two, the order bound $M$, and semistability after adjoining 3- or 5-torsion. Thus the same $J$ and $N_B$ work. The bounded character and torsion argument gives absolute irreducibility above $(3^J+1)^2$. Strong Serre modularity gives weight two, level dividing $N_B$ **supported on $S$**, allowing the determinant character. At the omitted $t$, the norm of $(1+t)^M-a_t^M$ is nonzero by $2\sqrt t<1+t$, is divisible by $r$, and is at most $(2(1+B)^M)^{1+N_B^4}$. This is the contradiction.

### What the actual powers decide

For an odd label $f$ on $W=w^f$, $Z(W)=Z(w)$, since $fn\equiv2\bmod4$ exactly for $n\equiv2\bmod4$. In particular every obstructor has actual depth at least $2f$. For a fourth power $Z(W)$ is empty. At a prime of the target its own label gives the multiplicative depth just used. These statements work with repeated labels and the full prime multiplicities. Reselecting a prime label on $T$ changes (1) only by the deletion of that prime. Thus with free choice among the available $r\ge5$ one needs an empty companion set $Z$ or a singleton consisting of one available label. With a fourth power anywhere the ordering question for non-fourth targets has a positive answer.

For the two odd targets, write $E$ for the even term. Each test involves $E$ and the *other* odd term, and may order them independently. A bound on $m(E)$ controls the smaller companion maximum for both targets. If both odd terms are nonsquares and $m(E)\le b=\max(5,P(D))$, both have reduced labels at most $F(b)$, since each supplies an odd prime of $D$ (label 3 is immediate). The same conclusion holds if both odd terms are nonsquares and their own $m$ values are at most $b$, by putting the other odd term first. A fourth power can be counted directly with label 4. Two bounded labels at fixed $D$ give [qualitative finiteness](OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) on that scope.

Three issues remain distinct.

1. If both $Z_r$ sets are nonempty, a nontrivial projective inertia group survives in each ordering. To **bound** the level as a function of $D$, even bounded surviving primes could be allowed. The argument places no such general bound on the smaller cost.
2. If the sole way through (1) puts $Z(U)=\{r\}$ first, the good model after a tame fourth root at $r$ does not justify specialization of **$r$**-torsion. Neither the prime-to-$r$ inertia calculation nor the preceding finite-flat argument settles weight two in that case. This is why $m$ includes $r$.
3. An odd square that is not a fourth power has all its prime divisors outside $D$. Its least prime may still be small, but its square class supplies none for the trace. A prime on a companion cannot be used as the target divisor in that trace.

Thus a bound on both odd labels from $D$ alone still requires arithmetic input. The projective calculation neither excludes the obstructed configurations as equalities nor bounds their heights.

## What can survive without the three global powers?

Here are two controls for the gap in (1). In each, two different primes on the companions can be arbitrarily large, away from $r$, even with a fixed small divisor of $T$. The constructions use the Chinese remainder theorem, Hensel lifting and Dirichlet's theorem on primes in reduced residue classes. Neither is a three-power example.

**Fixed $D=17$, one global higher power.** Take distinct arbitrarily large primes $Q_+,Q_-\equiv1\bmod68$, both above 19. Choose primes $r,e,f$ with
$$
 \max Q_\pm< r<e<f,\qquad e,f\equiv1\bmod68,\qquad e\nmid f-1.
$$
One may ask $f\equiv2\bmod e$. Take $w>0$ with $w\equiv1\bmod17$, $w\equiv0\bmod3r$. Write
$$
 h=17w^2,\qquad T=h^r,\qquad U=((T+1)/2)^2,\qquad V=((T-1)/2)^2.
$$
Impose the following conditions $h\equiv-\delta+q^n\bmod q^{n+1}$.

| $q$ | $2$ | $Q_+$ | $Q_-$ | $e$ | $f$ | $13$ | $19$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\delta$ | $-1$ | $1$ | $-1$ | $-1$ | $1$ | $1$ | $-1$ |
| $n$ | $f+1$ | $e$ | $f$ | $f$ | $e$ | $1$ | $1$ |

At 2 the required square is $1\bmod8$. At every odd column $-\delta/17$ is a nonzero square modulo $q$ by quadratic reciprocity or direct checking at 13 and 19. Lift the roots and use CRT on $w$. Since $r$ is odd and distinct from all column primes, $T+\delta\equiv r q^n\bmod q^{n+1}$.

Now $T+V=U$ is primitive with $U$ odd, $V$ even, $D=17$ and $v_{17}(T)=r$. The two obstructors $Q_+,Q_-$ have depths $2e,2f$ on $U,V$. Moreover $U,V$ are respectively local $e$th and $f$th powers at **all** of $2,3,17,Q_+,Q_-,r,e,f$. At 2 use $v_2(V)=2f$ and odd powering on units. At $3,17,r$ both are units. At $Q_\pm$ the nonzero depths are as stated. In these odd residue fields both labels are coprime to $q(q-1)$. At $e$, $U\equiv1\bmod e^2$ and $V$ has depth $2f$. At $f$, $V\equiv1\bmod f^2$ and $U$ has depth $2e$. Use $1+q^2\mathbb Z_q=(1+q\mathbb Z_q)^q$ at an odd characteristic and the unit automorphism for the other label. Yet $v_{13}(U)=v_{19}(V)=2$, so both have maximal global exponent two.

**Both odd powers genuine, $D$ free.** Choose a prime $f>113$ and a prime $Q>f$ with $Q\equiv1\bmod452$. Choose a prime $b>Q$ satisfying
$$
 b\equiv2\bmod f,\quad b\equiv5\bmod121,\quad b\equiv1\bmod3,\qquad
 b^2\equiv113+2^f\bmod 2^{f+1},\quad
 b^2\equiv113+Q^{2f}\bmod Q^{2f+1}.
$$
The last two unit roots exist by the same square tests ($452=4\cdot113$). All prescriptions admit a common invertible residue class. Independently choose distinct primes $r,s>b$ congruent to 1 modulo $\operatorname{lcm}(2^f,(Q-1)Q^{2f},110)$. Set
$$
 T=113^r,\qquad U=b^{2s},\qquad V=|U-T|.
$$
Either odd term can be the height by choosing its exponent sufficiently large last. The terms are pairwise coprime. The prime $b$ has depth $2s$ on $U$, and the even $V$ has depths $f,2f$ at $2,Q$. In particular $b,Q$ block the two orders. At $2,Q$ the normalized units of $V$ are $\pm1$ modulo the respective primes, so $V$ is locally an $f$th power. The same holds at $3,113,b$ by unit powering ($f\nmid b-1$). But $U-T\equiv25-113\bmod121$ forces $v_{11}(V)=1$. Even with both odd powers genuine the third global power has been lost. This example makes no assertion of fixed $D$.

## Replays

* [Lean](../lean/QuarticInertia.lean) checks the coefficient changes, rescaling to the good model, the reduced action, the determinant obstruction to a scalar, and the depth congruence. Run `lake env lean lean/QuarticInertia.lean`. The inertia, global ordering and modular implications are written proofs.
* [Arithmetic replay](../scripts/verify_quartic_inertia.py) runs with `python3 -B scripts/verify_quartic_inertia.py`. It checks one CRT construction at $D=17$ through the full depths plus one digit and the coprime residue class and depths for the second construction. It does not search for primes in those progressions or test Beal signatures.
