# A large pair in any placement

[Pair question](../research/results/congruences.md#median-exponent-from-mixed-and-quartic-comparisons) · [Even target](../research/results/remainders.md#even-target-bound-from-mixed-and-quartic-comparisons) · [Median estimate](../research/results/remainders.md#median-label-from-two-prime-medians)

Let $X+Y=H$ be any primitive equality in three positive nonunit powers. Write $E$ for the unique even term, $D=\operatorname{sf}(XYH)$ for the squarefree part modulo squares, and $e(W)$ for the least label among 4 and the odd primes actually available on a term $W$. Repeated labels are allowed. Write $P_d(W)=\max(\{1\}\cup\{q:d\nmid v_q(W)\})$ over primes $q$, and $P(n)$ for the largest prime divisor with $P(1)=1$. Put
$$
 t(W)=\min\{q\mid W:q\text{ odd prime}\},\qquad
 \tau(W)=\min\{q\mid W:q\text{ prime},\ q\ge5\},\qquad
 m(W)=\min(P_3(W),P_4(W)),
$$
using $\infty$ for missing divisors. In particular **2 never counts as $t$**.

**Theorem.** Take any integer $L\ge\max(5,P(D))$ and use $G(L)=F(L)$ from [the explicit quartic formula (1)](OddQuarticExponents.md#exponents-on-both-odd-terms-from-the-fourth-power-free-part). At every height, for **each** $T$ with $e(T)>F(L)$ and each companion $W\ne T$,
$$
 \begin{aligned}
 t(T)\le L&\ \Longrightarrow\ P_4(W)>L,\\
 \tau(T)\le L&\ \Longrightarrow\ m(W)>L .
 \end{aligned} \tag{1}
$$
Consequently for any pair of such large labels, either both miss $[5,L]$, or at least two terms have both kinds of primes above $L$. If both targets meet $[5,L]$, all three terms have both kinds. The primes detecting 3 and 4 can differ. At fixed $D$ this gives a restriction on any failure of a median bound, with no imposed prime of any term.

Explicitly, with products over primes, the same deliberately large threshold is
$$
\begin{aligned}
 M&=2\varphi\left(4\prod_{3\le q\le L}q\right),&
 J_0&=2M\cdot48\cdot480,\qquad N_L=\prod_{q\le L}q^{2(2+v_q(J_0))},\\
 F(L)&=\max\left\{L,(3^{J_0}+1)^2,\big(2(1+L)^M\big)^{1+N_L^4}\right\}.
\end{aligned}
$$

## The even target

In fact the previous [mixed](MixedOddTarget.md) and [quartic](QuarticInertia.md) bounds extend to $T=E$ upon using **odd** trace primes. For any term let
$$
 B_T=\min_{(I,J)}\max(5,t(T),P_4(I),P_2(J)),\qquad
 C_T=\min_{(I,J)}\max(5,\tau(T),P_3(I),P_2(J))
$$
over the two orders of its companions. For a finite cost the bounds are respectively $F(B_T)$ and [the smaller mixed function $R(C_T)\le F(C_T)$](MixedOddTarget.md#weight-level-and-trace). We only need these bounds for labels above 4 and non-fourth targets. Use a prime label $r$ on $E=z^r$. To prove either estimate we may suppose $r$ exceeds the claimed bound, so in particular $r>163$ and $k=v_2(E)=r v_2(z)\ge r$. The two inputs are odd. The signed equations below allow $E$ on either side.

### The mixed curve at 2

Write $ax^3+by^2=\sigma E$ as [before](MixedOddTarget.md#the-signed-comparison-over-the-rationals), with $x$ positive for $E=H$ and negative otherwise. The sign $\sigma$ is that of the resulting sum. On
$$
 \mathcal E_m:\quad Y_0^2=X_0^3+3abxX_0+2ab^2y
$$
the valuations of $c_4,c_6,\Delta$ are $4,6,6+k$, so $v_2(j)=6-k<0$. The splitting character of a potentially multiplicative curve is that of $\gamma=-c_4/c_6$ modulo squares. Here $\gamma=-x/(12by)$. Choose the sign of $y$ so that $4\gamma\equiv1\bmod4$. This unit is a square or defines the unramified quadratic extension of $\mathbb Q_2$, according as its residue modulo 8 is 1 or 5. The chosen curve therefore has multiplicative reduction, with minimal discriminant depth $k-6$. The other sign gives a ramified splitting twist. In particular **the multiplicative prime 2 stays in the lowered level** with exponent one, since $r\nmid k-6$. No sign removes its projective inertia. [Splitting twist in Freitas–Siksek, proof of Corollary 2.2](https://arxiv.org/pdf/1307.3162#page=8) · [Inertia criterion, Lemma 3.4](https://arxiv.org/pdf/1307.3162#page=10)

### The quartic curve at 2

Write $ax^4+\epsilon by^4=\sigma E$ with $a,b$ positive fourth-power-free, using the sum for a height target and either signed difference otherwise. Put $d=-\epsilon ab$, $K=\mathbb Q(\sqrt d)$, $u=ax$, $w=ay^2$, $h_\pm=u^2\pm w\sqrt d$. Since $a+\epsilon b\equiv0\bmod8$, we have $d\equiv1\bmod8$. Thus 2 splits if $K$ is quadratic, and all local calculations are over $\mathbb Q_2$ even in the rational case. Both factors are even, their sum is $2u^2$ of depth one, and their product is $a^3\sigma E$. Their depths are 1 and $k-1$ in some order.

For $\mathcal E_4:Y_0^2=X_0^3+4uX_0^2+2h_+ X_0$, we have
$$
 c_4=16(16u^2-6h_+),\quad c_6=256u(9h_+-16u^2),
 \quad \Delta=2^9 h_+^2 h_- .
$$
In each subtraction the valuations are unequal. The resulting valuations are
$$
\begin{array}{c|rrrrr}
 v_2(h_+)&v_2(c_4)&v_2(c_6)&v_2(\Delta)&v_2(j)&v_2(\gamma)\\\hline
 1&6&9&k+10&8-k&-3\\
 k-1&8&12&2k+8&16-2k&-4 .
\end{array}
$$
The first splitting character is ramified. In the second row $16\gamma\equiv1/u\bmod8$, so the square class is that of $u$. This describes the curve before the rational scalar adjustment. In both rows the pole depth is indivisible by $r$.

For clarity, after the splitting twist the Tate parameter has valuation $-v_2(j)$. Its $r$th root has ramification index $r$ over the maximal unramified field, since $r$ is odd and does not divide that valuation. The $r$th roots of units and $\mu_r$ are unramified. Thus inertia on the split curve is generated by a nonidentity unipotent of order $r$ and has conductor exponent one. The projective image is the same before any scalar twist. This argument works for both models above. In particular, the known divisor 2 cannot replace a missing odd trace prime in either calculation.

### One rational comparison at a time

Here are the details needed to carry over the previous global arguments. Take $L$ equal to the finite cost of the chosen order in the relevant estimate. This step does **not** require $P(D)\le L$.

* **Mixed.** Take $r>R(L)$ and the multiplicative choice at 2. The [odd-place calculation](MixedOddTarget.md#the-signed-comparison-over-the-rationals) uses only the signed equation and disjoint supports. At $q\ge5$ there is additive reduction of conductor exponent two for $q\mid ab$, multiplicative reduction of discriminant depth $r v_q(z)$ for $q\mid E$, and good reduction elsewhere. In particular $r\nmid 6ab$, including when $r$ divides an input root. At $r$ we have good reduction or multiplicative reduction with $r$-divisible depth. At 3 the conductor exponent is at most five. For $3\mid E$, $v_3(j)=3-rv_3(z)$, so 3 stays in the level.

  Apply [the rational lowering argument](MixedOddTarget.md#weight-level-and-trace). Mazur excludes a rational line above 163, and any invariant line would be a rational eigenline of complex conjugation. The curve is modular by Breuil–Conrad–Diamond–Taylor. The remaining hypotheses of [Freitas–Siksek, Theorem 7](https://arxiv.org/pdf/1307.3162#page=7) hold over $\mathbb Q$ by the check at $r$, ramification index $1<r-1$ and $\mathbb Q(\zeta_r)^+\ne\mathbb Q$. Thus weight two and level
  $$
    n=2\cdot3^{v_3(N)}\prod_{q\ge5,\ q\mid ab}q^2
       \ \mid\ M_L=2^8 3^5\prod_{5\le q\le L}q^2
  $$
  suffice, with $N$ the curve conductor and products over primes. This removes $r$ itself if multiplicative. The character is trivial by the determinant and $r\nmid\varphi(n)$. At $\tau=\tau(E)$ the actual level omits $\tau$ by coprimality and lowering. The residual trace is $\pm(1+\tau)$ from the unramified Tate class. Every conjugate of the eigenvalue $a_\tau$ has absolute value at most $2\sqrt\tau$, so the nonzero norm of $1+\tau\mp a_\tau$ is divisible by $r$. With $g_L=\dim S_2(\Gamma_0(M_L))$ this gives $r\le(1+L)^{2g_L}\le R(L)$, a contradiction.
* **Quartic.** Take $r>F(L)$ and use the [rational extension (5)–(7)](OddQuarticExponents.md#extending-the-action-to-the-rationals) with
  $$
    S_0=\operatorname{supp}(2\operatorname{sf}(IJ)),\qquad
    S=S_0\cup\{q\text{ odd prime}:v_q(I)\equiv2\bmod4\}.
  $$
  Use $M,J_0,N_L$ for the constants $M,J,N_B$ of the quartic formula with $B=L$, to distinguish $J_0$ from the second input. The splitting cochain $\beta$ has $\beta^M=1$ and trivial restriction to inertia outside $S_0$ by [the one-coefficient normalization](QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes). This works because $d$ has square class $-\epsilon IJ$. The conjugate degree-two isogeny and cocycle use $h_++h_-=2u^2$, independent of the target sign and parity.

  In fact we can arrange **dyadic conductor exponent one** here too. Fix one place over 2. The decomposition group lies in $G_K$ since 2 splits or $K=\mathbb Q$. Consequently $\beta$ restricts to an ordinary local character there (start with 1 in the rational case). Let $\chi_\gamma$ be the local quadratic splitting character. The restriction of $\chi_\gamma/\beta$ to inertia extends to a global character of 2-power conductor with order dividing $M$. Indeed, by [local Kronecker–Weber, Theorem 20.2](https://math.mit.edu/classes/18.785/2021fa/LectureNotes20.pdf#page=1) it factors there through the action on $2^j$-th roots of unity for some $j$, since odd-order roots are unramified. This 2-power cyclotomic extension is totally ramified locally, so the same character of the full cyclotomic image works globally. Multiply $\beta$ by it. The cocycle, odd determinant at complex conjugation, bound $\beta^M=1$ and odd inertia conditions persist. On dyadic inertia the rational action is now the split Tate action above. One decomposition group suffices for the rational representation. We do not prescribe two independent twists at the two places.

  Every prime of $S$ is at most $L$. At an odd prime outside $S$ on the second input of depth $2\bmod4$ the model has unit discriminant, **even if this prime is $r$**. Elsewhere outside $S$ there is good reduction except at primes of $E$, where the norm $a^3\sigma E$ gives splitting and multiplicative depths $r v_q(z)$ or $2r v_q(z)$. This includes 3 when $3\mid E$. Thus at $r$ there is good reduction or the finite flat unit Tate class, with only an unramified extension and unramified scalar needed. The [finite flat descent and conductor proof](OddQuarticExponents.md#inertia-conductor-and-weight) applies unchanged. In particular the prime-to-$r$ level divides $N_L$ and is supported on $S$. The [irreducibility proof](OddQuarticExponents.md#effective-absolute-irreducibility) uses just these inertia bounds and the order of $\beta$. A constituent unramified at $r$ would have order dividing $J_0$, giving a point of order $r$ on the curve or its invariant-line quotient over absolute degree at most $2J_0$ and $r\le(3^{J_0}+1)^2$.

  Strong Serre modularity therefore gives weight two at that level, allowing the determinant character. At $t=t(E)$, splitting and $t\notin S$ give unramified trace $\xi(1+t)$ with $\xi^M=1$, even for $t=3$. As in [the quartic proof](OddQuarticExponents.md), the norm of $(1+t)^M-a_t^M$ is nonzero by $2\sqrt t<1+t$ and divisible by $r$. Allowing all characters gives $r\le(2(1+L)^M)^{1+N_L^4}$, again a contradiction.

The functions are nondecreasing and $R(L)\le F(L)$ as [shown for the mixed comparison](MixedOddTarget.md#weight-level-and-trace). Return now to $L\ge\max(5,P(D))$. Primitivity gives $P_2(J)\le L$ on every companion. Either companion can be put first. Thus the two bounds give (1), with no use of minimal height.

## Two prime medians

Take medians over the three terms and set
$$
 \Lambda=\max(5,P(D),\operatorname{med}\tau,\operatorname{med}m).
$$
Then at every height
$$
 \operatorname{med}e
 \ \le\ F\big(\operatorname{med}_T\min(B_T,C_T)\big)
 \ \le\ F(\Lambda).                                                   \tag{2}
$$
In particular all the arguments of $F$ in (2) are finite. Indeed [the common multiplicity theorem](FreyDivisionFields.md#the-common-exponent-outside-two-and-three) supplies primes above 3 on at least two terms. If they were all on just one term, its label would divide the collective gcd, which is 1 or 2. This bounds neither prime in terms of $D$. Now at least two terms have $\tau\le\Lambda$ and at least two have $m\le\Lambda$. Each term in the first pair can put a **different** term from the second pair in the first coefficient position. Use its better extraction, cubic or quartic. The remaining square coefficient costs at most $P(D)$. This proves the second inequality even if the pairs differ. The first follows termwise, counting labels 3 and 4 directly and allowing one infinite cost. Independently one can cap the argument at $P_4(XYH)$ by [the two odd terms](OddQuarticExponents.md).

Thus at fixed $D$, if the median label tends to infinity, $\max(\operatorname{med}\tau,\operatorname{med}m)$ must tend to infinity. In particular if two terms have bounded trace primes above 3, **two** terms must each have growing $P_3$ and $P_4$ in the sense that $\operatorname{med}m\to\infty$. If all three have bounded trace primes above 3, then $\min m\to\infty$ by (1). For varying $D$ one must allow $P(D)$ to grow too, or retain the actual ordered costs. At fixed $D$, a bound on $\Lambda$ gives [qualitative finiteness of heights](OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) via two bounded labels. This gives neither an effective height nor exclusion of isolated points.

## Missing trace primes

Call a term missing if it has no prime in $[5,L]$, where $L\ge\max(5,P(D))$. This cutoff counts **every prime divisor** in the interval, including at even depths. The following restrictions clarify the alternative in (1).

* With two missing terms all divisors in that interval on the product lie on the third term. Each missing term has squarefree part dividing 6. If the two odd terms are missing, their residues modulo 8 are 1 or 3, at most one 3. Since $8\mid E$, both are squares and $E$ is their difference. If $E$ and one odd term $O$ are missing, the other odd term $W$ has squarefree part congruent to $\operatorname{sf}(O)\in\{1,3\}$ modulo 8 for an even summand, or its negative for even height. In fact at each odd $q\mid W$, $-\epsilon_E\epsilon_O\operatorname{sf}(E)\operatorname{sf}(O)$ must be a square modulo $q$, where the signs are from $X+Y-H=0$. This follows by dividing the two signed terms modulo $q$.
* If all three are missing, both odd terms are squares and $D=\operatorname{sf}(E)\mid6$. A difference of two distinct unit square residues modulo 5 is 2 or 3, so $D=2$ or 3. The [square-branch exclusions](SquareBranchCubeRadical.md#the-signed-power-classifications) now forbid a fourth or sixth power anywhere. If $3\mid E$, both odd terms then have $m>L$, since neither is a cube or fourth power and both lack all odd primes through $L$. If $3\nmid E$, then $D=2$ and $E\equiv-1\bmod3$, so 3 divides the odd height.
* Suppose $\operatorname{med}m\le L$ and at least two labels exceed $F(L)$. **Every** such large term is missing, by (1). A large odd term also missing 3 then has $m>L$ itself, because it admits neither 3 nor 4 as a label. If both odd labels are large, exactly one odd term must carry 3. The other has $m>L$, so $m(E)\le L$. At 3 the quartic row for the first odd term forces $P_4(E)>L$, hence $P_3(E)\le L$.

### A further restriction at least height

Suppose the odd terms are squares $a^2,c^2$ with $c>a>1$, and both $a,c$ have exponents at least three. This follows if the odd labels are large, and also on the square branch just cited. If $3\nmid E$ and $P_3(E)\le L$, then **at least height** $E$ has a prime in $[5,L]$ of depth indivisible by 3. To see this, suppose its odd part is a cube. Use the [coprime halves](OddSquareNeighbors.md#descent-and-the-exceptional-even-halves) $J,K$ of $c\pm a$, odd and even respectively, so $4JK=E$, $c=J+K$, $a=|J-K|$. The odd $J$ retains the even term's actual label, allowing $J=1$. Both odd parts are cubes. Put $k=v_2(E)$.

* For $k\equiv0\bmod3$, $J$ is a cube and $K$ twice a cube. As both are units at 3, their residues are $\pm1,\pm2$ modulo 9. One root has depth one at 3, impossible.
* For $k\equiv2\bmod3$, $K$ is a cube, giving the smaller primitive equality $J+K=c$ if $J>1$. For $J=1$ the consecutive integers $K-1,K,K+1$ would all be proper nonunit powers, contradicting [Mihăilescu](https://doi.org/10.1515/crll.2004.048).
* For $k\equiv1\bmod3$, $2K$ is a cube. Either $a+2K=c$ or $a+c=2K$, a primitive three-power equality of height below $2c<c^2$.

Consequently with $\operatorname{med}m\le L$ and both odd labels large at least height, the two missing odd targets force such a divisor on $E$. They do not supply it on either odd target.

For precision, if **all three** are missing with $\operatorname{med}m\le L$ and two large labels at least height, the only remaining ordering here is
$$
 D=2,\qquad a^2+E=c^2,\qquad 3\mid c,\qquad
 e(a^2),e(E)>F(L),\qquad e(c^2)\le F(L).
$$
Indeed $3\mid E$ was already excluded by the median of $m$. Thus $m(a^2)>L$ and $m(E),m(c^2)\le L$. The preceding descent gives $P_3(E)>L$ and hence $P_4(E)\le L$. This also bounds the height label by the quartic comparison at 3. In this ordering $E$ has fourth-power odd part and odd depth $k\ge e(E)$. If $k\equiv1\bmod4$ then $2K$ is a fourth power, giving the same strict descent. Thus $k\equiv3\bmod4$,
$$
 J=v^4,\quad K=2u^4,\quad c=v^4+2u^4,\quad a=|v^4-2u^4|,
 \qquad v\text{ odd},\quad u\text{ even}.
$$
Now $c\equiv1\bmod8$. If $P_4(c^2)\le L$, then $c$ is a square times a power of 3, necessarily a square by this residue, which would give a fourth-power height. Hence $P_3(c^2)\le L$ and $c=3^j w^3$ with $j=1$ or 2 by the sixth-power exclusion. These are necessary conditions with all original powers still required. This last refinement concerns only the stated all-missing case.

## What the absence of small primes tests

Here are controls for either missing pair, even when all three miss $[5,L]$. They separate exact addition from the local power requirements. They do not claim a three-power equality.

Take distinct odd primes $e,r,s>F(L)$ and another prime $h>F(L)$ distinct from them. Take an odd $j>0$ with $ej\equiv2\bmod h$. For odd $b$ put
$$
 K_0=2^{ej-2} b^{2eh},\quad E=4K_0=(2^j b^{2h})^e,\quad
 O=(K_0-1)^2,\quad H=(K_0+1)^2 .
$$
Impose $v_e(b)=1$ and $rs\mid b$. Thus $E$ has maximal exponent $e$, since $\gcd(j,2h)=1$. The addition $O+E=H$ is primitive, with $D=2$.

For each prime $5\le q\le L$ choose $b$ a unit with $K_0\not\equiv\pm1\bmod q$. Its possible residues are twice the nonzero squares since $\gcd(eh,q-1)=1$. At 5 these avoid both signs and otherwise there are at least three possibilities. At 3 choose one of two conditions.

1. Take $3\mid b$. Both odd terms avoid even the quartic trace primes up to $L$.
2. Require $K_0\equiv-1+3^s\bmod 3^{s+1}$. This has a unit solution by simple lifting from 3, since the initial value is $-1$ and $3\nmid2eh$. Now $E$ and $O$ avoid all odd primes through $L$ and $v_3(H)=2s$.

Use CRT for these conditions. At every prime through $L$ the neighbors $K_0-1,K_0+1$ are local $r$th and $s$th powers respectively, since powering by the indicated prime is bijective on units and the only possible nonzero depth is $s$. This includes 2. At $e,r,s$ the neighbors are $\pm1$ modulo the prime squared, sufficient even for a root of degree the residue characteristic by the local logarithm. Yet $K_0>9$ is an $h$th power, so [Mihăilescu](https://doi.org/10.1515/crll.2004.048) gives maximal exponent **two** on both odd terms.

Conversely one can preserve all three global labels and these local data to any prescribed finite precision, dropping exact addition. Approximate the two local roots by positive odd integers $A,B$ by CRT, retaining the stated depths. Impose unit conditions at the other prime divisors of $E$, and a fresh prime of depth one on $A$. After fixing $A$, also avoid its remaining prime divisors on $B$ and give $B$ a fresh prime of depth one. Then $A^{2r},E,B^{2s}$ are pairwise coprime with least labels $r,e,s$ and $D=2$. Choose $B$ large enough for $B^{2s}>A^{2r}+E$. Thus these tests alone cannot eliminate two missing small trace primes. Neither construction resolves whether they occur at a genuine equality. In the power comparison, the large coefficient primes and the lack of small target primes remain separate ways for the cost to grow.

## Checks

* `lake env lean lean/MedianTarget.lean` checks [six sublemmas](../lean/MedianTarget.lean) on the quartic invariants, allocation of depths, the three pole orders, median selection, the obstruction modulo 5 and primitive addition for the controls.
* `python3 -B scripts/verify_median_target.py` checks [the dyadic formulas and implications](../scripts/verify_median_target.py) at depths 17 through 24, all odd quartic unit residues modulo 8 in each position, both mixed signs, and 8,192 Boolean combinations with at least two large labels. The 540 combinations passing the imposed rules have no asserted integer realization.

The local field, modular, descent and CRT arguments are written proofs. The checks use no search over exponent signatures or Beal triples.
