# A cube and a square for either odd target

[Exponent record](../research/results/quartic.md#odd-target-bound-from-a-cube-and-a-square) · [Two-target consequences](../research/results/congruences.md#simultaneous-large-odd-labels-and-companion-prime-depths)

Start with any primitive $X+Y=H$ in three positive nonunit powers, including a least counterexample. Choose either odd non-fourth-power term $T=z^r$ and any prime label $r\ge5$ actually on it. Call the companions $U,V$. No size, ordering of labels, parity of $H$ or outside support is fixed. The least labels 3 and 4 are already bounded.

For a whole term $W$ let $P_d(W)$ be the largest prime $q$ with $d\nmid v_q(W)$, with value 1 for an empty set. Write $P(W)$ for its largest prime divisor, $P(1)=1$. Let $t$ be the least prime of $T$ and $t_5$ its least prime $\ge5$, or $\infty$ if absent. In each minimum below use **both** orders $(I,J)=(U,V),(V,U)$.
$$
\begin{aligned}
 B_T &= \min_{(I,J)}\max\{5,t,P_4(I),P_2(J)\},\\
 C_T &= \min_{(I,J)}\max\{5,t_5,P_3(I),P_2(J)\}.
\end{aligned} \tag{1}
$$
The first line is exactly [the one-coefficient quartic cost](QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes). Indeed $P_4(I)$ accounts for odd depths and depths $2\bmod4$ on $I$, with the prime 2 absorbed by 5. In the second line the coefficient primes come from $I=a|x|^3$, $J=b y^2$ with $a$ cube-free and $b$ squarefree.

**Theorem.** The [same computable function $F$ as in the quartic theorem](OddQuarticExponents.md#exponents-on-both-odd-terms-from-the-fourth-power-free-part) gives
$$
                         r\le F\big(\min(B_T,C_T)\big).
$$
More sharply, for $C_T<\infty$ one may take the smaller of $F(B_T)$ and
$$
\begin{aligned}
 R(C_T),\qquad R(L)&=\max\{163,L,(1+L)^{2g_L}\},\\
 M_L&=2^8 3^5\prod_{5\le q\le L,\ q\ \mathrm{prime}} q^2,
 &g_L&=\dim S_2(\Gamma_0(M_L)).
\end{aligned} \tag{2}
$$
One can replace $g_L$ by $1+M_L^4$ throughout. The bound uses the original target power in full. On the companions only the indicated extractions and primitivity are needed for the modular argument.

## The signed comparison over the rationals

Fix an order and put $L=\max(5,t_5,P_3(I),P_2(J))<\infty$. It suffices to work with $r>\max(163,L)$. Write
$$
 ax^3+by^2=\sigma T,\qquad \sigma=\pm1.
$$
If $T=H$ use $x>0,\sigma=1$. Otherwise take $x<0$, so the left side is $J-I$, giving $\sigma=1$ if $J=H$ and $-1$ if $I=H$. Thus the positive square coefficient always works. Either of $x,y$ may be a unit. The primes of $ax,by,z$ are disjoint between these three integers, with possible overlap *within* $ax$ or $by$.

Use the rational elliptic curve
$$
 \mathcal E:\quad Y_0^2=X_0^3+3abx X_0+2ab^2y .
$$
The short Weierstrass formulas give
$$
 c_4=-144abx,\qquad c_6=-1728ab^2y,\qquad
 \Delta=-1728 a^2 b^3 \sigma T. \tag{3}
$$
This fixes the twist in both signs. Changing the sign of $y$ would just give the quadratic twist by $-1$.

* At each $q\ge5$ of $T$, $c_4$ is a unit. Reduction is multiplicative, the model is minimal and $v_q(\Delta_{\min})=r v_q(z)$. This includes $t_5$.
* At $q\ge5$ of $ab$, the discriminant depth is 2 or 4 on $a$ and 3 on $b$, even if $q$ divides the respective root. The model is minimal since these are below 12. Reduction is additive since $q\mid c_4$, and the conductor exponent is two. All other $q\ge5$ are good.
* At 2 the model has discriminant depth $6,8,9$ or $10$, since $T$ is odd. At 3 away from $T$ the depths are $3,5,6,7$. These models are minimal and additive. It suffices throughout to use the [rational conductor bounds](https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/17d693389d2ad0a5e0627da111a08428_MIT18_783S21_Slides24.pdf#page=18) $v_2(N)\le8,\ v_3(N)\le5$ (Silverman, *Advanced Topics*, IV.10.4).
* If $3\mid T$, both inputs are 3-units. Thus $v_3(j)=3-rv_3(z)<0$ is indivisible by $r$. By [Freitas–Siksek, Lemma 3.4](https://arxiv.org/pdf/1307.3162#page=10), the inertia image on $\mathcal E[r]$ has order divisible by $r$, so 3 cannot supply the removed trace. In fact the splitting twist $-c_4/c_6$ has depth $-1$ and is ramified by (3). Twisting a split multiplicative representation back by this tame quadratic character leaves no inertia invariants and has conductor exponent two. [Splitting twist](https://arxiv.org/pdf/1307.3162#page=8)

In particular at **$r$** the curve has good reduction if $r\nmid T$, even if $r$ divides a companion root, because $r\nmid 6ab$. If $r\mid T$ it is multiplicative with discriminant depth divisible by $r$. This gives semistability and the required depth in both cases. Equivalently the multiplicative Tate class at $r$ is represented by a unit, so the residual representation is finite flat there after the unramified splitting twist and hence before it. [Finite flat argument](SquareTargetLevels.md#the-residual-conductor-and-the-weight)

## Weight, level and trace

By [Mazur's Theorem 1](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf#page=2), there is no rational $r$-isogeny for $r>163$. A line invariant over an algebraic closure of $\mathbb F_r$ would be an eigenline of complex conjugation, whose two eigenvalues $1,-1$ are distinct and rational by the cyclotomic determinant. This would give a rational line, proving absolute irreducibility. Modularity holds by [Breuil–Conrad–Diamond–Taylor, Theorem A](https://www.ams.org/jams/2001-14-04/S0894-0347-01-00370-8/S0894-0347-01-00370-8.pdf#page=1).

Apply [Freitas–Siksek, Theorem 7](https://arxiv.org/pdf/1307.3162#page=7) over $\mathbb Q$. In addition to the preceding hypotheses, the ramification index at $r$ is $1<r-1$ and $\mathbb Q(\zeta_r)^+\not\subset\mathbb Q$. It removes all multiplicative primes of $r$-divisible minimal discriminant depth, **including $r$ if multiplicative**. Thus the comparison is with a normalized weight-two newform $f$ at level
$$
 n=2^{v_2(N)}3^{v_3(N)}\prod_{\substack{q\mid ab\\q\ge5}}q^2
 \ \mid M_L,\qquad \gcd(n,r t_5)=1,
$$
where $N$ is the conductor of $\mathcal E$. The determinant forces trivial character even if one allows characters in the comparison. Its reduction is trivial and $r\nmid\varphi(n)$ since all level primes are at most $L<r$.

At $t_5$ the unramified residual Tate action gives, at the specified coefficient prime above $r$,
$$
 a_{t_5}(f)\equiv\pm(t_5+1).
$$
Indeed the Tate parameter depth is a multiple of $r$ and unit roots of degree $r$ at $t_5\ne r$ are unramified. The two diagonal characters are cyclotomic and trivial up to the common unramified splitting sign. This argument takes the trace at the actual level $n$, even though $t_5$ **does** divide the envelope $M_L$.

For every conjugate, [Deligne's estimate](https://www.bprim.org/sites/default/files/kt.pdf#page=25) is $|a'_{t_5}|\le2\sqrt{t_5}<t_5+1$. Thus the algebraic integer $t_5+1\mp a_{t_5}(f)$ has nonzero norm from $\mathbb Q(a_{t_5}(f))$ divisible by $r$. The field degree is at most $\dim S_2(\Gamma_0(n))\le g_L$ by conjugacy and inclusion of spaces. Consequently
$$
 r\le (1+\sqrt{t_5})^{2g_L}\le (1+L)^{2g_L}.
$$
Here $g_L$ is the [genus of $X_0(M_L)$](https://williamstein.org/msri06/refs/stein-book-on-modular-forms.pdf#page=50), at most $1+M_L^4$ by the index bound from reduction modulo $M_L$ and the genus formula. No rationality of the eigenform is necessary.

Taking the better mixed order proves (2). To see $R(L)\le F(L)$, use the notation $M,J,N_L$ of [the quartic constants](OddQuarticExponents.md#exponents-on-both-odd-terms-from-the-fourth-power-free-part). We have $M\ge2$, $M_L\mid N_L$ since $J$ is a multiple of $48\cdot480$, and $(3^J+1)^2>163$. Hence $(1+L)^{2g_L}\le(2(1+L)^M)^{1+N_L^4}$. Use this when $C_T<B_T$. Otherwise apply the quartic bound, in particular when $T$ is supported only at 3.

## Simultaneous growth on the two odd terms

Fix any integer $L\ge5$, without yet assuming a bound on $D=\operatorname{sf}(XYH)$. Say $W$ is a $d$th power outside $L$ when $P_d(W)\le L$, including the case of empty support there. For a target label $r>F(L)$, each of the two companion orders must satisfy **both** rows below, by (1) and monotonicity of $F$ (its integer products grow by divisibility).

| Trace prime supplied on $T$ | Required in each order $(I,J)$ |
| --- | --- |
| $t\le L$ | $P_4(I)>L$ or $P_2(J)>L$ |
| $t_5\le L$ | $P_3(I)>L$ or $P_2(J)>L$ |

These rows are exactly the condition $\min(B_T,C_T)>L$. Each individual order must pass the indicated disjunction. They are necessary for a large label, with no converse to the label estimate.

Now take $L\ge\max(5,P(D))$, $P(1)=1$. Each term is a square outside $L$. For a large label as above:

* If $T$ has any prime at most $L$, **both** companions must have $P_4>L$.
* If $T$ has a prime in $[5,L]$, **both** companions must also have $P_3>L$.

In the second case each companion $W$ therefore supplies two primes above $L$ detecting the two failures of divisibility by 3 and by 4. They can coincide, then of depth $2$ or $10\bmod12$. If no single prime detects both on $W$, the first has depth $4$ or $8\bmod12$, the second $6\bmod12$. In particular $W$ cannot carry a genuine cube or fourth-power label. All its actual reduced labels are primes at least five. For any such label $h$ the depths are $h$ times the depths in the original base, and divisibility by 3 and 4 is unchanged. This uses the complete exponents. The two tests do not give a common prime.

Apply the statements to the **same** even term $E$ and odd terms $O_1,O_2$. Suppose both odd terms are non-fourths with prime labels above $F(L)$ (in particular if both least labels exceed $F(L)$).

1. If both odd terms have primes in $[5,L]$, every one of the three terms has **both** $P_3>L$ and $P_4>L$. This conclusion is effective at every height.
2. If only $O_1$ has such a prime, the paired conclusion holds on $E,O_2$. If $3\mid O_2$ then $P_4(O_1)>L$ too. Interchange the odd terms for the other placement.
3. If neither has one, the mixed rows supply no restriction. At most one odd term supplies 3 for the quartic row. The original parity does give a restriction in this case. Both odd squarefree parts belong to $\{1,3\}$ and they cannot both be 3. Modulo eight these are the residues of the terms themselves. Since $8\mid E$ by its genuine power, their sum or difference is zero modulo eight. Thus both are squares and $E$ is their difference. This is the [odd-square alternative](FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms).

In particular **unless both odd terms are squares**, the equality itself puts a prime $\ge5$ of odd multiplicity on an odd term, by the same residue proof. It lies in $D$, so the second row applies to at least one target. At fixed $D$, along any such sequence with both odd least labels tending to infinity, $\min(P_3(E),P_4(E))$ and the larger of $\min(P_3(O_i),P_4(O_i))$ for $i=1,2$ tend to infinity. If both odd terms supply bounded trace primes above three, all three minima tend to infinity. This includes the case when both odd squarefree parts have a prime above three.

Without assuming either label large, suppose both odd terms have primes in $[5,L]$ and still $P(D)\le L$. Both admit labels at most $F(L)$ if $E$ is a cube or a fourth power outside $L$, or if each odd term is a cube or fourth power outside $L$ with the choice made independently. These are exactly the conditions for $\min(B_T,C_T)\le L$ on both targets here. A term already admitting label 3 or 4 counts directly.

On a sequence with freely growing $D$ the two rows before specialization are the general effective test. Independently, [earlier qualitative finiteness](CommonPowerFreePrimes.md#what-must-grow-on-one-term) forces the maximum of the three minima to tend to infinity along any sequence with $H\to\infty$. It does not specify a term or a cutoff.

## Gain and limitation

Depths $6\bmod12$ on a cube input disappear from its cube coefficient. They also disappear from a square coefficient. Large primes with such depths on both companions can therefore defeat the quartic estimate alone while leaving a mixed order inexpensive. The mixed order can also ignore odd depths divisible by three on the cube input. It may pay for depths $4,8\bmod12$ that a quartic input ignores.

Here are two controls with exact primitive addition. Neither is a counterexample.

* **The parameters can differ arbitrarily on weakened inputs.** For arbitrary distinct prime labels $i,j,r>13$ take a large prime $P>13$, $U=(4P^6)^i$, $V=Q^{2j}$ and $T=V\pm U>0$. Choose a prime $Q>P$ sufficiently large with $Q^{2j}\equiv 5^r\mp U\bmod 5^{r+1}$ and $Q^{2j}\equiv13\mp U\bmod13^2$. Indeed both signs of $U$ are nonzero squares modulo 5 and 13. Powering by $j$ permutes each unit group modulo the prime. Lift the simple roots, combine by CRT and use Dirichlet's theorem. Both companion powers are genuine, $v_5(T)=r$ and $T$ is an $r$th power locally at 5. In the displayed cube and square order only 2 can divide the coefficients. Thus $C_T=5$ while $B_T=P$ from depths $6i,2j$ at $P,Q$. But $v_{13}(T)=1$, so the global target root is absent. This shows a strict gain in the parameter test, without asserting a Beal equality realizes it.
* **The trace hypothesis matters.** For any cutoff $L$ take $c$ the product of the odd primes up to $L$, $k=2^{25}c^{30}$. Then $(k-1)^2+4k=(k+1)^2$ is primitive, $D=2$ and $4k=(2^9c^{10})^3$. Both odd terms avoid every prime up to $L$ despite the available cube and square order. As in [the earlier control](SquareTargetLevels.md#an-exact-additive-control-at-fixed-squarefree-part), $k>9$ is a fifth power, so by [Mihăilescu](https://doi.org/10.1515/crll.2004.048) neither neighbor is a proper power. The two odd terms have maximal exponent two.

The two estimates bound actual labels from data on the given equality. They give no uniform bound on those data. [Two bounded labels at fixed $D$](OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) would imply qualitative finiteness, without an effective height cutoff or exclusion of isolated points. The simultaneous large-prime patterns and the cases without a small trace divisor still require additional global input.

## Verification

* `lake env lean lean/MixedOddTarget.lean` checks [six sublemmas](../lean/MixedOddTarget.lean) on the model, the target unit, the pole at 3, the fixed-$D$ cost test with finite traces, parity and the two distinct depth classes. The conductor, modular and global deductions are written proofs.
* `python3 -B scripts/verify_mixed_odd_target.py` [checks](../scripts/verify_mixed_odd_target.py) all subsets of depths modulo twelve, the two-target Boolean conditions for both orders, the small odd residues and the simple-root inputs to the first control. The depth masks summarize unrestricted multiplicities, with no search over Beal signatures.
