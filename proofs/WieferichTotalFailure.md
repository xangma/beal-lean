# Wieferich restrictions on total witness failure

Let $X+Y=H$ be a primitive positive equality of three nonunit powers, with actual reduced labels ($4$ or odd primes) on each complete term. Put $T=XYH$, $D=\operatorname{sf}(T)$, $d=D_{\mathrm{odd}}$, $P=P(D)$ ($P(1)=1$), $Q=\prod_{\ell\mid d}(\ell+1)$, $g=1+4(d-1)Q$, and $M(D)=\max\{163,(4P)^g\}$. Let $E$ be the even term, $I$ be the set of distinct actual prime labels at least $5$, and
$$
W_2=\{w\ge5\text{ prime}:2^{w-1}\equiv1\pmod{w^2}\}
$$
be the set of base-two Wieferich primes. Assume **total witness failure**: every $p\in I$ has $T_p=\{\ell\mid T\text{ odd prime}:p\nmid v_\ell(T)\}=\{p\}$. [All-three-terms theorem](AllThreeTotalFailure.md) · [Diagonal Frey prime](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) · [Research record](../research/results/witness.md#wieferich-restrictions-on-total-witness-failure)

**Theorem.** Under total witness failure on $X+Y=H$:
1. **Known Wieferich primes satisfy $C(p)$:** Both $1093$ and $3511$ satisfy the Bennett–Győry–Mignotte–Pintér cyclotomic condition $C(p)$, so neither can divide $v_2(E)$ when labelling any term, and neither can label $E$.
2. **Even-label and shared-prime cutoff:** Every prime label $w\ge5$ on $E$ satisfies $w\in W_2\setminus\{1093,3511\}$, hence $w>6.7\times10^{15}$ and $P(D)\ge2w+1>1.34\times10^{16}$. In particular, **any** prime label $p\ge5$ shared by two distinct whole terms forces $P(D)>1.34\times10^{16}$.
3. **Collapse for $P(D)\le1.34\times10^{16}$:** Whenever $P(D)\le1.34\times10^{16}$ (or whenever $\max I\le6.7\times10^{15}$ at arbitrary $D$):
   - $E$ admits **only** reduced label $3$ or $4$;
   - **no** prime $p\ge5$ labels two distinct whole terms;
   - **every** prime label $p\ge5$ on either odd term belongs to $W_2$ (with $p\nmid v_2(E)$ if $p\in\{1093,3511\}$);
   - every actual reduced label on every nonsquare odd term is at most $M(D)$, and **every** actual reduced label on **all three terms** is at most $(4M(D))^g$;
   - the two-cube subcase $U=A^3$, $E=B^3$, $S=C_0^{2q}$ is impossible for $\max I\le6.7\times10^{15}$, and for $P(D)\le1.34\times10^{16}$ forces $6.7\times10^{15}<q\le M(D)$ with $q\in W_2$.
4. **Double-Wieferich obstruction at large $P(D)$:** Even when $P(D)>1.34\times10^{16}$, an extra label $q>(4M(D))^g$ on the sole exceptional square-$S$ configuration of [the all-three-terms theorem](AllThreeTotalFailure.md#bounding-the-third-term) requires **two distinct** unknown base-two Wieferich primes $r,q\in W_2$ with $6.7\times10^{15}<r<q$ (namely $r$ labelling $E$ and $q$ unshared on $S$).

## Verification of $C(1093)$ and $C(3511)$

Recall from [DiagonalFreyPrime](DiagonalFreyPrime.md) that $C(p)$ consists of the two conditions
$$
p\nmid h(\mathbb Q(\zeta_p+\zeta_p^{-1})),\qquad
p^3\nmid\operatorname{num}(B_{2jp})\quad(1\le j\le(p-3)/2).
$$

**The prime $p=1093$.** Inverting $(e^x-1)/x\bmod x^{1092}$ over $\mathbb F_{1093}$ checks $B_{2j}\not\equiv0\pmod{1093}$ for every $1\le j\le545$; hence $1093$ is a **regular prime** ($0$ irregular indices). By Kummer's criterion, $1093\nmid h(\mathbb Q(\zeta_{1093}))$, so $1093\nmid h(\mathbb Q(\zeta_{1093}+\zeta_{1093}^{-1}))$. Since $(1093-1)\nmid2j$, Kummer's congruence gives
$$
\frac{B_{2j\cdot1093}}{2j\cdot1093}\equiv\frac{B_{2j}}{2j}\not\equiv0\pmod{1093},
$$
so $v_{1093}(B_{2j\cdot1093})=1<3$ for all $1\le j\le545$. Thus $C(1093)$ holds unconditionally.

**The prime $p=3511$.** Inverting $(e^x-1)/x\bmod x^{3510}$ over $\mathbb F_{3511}$ finds **only** two irregular indices in $2\le 2j\le 3508$, namely $2j\in\{1416,1724\}$. For all other $1\le j\le 1754$, Kummer's congruence immediately gives $v_{3511}(B_{2j\cdot3511})=1<3$.

For any prime $p\ge5$ and even integer $m=2jp\ge6$ with $(p-1)\nmid m$ and $(p-1)\nmid(m-2)$, Faulhaber's formula
$$
\sum_{a=1}^{p-1}a^m=\sum_{t=1}^{m+1}\frac{1}{t}\binom{m}{t-1}B_{m+1-t}\,p^t
$$
satisfies $\sum_{a=1}^{p-1}a^m\equiv pB_m\pmod{p^4}$. Indeed every term with $t\ge2$ has $p$-adic valuation at least $4$:
- $t=2,4$ vanish because $m+1-t\ge3$ is odd ($B_{\mathrm{odd}\ge3}=0$);
- $t=3$ has $p\mid m$, and $v_p(B_{m-2})\ge0$ by von Staudt–Clausen since $(p-1)\nmid(m-2)$, giving $v_p\ge4$;
- for $5\le t\le m-1$, writing $\frac{1}{t}\binom{m}{t-1}=\frac{m}{t(t-1)}\binom{m-1}{t-2}$ with $p\mid m$ and $v_p(B_{m+1-t})\ge-1$ (von Staudt–Clausen) gives $v_p\ge 1+t-v_p(t)-v_p(t-1)-1=t-v_p(t)-v_p(t-1)\ge4$ [combinatorial inequality](../lean/WieferichTotalFailure.lean);
- $t=m$ ($B_1=-1/2$) and $t=m+1$ ($B_0=1$, $p\nmid(m+1)$) have $v_p\ge m\ge10\ge4$.

Evaluating $\sum_{a=1}^{3510}a^{2j\cdot3511}\bmod 3511^4$ at $2j\in\{1416,1724\}$ gives
$$
\frac{1}{3511}\sum_{a=1}^{3510}a^{1416\cdot3511}\equiv 11180698747=907\cdot3511^2\pmod{3511^3},
$$
$$
\frac{1}{3511}\sum_{a=1}^{3510}a^{1724\cdot3511}\equiv 15544499581=1261\cdot3511^2\pmod{3511^3},
$$
so $v_{3511}(B_{2j\cdot3511})=2<3$ for both irregular indices.

For the real class number $3511\nmid h(\mathbb Q(\zeta_{3511}+\zeta_{3511}^{-1}))$, besides the verification of Vandiver's conjecture for all $p<10^6$ by Buhler–Crandall–Sompolski, we test the real cyclotomic units directly at the prime $q=6\cdot3511+1=21067$, where $2$ is a primitive root modulo $q$, $\zeta=2^6\bmod q$ has order $p=3511$, and $r=7$ is a primitive root modulo $p$. For $2j\in\{1416,1724\}$ put
$$
\eta_{2j}=\prod_{a=1}^{(p-1)/2}\left(\frac{\zeta^{ra}-\zeta^{-ra}}{\zeta^a-\zeta^{-a}}\right)^{a^{p-1-2j}\bmod p}\in\mathbb F_q^\times.
$$
Since $\mathbb F_q^\times$ has order $6p$, reducing $a^{p-1-2j}$ modulo $p$ changes $\eta_{2j}$ by a $p$th power, so $\eta_{2j}^6\bmod q$ tests whether $\eta_{2j}$ is a $p$th power in $\mathbb F_q^\times$. Direct computation gives $\eta_{1416}^6\equiv 11175\not\equiv1\pmod{21067}$ and $\eta_{1724}^6\equiv 12263\not\equiv1\pmod{21067}$. By Vandiver's criterion (Washington, *Introduction to Cyclotomic Fields*, Ch. 8), $3511\nmid h(\mathbb Q(\zeta_{3511}+\zeta_{3511}^{-1}))$. Hence $C(3511)$ holds unconditionally. [Exact Python checks](../scripts/verify_wieferich_even_label.py) · [Buhler–Crandall–Sompolski 1992](https://doi.org/10.2307/2153086)

## Even labels, shared labels, and the squarefree-part cutoff

Let $p\in I$ be any actual prime label at least $5$ on $X+Y=H$ under total witness failure $T_p=\{p\}$. By [DiagonalFreyPrime](DiagonalFreyPrime.md#the-coefficient-supported-on-2p) and Bennett–Győry–Mignotte–Pintér, Theorem 4.2 (applied to $u^p+v^p=p^a w^p$ with $a\ge5$ forced by Darmon–Merel), if $p\mid v_2(E)$ and $C(p)$ holds, then $T_p\ne\{p\}$, a contradiction. Therefore:
- **No prime $p\in I$ satisfying $C(p)$—in particular, neither $1093$ nor $3511$—can divide $v_2(E)$.** [BGMP Theorem 4.2](https://doi.org/10.1017/S0010437X06002181)

If $w\ge5$ is a prime label on $E$, then $w\mid v_2(E)$, so $\neg C(w)$ and hence $w\notin\{1093,3511\}$. Moreover, by [the simultaneous-singleton theorem](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality), total witness failure forces any prime label $w\ge5$ on $E$ to be base-two Wieferich ($w\in W_2$). (Indeed, if $w\notin W_2$, putting $t=w$ in [the single-label argument](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) forces $M_w\ne E$ and $w\mid n$, contradiction.) By Dorais–Klyve (2011, *J. Integer Seq.* 14, Art. 11.9.2), the only base-two Wieferich primes below $6.7\times10^{15}$ are $1093$ and $3511$. Thus
$$
w>6.7\times10^{15}.
$$
By [the elementary even-term bound](AllThreeTotalFailure.md#elementary-bound-on-the-even-term), total witness failure forces one odd term to share $w$ and yields $2w+1\le P(D)$, whence $P(D)>1.34\times10^{16}$.

Suppose next that **any** prime $p\ge5$ is shared by two distinct whole terms. Either $p$ labels $E$ (taking $w=p$), or $p$ is shared by the two odd terms. In the latter case, $E=a^p-b^p>0$ has reduced label $3$ or $4$ only if $a^p-b^p$ is a cube or square with $p\ge5$, which is excluded by Darmon–Merel (using modularity over $\mathbb Q$). Hence $E$ still carries an actual prime label $w\ge5$, again forcing $w>6.7\times10^{15}$ and $P(D)>1.34\times10^{16}$. [Cutoff inequalities](../lean/WieferichTotalFailure.lean)

## Structural collapse below $1.34\times10^{16}$ and bounded-label range

Assume total witness failure and either $P(D)\le1.34\times10^{16}$ or $\max I\le6.7\times10^{15}$:
1. By Section 2, $E$ cannot admit any prime label $w\ge5$, so $E$ admits **only** reduced label $3$ or $4$, and **no** prime $p\ge5$ is shared by two whole terms.
2. Since $E$ has label $3$ or $4$, the coverage conclusion of [DiagonalFreyPrime](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) forces **every** prime label $p\in I$ (all on the two odd terms) to lie in $W_2$; if $p\in\{1093,3511\}$, Section 2 gives $p\nmid v_2(E)$.
3. Under $P(D)\le1.34\times10^{16}$, absence of shared primes $\ge5$ places the equality cleanly in the **disjoint branch** of [AllThreeTotalFailure](AllThreeTotalFailure.md): every actual label on every nonsquare odd term is at most $M(D)$, and every actual reduced label on **all three terms** is at most $(4M(D))^g$. (In particular, neither the level-$256d^2$ genus $h_D$ nor the exceptional extra-label configuration can arise.)
4. In the two-cube subcase of [AllThreeTotalFailure](AllThreeTotalFailure.md#bounding-the-third-term), $U=A^3$ is an odd cube, $E=B^3$ is an even cube, and $S=C_0^{2q}$ is a square with prime label $q\ge5$. By Chen–Siksek, Theorem 2, the primitive signed equation $A^3+(\pm B)^3=(C_0^2)^q$ has no solutions for $3\le q\le10^9$. Since $1093,3511\le10^9$, this eliminates $1093$ and $3511$, ruling out $\max I\le6.7\times10^{15}$ completely and forcing $6.7\times10^{15}<q\le M(D)$ with $q\in W_2$ whenever $P(D)\le1.34\times10^{16}$. [Chen–Siksek, Theorem 2](https://doi.org/10.1016/j.jalgebra.2009.03.010)

When $\max I\le6.7\times10^{15}$ (extending the $\max I\le1093$ range of [DiagonalFreyPrime](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) by a factor exceeding $6\times10^{12}$), this forces $I\subseteq\{1093,3511\}$ with no shared prime $\ge5$, $p\nmid v_2(E)$ for every $p\in I$, and $E$ of label $3$ or $4$.

## Double-Wieferich obstruction on the extra-label configuration

By [AllThreeTotalFailure](AllThreeTotalFailure.md#bounding-the-third-term), even when $P(D)>1.34\times10^{16}$, the **only** configuration allowing any actual reduced label $q>(4M(D))^g$ on any term is when $S$ is a square odd term ($3\nmid S$) carrying an unshared prime label $q>(4M(D))^g$ together with a bounded shared prime label ($r\ge5$ shared with $E$, or $p\ge5$ shared with $U$). Whenever $p\ge5$ is shared between $S$ and $U$, Darmon–Merel excludes labels $3$ and $4$ on $E=a^p-b^p$, so in **either** case $E$ admits an actual prime label $r\ge5$. Thus:
- $r$ labels $E$, so Section 2 forces $r\in W_2\setminus\{1093,3511\}$ and $6.7\times10^{15}<r\le\lfloor(P-1)/2\rfloor<(4M(D))^g<q$ [size comparison](../lean/WieferichTotalFailure.lean);
- because $q$ is unshared on $S$ and every odd prime $\ell\ne q$ dividing $U$ satisfies $q\mid v_\ell(U)$, failure on the nonsquare odd term $U$ forces $q\mid U$, hence $q\nmid E$ by primitivity; by [the single-label reciprocity argument](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality), every odd-term singleton prime $q$ with $q\nmid E$ satisfies $q\in W_2$ (via $2^{v_2(E)}\equiv(-x/y)^q\pmod{q^2}$ when $q\nmid v_2(E)$, or Gras–Quême when $q\mid v_2(E)$).

Therefore, an extra label $q>(4M(D))^g$ on **any** equality under total witness failure requires **two distinct** unknown base-two Wieferich primes $r,q\in W_2$ exceeding $6.7\times10^{15}$ ($6.7\times10^{15}<r<q$).

## Verification and remaining gaps

Run `python3 -I -B verify_wieferich_even_label.py` to check $W_2\cap[5,10000]=\{1093,3511\}$, regularity of $1093$, the exact irregular indices $\{1416,1724\}$ and Faulhaber $v_{3511}(B_{2j\cdot3511})=2<3$ valuations at $p=3511$, and the Vandiver cyclotomic-unit test at $q=21067$. Run `lake env lean WieferichTotalFailure.lean` for the Lean 4 certificates (`prime_1093`, `prime_3511`, `prime_21067`, `wieferich_1093`, `wieferich_3511`, `even_label_forces_large_P`, `small_P_forces_even_label_small`, `faulhaber_padic_lower_bound`, `chen_siksek_excludes_known_wieferich`, and `extra_label_exceeds_even_label`, passing with standard axioms only).

Even for small $D$ such as $D\in\{3,6\}$ ($M(D)=12^{33}\gg3511$), unshared primes $p\in\{1093,3511\}$ on an odd term with $p\nmid v_2(E)$ and $E$ of label $3$ or $4$ remain open under total witness failure. Making the fixed-$D$ Darmon–Granville height ceiling effective, allowing $D$ to vary, and forcing a forbidden prime divisor on the complementary retained-prime branch remain open.
