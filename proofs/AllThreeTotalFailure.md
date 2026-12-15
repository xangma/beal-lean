# Bounding an exponent on all three terms under total witness failure

Let $X+Y=H$ be a primitive positive equality of three nonunit powers, with actual reduced labels ($4$ or odd primes) on each complete term. Put $T=XYH$, $D=\operatorname{sf}(T)$, $d=D_{\mathrm{odd}}$, $P=P(D)$ (with $P(1)=1$), and
$$
 Q=\prod_{\substack{\ell\mid d\\\ell\ {\rm prime}}}(\ell+1),\qquad
 g=1+4(d-1)Q=\dim S_2(\Gamma_0(32d^2)),\qquad
 h_D=1+4(8d-3)Q=\dim S_2(\Gamma_0(256d^2)),
$$
$$
 M(D)=\max\{163,(4P)^g\},\qquad
 B(D)=\max\{163,(4P)^{h_D}\},\qquad
 B_3(D)=\max\{B(D),(4M(D))^g\}.
$$
Under total witness failure (every actual prime label $p\ge5$ satisfies $p\mid v_\ell(T)$ at every odd prime $\ell\ne p$), the two-odd-square theorem forces $D\notin\{1,2\}$, hence $d\ge3$, $P\ge3$, $Q\ge4$, $h_D\le g^2$, and $B(D)\le(4M(D))^g=B_3(D)$. [Two odd squares](OddSquareWitnesses.md) · [Unified two-term theorem](TotalWitnessFailure.md)

**Theorem.** Suppose total witness failure holds on $X+Y=H$. Then:
1. **Even term (elementary bound):** Every actual reduced label $r$ on the even term $E$ satisfies
   $$r\le\max\bigl\{4,\lfloor(P-1)/2\rfloor\bigr\}.$$
2. **Nonsquare odd terms:** Every actual reduced label $p$ on every nonsquare odd term $U$ satisfies $p\le B(D)$.
3. **All three terms:** **All three whole terms** admit actual reduced labels at most $B_3(D)=(4M(D))^g$. Moreover:
   - Whenever **no prime $p\ge5$ labels two distinct whole terms** (removing the both-odd-large-labels hypothesis of the earlier disjoint bound), **every** actual reduced label on **all three terms** is at most $(4M(D))^g$.
   - Even with shared labels, the **only** configuration that can carry an extra label $q>(4M(D))^g$ on any term is when one odd term $S$ is a whole square ($3\nmid S$) that already shares a prime $p\ge5$ ($p\le B(D)$) with the nonsquare odd term $U$ **and** shares a different prime $r\ge5$ ($r\le\lfloor(P-1)/2\rfloor$, $r\mid U$) with $E$, while $q$ is unshared on $S$ (with $q\mid U$, $q\nmid v_q(U)$).
4. **Finite signature list:** For each fixed $D$, total witness failure occurs only on a finite, explicitly bounded set of reduced Beal signatures $(r_1,r_2,r_3)$ with $r_i\le(4M(D))^g$, giving finitely many heights per fixed $D$ directly from unit-coefficient Darmon–Granville signatures. [Research record](../research/results/witness.md#all-three-exponents-after-total-witness-failure)

## Elementary bound on the even term

Let $r$ be any actual reduced label on $E$. If $r\in\{3,4\}$, then $r\le 4$. Suppose $r\ge5$ is prime. The two odd terms $U_1,U_2$ are nonzero and coprime, and total witness failure at $r$ forces $r\mid v_\ell(U_1U_2)$ for every odd prime $\ell\ne r$. Since $r$ cannot divide both $U_1$ and $U_2$, at least one (say $U_1$) is prime to $r$ and is therefore a whole $r$th power. [Even-label sharing check](../lean/AllThreeTotalFailure.lean)

Thus $r$ is shared by $E$ and $U_1$. Writing the third odd term as $U_2=W^s=a^r-b^r>0$ with signed coprime roots $|a|,|b|>1$, total witness failure at $r$ plus Fermat’s Last Theorem force $r\mid W$, so the shared-prime cyclotomic theorem gives $2r+1\le P$, i.e., $r\le\lfloor(P-1)/2\rfloor$. This uses no modular forms. [Shared odd third term](TotalWitnessFailure.md#shared-prime-exponent-with-an-odd-third-term) · [Cyclotomic factor](SharedPrimeGauss.md#an-odd-multiplicity-prime-on-the-third-term)

## Every label on every nonsquare odd term

Let $U$ be any nonsquare odd term and $p$ any actual reduced label on $U$.
- If $p\in\{3,4\}$, then $p=3\le B(D)$ (since $U$ is nonsquare).
- If $p\ge5$ is shared with $E$, then $p\le\lfloor(P-1)/2\rfloor\le B(D)$ by the preceding section.
- If $p\ge5$ is shared with the other odd term $S$, then $p\le B(D)$ by the even-third-term shared bound. [Shared even third term](TotalWitnessFailure.md#shared-prime-exponent-with-an-even-third-term)
- If $p\ge5$ is unshared on $U$, total witness failure forces every odd prime $\ell\ne p$ on $S$ and $E$ to have $p$-divisible multiplicity. Since $S$ is not a whole $p$th power, $p\mid S$ and $p\nmid v_p(S)$, while $p\nmid E$ by primitivity. Thus the odd part of $E$ is a whole $p$th power and $p\nmid v_2(E)$. For $p>\max\{163,P\}$, designate $U$ at $p$ with weighted companion $E$ and square side $S=C_Sv^2$. Across **every** dyadic depth $k=v_2(E)\ge3$ (including $k=5$, which gives $\nu=3\le 5$ in the dyadic level table), the minimal level divides $32d^2$, the character is trivial because $p>\max\{2,P(d)\}$ implies $p\nmid\varphi(32d^2)$, and any odd prime $t\mid\operatorname{sf}(U)\mid d$ satisfies $t\le P<p$ and is removed from the actual level. The trace norm bound gives $p\le(4t)^g\le(4P)^g\le M(D)\le B(D)$. [Disjoint nonsquare bound](DisjointWitnessFailure.md#a-removed-prime-on-the-designated-odd-term) · [Totient check](../lean/AllThreeTotalFailure.lean)

## Bounding the third term

Fix a nonsquare odd term $U$ (guaranteed by the two-odd-square theorem) and let $S$ be the other odd term. If $S$ is nonsquare, has a label in $\{3,4\}$, or shares a prime label $p\ge5$ with $E$ or $U$, then $S$ already carries a label at most $B(D)$ by the two previous sections.

Otherwise $S$ is a whole **square** and every actual reduced label on $S$ is an unshared prime $q\ge5$. Fix any such $q$. If $q\le\max\{163,P\}$, then $q\le M(D)<(4M(D))^g$. Suppose $q>\max\{163,P\}$.

**Subcase A: $U$ admits a prime label $p\ge5$.** Since every label on $S$ is unshared, $p$ is either unshared on $U$ (so $p\le M(D)$ by the preceding section, and $p\mid S$ with $p\nmid v_p(S)$ by failure on the non-$p$th-power odd companion $S$) or shared between $U$ and $E$ (so $p\le\lfloor(P-1)/2\rfloor\le M(D)$, and $p\mid S$ by total failure plus Fermat’s Last Theorem on $S=a^p-b^p$). In either case, $p$ is an odd prime dividing $S$ with $p\le M(D)$, and $p\ne q$ because $q$ is unshared on $S$ while $p$ labels $U$. Designating $S$ at $q$ with weighted companion $E$ and square side $U=C_Uv^2$ gives a weight-two comparison form at level dividing $32d^2$ with trivial character ($q>\max\{2,P(d)\}$ gives $q\nmid\varphi(32d^2)$). Because $p\mid S$ is prime to $U$ and $E$, $p\ne q$, and $q\mid v_p(S)$, the prime $p$ is removed from the actual level, giving
$$
 q\le(4p)^g\le(4M(D))^g.
$$
Note that if $S$ shares no prime $\ge5$ with $E$ or $U$—in particular in the entire **disjoint-label** case—then **every** actual reduced label $q$ on $S$ satisfies this bound, so **all** actual reduced labels on all three terms lie below $(4M(D))^g$.

**Subcase B: $U$ has no prime label $\ge5$.** Since $U$ is nonsquare, its only reduced label is $3$, so $U=A^3$ is an odd cube. Any prime label $r\ge5$ on $E$ would have to be shared with $U$ or $S$ by Section 1, which is impossible since $U$ has no prime label $\ge5$ and every label on $S$ is unshared (also $a^r\pm b^r=A^3$ is excluded by Darmon–Merel). Thus $E$ has label $3$ or $4$. If $E$ had label $4$, then $E$ would be a fourth power, $S$ a square, and $U=A^3$ an **odd** cube, which is impossible at every height by the fourth-power-and-square theorem. [Fourth power and second square](FourthPowerAndSquare.md)

Hence $E=B^3$ is an even cube, giving a primitive signed equality $A^3+(\pm B)^3=(C_0^2)^q$ with $B$ even and $A,C_0$ odd. Since $q>163\ge17$, taking $(a,b,Z)=(\pm B,\pm A,C_0^2)$ satisfies $2\mid aZ$, so Chen–Siksek’s Proposition 2.1(iii) forces $3\mid Z$, hence $3\mid S$. By primitivity, $3\nmid UE$, while $3\ne q$ and $q\mid v_3(S)$. Designating $S$ at $q$ with weighted companion $E$ and square side $U=C_Uv^2$ removes $t=3$ from the level dividing $32d^2$. Since $P\ge3$ and $(1+\sqrt3)^2\le12$, the trace norm bound gives
$$
 q\le(1+\sqrt3)^{2g}\le 12^g\le(4P)^g\le M(D).
$$
Thus Subcase B forces $q\le M(D)$ unconditionally. [Chen–Siksek, Proposition 2.1](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3) · [Trace comparison](../lean/AllThreeTotalFailure.lean)

**Sole exceptional extra-label configuration.** An extra label $q>(4M(D))^g$ on $S$ can coexist with the theorem only when $S$ is a whole square ($3\nmid S$) that already carries a bounded shared label, while $q$ is unshared on $S$. Indeed, if $S$ shares $p\ge5$ with $U$, then $S=C_0^{2p}$ and total failure at the unshared $q$ puts $q\mid U$ rather than $p\mid S$. Likewise, if $S$ shares $r\ge5$ with $E$, then $r\mid U$ lies on the square side $C_U$ rather than on $S$, and $E$ cannot be a fourth power opposite square $S$ and odd nonsquare $U$ by the fourth-power-and-square theorem. Thus $S$ must already admit a bounded label $\le B(D)$, and every term still carries at least one reduced label at most $B_3(D)=(4M(D))^g$.

## Genus comparison and finite signature list

For $d\ge3$, $P\ge3$, and $Q\ge4$, we have $g=1+4(d-1)Q\ge33$ and
$$
 h_D=1+4(8d-3)Q\le g^2,\qquad B(D)=\max\{163,(4P)^{h_D}\}\le(4M(D))^g=B_3(D).
$$
Selecting one bounded reduced label $r_i\le(4M(D))^g$ on each of the three terms $X,Y,H$ gives a finite, explicitly bounded set of unit-coefficient reduced Beal signatures $(r_1,r_2,r_3)$ for each fixed $D$. (At least one of $r_1,r_2,r_3$ is $\ge5$ because two fourth powers and all $(3,3,3)$, $(3,3,4)$, $(3,4,4)$ signatures are impossible.) Darmon–Granville’s Theorem 2 therefore yields finitely many primitive equalities at each fixed $D$ directly from the bounded signature triple $(r_1,r_2,r_3)$, without projecting via square classes. [Genus and bound comparisons](../lean/AllThreeTotalFailure.lean) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

Making the fixed-$D$ height ceiling effective, allowing $D$ to vary, and forcing a forbidden prime divisor on the complementary retained-prime branch remain open.
