# Retained witnesses through exponent $3510$

Let $X+Y=H$ be a primitive positive equality of three nonunit powers, with actual reduced labels ($4$ or odd primes) on each complete term. Write $I$ for the set of distinct actual prime labels at least $5$, $E$ for the even term, and $T_p=\{\ell\mid XYH\text{ odd prime}:p\nmid v_\ell(XYH)\}$ for $p\in I$. [Wieferich total-failure restrictions](WieferichTotalFailure.md) · [Research record](../research/results/curves.md#retained-witness-through-exponent-3510)

**Theorem.** At every height and every squarefree part $D=\operatorname{sf}(XYH)$:
1. **Good-reduction trace test on $a^2+b^3=c^p$:** For every nontrivial primitive integer solution $(a,b,c)$ ($|a|,|b|,|c|>1$, $\gcd(a,b,c)=1$) to $a^2+b^3=c^p$ with prime $p\ge17$ and $p\mid ab$, the Freitas–Naskręcki–Stoll twisted Frey curve $E_{(a,b,c)}^{(d)}$ ($d\in\{\pm1,\pm2,\pm3,\pm6\}$) and its matched curve $E'\in\{\texttt{27a1},\texttt{54a1},\texttt{96a1},\texttt{288a1},\texttt{864a1},\texttt{864b1},\texttt{864c1}\}$ both have good reduction at $p$ and satisfy the exact integer equality $a_p(E_{(a,b,c)}^{(d)})=a_p(E')$.
2. **Exclusion of $(3,4,1093)$ and $(4,3,3511)$:**
   - The equation $a^2+b^3=c^{1093}$ has no nontrivial primitive solution with $1093\mid a$, and none with $4\mid a$ and $1093\mid b$. Consequently, signature $(3,4,1093)$ cannot occur under total witness failure in any placement.
   - The equation $a^2+b^3=c^{3511}$ has no nontrivial primitive solution with $3511\mid b$, excluding $(4,3,3511)$ (even fourth power) under total witness failure; when $3511\mid a$ with $a=A^2$ odd and $b=\pm B$ even, only `288a1` survives symplectically, forcing $b\equiv-2\pmod8$ ($v_2(B^3)=3$), $c\equiv1\pmod8$, and $3\nmid c$.
3. **Retained witnesses through exponent $3510$:** Every primitive positive Beal equality with $\max I\le3510$ (at every height, every $D$, and every placement) admits some $p\in I$ and an odd prime $\ell\notin\{2,p\}$ dividing $XYH$ with $p\nmid v_\ell(XYH)$.
4. **Three-case classification through $6.7\times10^{15}$:** Whenever $\max I\le6.7\times10^{15}$, total witness failure forces $3511\in I$ and restricts the equality to one of three rigid configurations:
   - $I=\{3511\}$ with signature $(3,4,3511)$, even cube $E=B^3$ ($v_2(E)=3$, $\pm B\equiv-2\pmod8$), odd fourth power $U_2=A^4$ ($3511\mid A$), odd $U_1=C^{3511}$ ($\pm C\equiv1\pmod8$, $3\nmid C$), and $E_{(A^2,\pm B,\pm C)}^{(d)}[3511]\cong\texttt{288a1}[3511]$ symplectically;
   - $I=\{1093,3511\}$ with signature $(3,1093,3511)$ ($E=B^3$, $U_1=A^{1093}$, $U_2=C^{3511}$ with $3511\mid A$, $1093\mid C$, $1093\nmid v_2(E)$, and $3511\nmid v_2(E)$);
   - $I=\{1093,3511\}$ with signature $(4,1093,3511)$ ($E=B^4$, $U_1=A^{1093}$, $U_2=C^{3511}$ with $3511\mid A$, $1093\mid C$, $1093\nmid v_2(E)$, and $3511\nmid v_2(E)$).

## Good-reduction trace equality for $a^2+b^3=c^p$

Let $(a,b,c)$ be a nontrivial primitive solution to $a^2+b^3=c^p$ for prime $p\ge17$ with $p\mid ab$. By primitivity, $p\nmid c$. By Freitas–Naskręcki–Stoll, Proposition 2.2 and Lemma 2.1, there exist $d\in\{\pm1,\pm2,\pm3,\pm6\}$ and one of the seven elliptic curves $E'$ above such that $E_{(a,b,c)}^{(d)}[p]\cong E'[p]$ as $G_{\mathbb Q}$-modules (and matching their $2$-adic and $3$-adic tables). Since $p\ge17$ and $p\nmid c$, the Frey discriminant $\Delta=-12^3 d^6 c^p$ is prime to $p$; likewise all seven curves $E'$ have discriminant supported solely on $\{2,3\}$, so both $E_{(a,b,c)}^{(d)}$ and $E'$ have good reduction at $p$. [Exact discriminant check](../scripts/verify_witness_through_3510.py) · [Freitas–Naskręcki–Stoll, Lemma 2.1 and Proposition 2.2](https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=6)

Restricting $E_{(a,b,c)}^{(d)}[p]\cong E'[p]$ to $G_{\mathbb Q_p}$ compares two good-reduction elliptic curves over $\mathbb Q_p$ at $p\ge17$:
- If $E'$ is supersingular at $p$, Serre's Proposition 12 makes $E'[p]$ irreducible over the tame inertia group $I_p$, forcing $E_{(a,b,c)}^{(d)}$ to be supersingular at $p$ as well, hence $a_p(E_{(a,b,c)}^{(d)})=0=a_p(E')$.
- If $E'$ is ordinary at $p$, Serre's Proposition 11 gives an exact sequence $0\to\mathbb F_p(\chi_p\psi)\to E'[p]\to\mathbb F_p(\psi^{-1})\to0$ over $G_{\mathbb Q_p}$ with $\psi$ unramified and $\psi(\operatorname{Frob}_p)\equiv a_p(E')^{-1}\pmod p$. Because the cyclotomic character $\chi_p$ acts nontrivially on $I_p$ (as $p>2$), $\mathbb F_p(\psi^{-1})$ is the unique $1$-dimensional $I_p$-invariant quotient, so $\operatorname{Frob}_p$ has the same eigenvalue on the $I_p$-coinvariants of both modules, giving $a_p(E_{(a,b,c)}^{(d)})\equiv a_p(E')\pmod p$.

By Hasse's bound, $|a_p(E_{(a,b,c)}^{(d)})|,|a_p(E')|\le2\sqrt p$. For every $p\ge17$, $4\sqrt p<p$, so congruence modulo $p$ forces exact integer equality $a_p(E_{(a,b,c)}^{(d)})=a_p(E')$. Because quadratic twisting preserves $j$-invariant:
- if $p\mid b$, then $E_{(a,b,c)}^{(d)}\bmod p:y^2=x^3-2ad^3$ has $j\equiv0\pmod p$, so $a_p(E')$ belongs to the $\le6$-element $j=0$ trace set over $\mathbb F_p$;
- if $p\mid a$, then $E_{(a,b,c)}^{(d)}\bmod p:y^2=x^3+3bd^2 x$ has $j\equiv1728\pmod p$, so $a_p(E')$ belongs to the $j=1728$ trace set over $\mathbb F_p$ (which is $\{0\}$ when $p\equiv3\pmod4$). [Serre, Propositions 11–12](https://doi.org/10.1007/BF01405086) · [Hasse equality](../lean/WitnessThrough3510.lean)

## Exclusion of $(3,4,1093)$ and restriction of $(3,4,3511)$

Direct point counts over $\mathbb F_{1093}$ and $\mathbb F_{3511}$ give the Frobenius traces of all seven FNS curves, together with the $j=0$ and $j=1728$ trace sets:

| Curve | $a_{1093}(E')$ | $a_{3511}(E')$ | CM ring |
| --- | ---: | ---: | --- |
| `27a1` | $-22$ | $-79$ | $\mathbb Z[\omega]$ |
| `54a1` | $14$ | $20$ | — |
| `96a1` | $22$ | $100$ | — |
| `288a1` | $66$ | $0$ | $\mathbb Z[i]$ |
| `864a1` | $-54$ | $84$ | — |
| `864b1` | $6$ | $3$ | — |
| `864c1` | $22$ | $-49$ | — |

At $p=1093\equiv13\pmod{24}$, the $j=0$ trace set is $\{\pm22,\pm43,\pm65\}$ ($4\cdot1093=22^2+3\cdot36^2$) and the $j=1728$ trace set is $\{\pm4,\pm66\}$ ($1093=33^2+2^2$). Because $1093\equiv1\pmod{12}$, FNS Table 4 (Lemma 6.1 via Bilu–Parent–Rebolledo) eliminates both CM curves `27a1` and `288a1` (`288a2` is $2$-isogenous to `288a1`), and $2$-adic/symplectic criteria eliminate `54a1`. Every remaining curve (`96a1`, its $2$-isogenous curve `96a2`, `864a1`, `864b1`, `864c1`) has $a_{1093}\in\{22,-54,6\}$, disjoint from $\{\pm4,\pm66\}$. Thus $1093\mid a$ is impossible in $a^2+b^3=c^{1093}$. Moreover, when $4\mid a$, FNS Table 1 row $i_2=2$ allows only `288a1`, `864a1`, `864b1`; eliminating `288a1` leaves `864a1` ($-54$) and `864b1` ($6$), both outside $\{\pm22,\pm43,\pm65\}$, so $4\mid a$ and $1093\mid b$ is also impossible. [FNS Tables 1–4 and Lemma 6.1](https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=13) · [Trace disjointness](../lean/WitnessThrough3510.lean)

Under total witness failure on a $(3,4,1093)$ equality, [WieferichTotalFailure](WieferichTotalFailure.md) forbids $1093$ on $E$, and Darmon–Merel forbids $1093\mid E$ when $E$ is a cube or fourth power (`DiagonalFreyPrime`, cover rules). Absorbing signs into $a=A^2$, $b=\pm B$, $c=\pm C$ gives $a^2+b^3=c^{1093}$ with either $E=A^4$ ($4\mid a$, $1093\mid b$) or $E=B^3$ ($1093\mid a$), both ruled out above. [Diagonal Frey prime](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality)

At $p=3511\equiv7\pmod{24}$, the $j=0$ trace set is $\{\pm37,\pm79,\pm116\}$ ($4\cdot3511=79^2+3\cdot51^2$) and the $j=1728$ trace set is $\{0\}$. Since $3511\equiv1\pmod3$, FNS Table 4 eliminates `27a1` and leaves `54a2` ($3$-isogenous to `54a1`, trace $20$), `96a1` ($100$), `288a1` ($0$), `864a1` ($84$), `864b1` ($3$), and `864c1` ($-49$). None belongs to $\{\pm37,\pm79,\pm116\}$, so $3511\mid b$ is impossible in $a^2+b^3=c^{3511}$ (eliminating even fourth power $(4,3,3511)$ under total witness failure). When $3511\mid a$, $a_{3511}(E')=0$ eliminates all five non-CM curves, leaving only `288a1` symplectically. With $a=A^2$ odd and $b=\pm B$ even, FNS Tables 1–3 put `288a1` in row $i_2=6$ ($b\equiv-2\pmod8$, giving $v_2(E)=v_2(B^3)=3$ and $c^{3511}\equiv1+0\equiv1\pmod8$, hence $c\equiv1\pmod8$) and columns $i_3\in\{2,6,8\}$ (in particular $3\nmid c$, since $3\mid c$ occurs only in column $i_3=1$, curve `96a1`). [Mod-8 check](../lean/WitnessThrough3510.lean)

## Complete witness existence through $3510$ and classification through $6.7\times10^{15}$

Suppose $X+Y=H$ has $\max I\le6.7\times10^{15}$ and fails all retained-prime tests ($T_p=\{p\}$ for every $p\in I$). Since $I=\varnothing$ is impossible (all $\{3,4\}$ signatures are excluded), [WieferichTotalFailure](WieferichTotalFailure.md#structural-collapse-below-134times1016-and-bounded-label-range) forces $E$ to carry reduced label $3$ or $4$, forces no prime $\ge5$ to be shared, and restricts $I$ to a nonempty subset of $W_2\cap[5,6.7\times10^{15}]=\{1093,3511\}$ with $p\nmid v_2(E)$ for every $p\in I$.

If $\max I\le3510$, then $I=\{1093\}$ on a single odd term $U_1=C^{1093}$, while $(E,U_2)$ carry reduced labels from $\{3,4\}$:
- $(3,3,1093)$ is excluded by Chen–Siksek, Theorem 2 ($1093\le10^9$);
- $(4,4,1093)$ is excluded by [the fourth-power-and-square theorem](FourthPowerAndSquare.md) (two fourth powers cannot occur in any primitive equality at any height);
- $(3,4,1093)$ in both even placements is excluded by Section 2 above.

Hence total witness failure is **impossible** for $\max I\le3510$, proving unconditional existence of a retained odd companion witness for every primitive equality with $\max I\le3510$.

For $\max I\le6.7\times10^{15}$, total failure therefore forces $3511\in I$. Because [DiagonalFreyPrime](DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) (with Darmon–Merel excluding label $3$ or $4$ on an even term equal to a sum of two $p$th powers) prevents any singleton prime $p\in I$ from dividing $E$, and [WieferichTotalFailure](WieferichTotalFailure.md) prevents $1093$ or $3511$ from dividing $v_2(E)$, the remaining possibilities split by $I$:
- **$I=\{3511\}$:** $E$ and $U_2$ carry labels from $\{3,4\}$ while $U_1=C^{3511}$. Chen–Siksek Theorem 2 ($3511\le10^9$) excludes $(3,3,3511)$, [FourthPowerAndSquare](FourthPowerAndSquare.md) excludes $(4,4,3511)$, and Section 2 ($3511\mid b$) excludes $(4,3,3511)$. Only Case 1 ($E=B^3$ even, $U_2=A^4$ odd, $U_1=C^{3511}$ odd with $3511\mid A$ and the `288a1` congruence conditions above) survives.
- **$I=\{1093,3511\}$:** Since no prime $\ge5$ is shared, the two odd terms carry distinct labels $1093$ and $3511$ ($U_1=A^{1093}$, $U_2=C^{3511}$), forcing $3511\mid A$ and $1093\mid C$, while $E$ carries label $3$ (Case 2) or $4$ (Case 3) with $1093\nmid v_2(E)$ and $3511\nmid v_2(E)$.

## Verification and remaining gaps

Run `python3 -I -B verify_witness_through_3510.py` to check $W_2\cap[5,3510]=\{1093\}$, the $\{2,3\}$-supported discriminants of all seven FNS curves, all fourteen traces $a_{1093}$ and $a_{3511}$ by both Euler criterion and direct point counting, both $j=0$ and $j=1728$ trace sets, and the mod-$4,8,9$ residue assertions. Run `lake env lean WitnessThrough3510.lean` to check the Lean 4 certificates (`hasse_forces_exact_trace_eq`, `mod_24_and_cm_identities`, `square_mod_4_ne_two`, `survivor_3511_c_mod_8`, `trace_disjointness_1093`, and `trace_disjointness_3511`, passing with standard axioms only).

Eliminating the three configurations involving $3511$ below $6.7\times10^{15}$ remains open (Case 1 lies on the non-split Cartan curve $X_{\texttt{288a1}}(3511)$, while Cases 2 and 3 carry signatures $(3,1093,3511)$ and $(4,1093,3511)$ with $1093\nmid v_2(E)$ and $3511\nmid v_2(E)$). Extending witness existence beyond $3510$, bounding the exponent for unrestricted $D$, and forcing a forbidden prime divisor on the retained-prime branch also remain open.
