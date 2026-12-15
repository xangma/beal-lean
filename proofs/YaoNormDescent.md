# Norm descent of the first two Yao maps

[Research record](../research/results/division.md#norm-descent-to-untwisted-yao-torsion-fields) · [Actual class-group maps](HigherYaoQuotients.md#the-forced-levels) · [Yao, v1, Remark 7.8](https://hexagonmath.org/pdf/2612.00786v1#page=25)

## What descends

Take any primitive positive $X+Y=H$ in three nonunit powers of independently reduced exponents (4 or any odd prime). This includes a least counterexample. Write $(X_1,X_2,X_3)=(X,Y,-H)$. For **each actual** prime $q\ge7$ of $XYH$, take its unique index $i$ and the cyclic ordering $(i,j,k)$. Put $r=v_q(X_i)$, $s=-X_j/X_k$, $1-s=-X_i/X_k$. Thus
$$
 t_4=-s(1-s)^2=\frac{X_jX_i^2}{X_k^3},\qquad
 t_6=s^2(1-s)^3=-\frac{X_j^2X_i^3}{X_k^5}.
$$
Use $E_4:y^2=x^3+t_4x$ and $E_6:y^2=x^3+t_6$, and write $E_\nu^0$ for the corresponding curve with coefficient 1. Define
$$
 F=\mathbb Q(\zeta_{12}),\quad B_q=F(E_4^0[q],E_6^0[q]),\quad
 K_\nu=\mathbb Q(E_\nu[q]),\quad L=B_qK_4K_6.
$$
Yao's simultaneous untwisting field gives a common overfield of degree dividing 144 over $B_q$. Here $L$ uses only the two actual fields at the given index.

**Theorem.** Suppose a nonzero $\operatorname{Gal}(K_\nu/\mathbb Q)$-equivariant first map
$\phi_\nu:\operatorname{Cl}(K_\nu)/q\to E_\nu[q]$ exists. Pull it to $\operatorname{Cl}(L)/q$ by field norm. Every nonzero scalar component stays nonzero. By a scalar component we mean composition with a nonzero linear functional on the torsion, also allowing scalar extension. The result depends on the twist.

* For $\nu=4$ **no** such component factors through $N_{L/B_q}$.
* For $\nu=6$ the components all factor or all fail. They factor if and only if (1) holds, where $\operatorname{sf}$ denotes the positive squarefree part.

$$
 \begin{gathered}
 T=|X_i|\text{ odd},\quad 3\mid T,\quad \operatorname{sf}(T)\in\{q,3q\},\\
 E=|X_j|=(2u)^3,\qquad W=|X_k|=v^6,\qquad u,v\text{ odd and positive}.
 \end{gathered}                                                     \tag{1}
$$

The three placements $i=1,2,3$ respectively give $T+E=W$, $W+T=E$, $E+W=T$. Thus 3 fixes the only possible index and the unique odd-depth prime above three on it fixes $q$. This is an equivalence for an existing map, with no assertion that (1) occurs.

In particular **simultaneous norm descent is impossible**. The conclusion holds whenever the maps exist, including the [forced range](HigherYaoQuotients.md#how-much-depth-can-be-lost) $q^2>2(\log H+\log9)/\log2$ since $r\ge3$. Below that threshold the existence question stays separate. The proof uses no restriction on the relation of $q$ to the reduced labels.

## Pullback and relative action

All these fields are Galois over $\mathbb Q$. Write $M_4=\mathbb Q(\sqrt{-1})$, $M_6=\mathbb Q(\sqrt{-3})$. For each curve and twist the CM action is defined over $M_\nu$ and the torsion is free of rank one over $\mathcal O_{M_\nu}/q$. See the [CM and irreducibility argument](HigherYaoQuotients.md#indivisibility-in-every-torsion-field). Thus $\phi_\nu$ is onto. Over $F=M_4M_6$ the four actions lie in products of
$$
 C_\nu=(\mathcal O_{M_\nu}/q)^\times,\qquad |C_\nu|=(q-1)^2\ \text{or}\ q^2-1.
$$
In particular $q\nmid[L:\mathbb Q]$ since $[F:\mathbb Q]=4$. This argument is specific to the first layer.

For $M=K_\nu$ or $B_q$, write $n_M$ for norm from $L$, $j_M$ for ideal extension to $L$ and use additive notation on class groups modulo $q$. Then
$$
 n_Mj_M=[L:M],\qquad j_Mn_M=\sum_{\sigma\in\operatorname{Gal}(L/M)}\sigma.
$$
On a prime the second equality counts each conjugate with multiplicity equal to its ramification index times its residue degree. Both norms are onto, so $\psi_\nu=\phi_\nu n_{K_\nu}$ is still an equivariant surjection. For $\Delta=\operatorname{Gal}(L/B_q)$, a scalar map $f=\lambda\psi_\nu$ factors through $n_{B_q}$ iff $f$ is $\Delta$-invariant. Necessity follows from invariance of norm. Conversely $[L:B_q]^{-1}f j_{B_q}$ gives the desired map. These tests also apply to factorization through the ordinary class-group norm with values killed by $q$.

Choose $w_\nu^\nu=t_\nu$. Divide $x,y$ by $w_\nu^2,w_\nu^3$ to compare to $E_\nu^0$. For an automorphism fixing $B_q$, the action on actual torsion in these coordinates is
$$
 (x,y)\longmapsto(\xi^2 x,\xi^3 y),\qquad \xi=\sigma(w_\nu)/w_\nu.
$$
Indeed the untwisted coordinates of a torsion point are fixed. For $\xi\ne1$ the difference of this CM automorphism from the identity is invertible on $q$-torsion, since the norm of $1-\xi$ is in $\{1,2,3,4\}$. Thus $B_qK_\nu=B_q(w_\nu)$ and $L=B_q(w_4,w_6)$ has relative degree dividing 24. If any such $\xi\ne1$ occurs then invariance would make $\lambda$ vanish on the image of $\sigma-1$ on the entire torsion. Consequently
$$
 f\text{ factors}\quad\Longleftrightarrow\quad K_\nu\subseteq B_q
 \quad\Longleftrightarrow\quad w_\nu\in B_q.                             \tag{2}
$$
Even when (2) holds, the global action on the descended vector quotient is that of the actual twist. The factorization does not identify it with the untwisted action over $\mathbb Q$. Taking linear combinations across the two curves adds no new invariant functional. Averaging over $\Delta$ is the identity on a descending component and zero on every obstructed component, since the average still factors through the same surjection $\psi_\nu$.

## Inertia away from the index prime

At $\ell\ge5$ different from $q$, $B_q$ is unramified by good reduction of both untwisted curves and the conductor of $F$. Over $B_q$ the relative inertia order for $B_q(w_\nu)/B_q$ is $\nu/\gcd(\nu,v_\ell(t_\nu))$. Indeed units have $\nu$-th roots over the maximal unramified extension by Hensel lifting, and the remaining uniformizer power has this exact denominator. For $m=v_\ell(XYH)$ the table gives the local conditions for trivial inertia.

| Owner | $v_\ell(t_4)$ | $v_\ell(t_6)$ | Quartic | Sextic |
|---|---:|---:|---|---|
| $X_i$ | $2m$ | $3m$ | $2\mid m$ | $2\mid m$ |
| $X_j$ | $m$ | $2m$ | $4\mid m$ | $3\mid m$ |
| $X_k$ | $-3m$ | $-5m$ | $4\mid m$ | $6\mid m$ |

Thus both companions would be twelfth powers away from six under simultaneous descent. The [cube witness](CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) and [fourth-power witness](FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers) each obstruct the corresponding map in either placement **other than their owner**. The latter can be taken on an [odd term](FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term) since the even power is divisible by eight and all terms exceed one. These results do not separate the owners or exclude $q$ itself as a witness on its owner. On $X_i$ itself even depth away from $2,3,q$ suffices for both local tests. To finish we need information at the omitted primes.

## The twists contained in the fixed field

**Claim.** The inertia groups over $q$ generate $\operatorname{Gal}(B_q/F)$.

Via the two untwisted actions this group embeds in $C_4\times C_6$ with equal determinants, namely the norms $u\bar u$ to $\mathbb F_q^\times$ by the Weil pairing. Fix one rational inertia image $I$ at $q$. It fixes $F$ and realizes every common determinant by total ramification of the cyclotomic field. For either projection, as $u$ runs over the projection of $I$, $\bar u/u$ runs over the **entire norm kernel**.

* In good ordinary reduction the inertia characters are the cyclotomic character and 1. The Cartan has order prime to $q$, so there is no unipotent part. An element with determinant generating $\mathbb F_q^\times$ and one eigenvalue 1 forces the split Cartan and generates all $(a,1)$ up to interchanging the two entries. The ratios give $(a^{-1},a)$.
* In good supersingular reduction the inertia image has order $q^2-1$ over $\mathbb Q_q$, hence fills the nonsplit Cartan. Here the ratios are $u^{q-1}$. For the order, every nonzero $q$-point is formal and its parameter has valuation $1/(q^2-1)$. Indeed the reduction of $[q]$ has first term in degree $q^2$ and the linear coefficient in characteristic zero is $q$. All intervening coefficients are divisible by $q$ and the absolute ramification index is one. Thus the inertia order is divisible by $q^2-1$, already the maximum available in the two Cartans.

These are the good-reduction cases of [Serre, §1.11, Propositions 11 and 12](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=16). We apply them only to $E_\nu^0$.

Let $J$ be the subgroup generated by inertia at **all** places over $q$. It is normal over $\mathbb Q$. For either $\nu$, lift the element of $\operatorname{Gal}(F/\mathbb Q)$ conjugating $M_\nu$ alone to $\kappa\in\operatorname{Gal}(B_q/\mathbb Q)$. Conjugation by this lift acts on $C_\nu$ by the bar and trivially on the other Cartan, by CM semilinearity on the two rank-one modules. For $g\in I$ the product $\kappa g\kappa^{-1}g^{-1}\in J$ therefore supplies $\bar u/u$ in that coordinate and 1 in the other. Thus $J$ contains both norm kernels separately. Matching the determinant first with an element of $I$ now puts every equal-determinant pair in $J$. This proves the claim without assuming independence of the two torsion fields.

Since $\mu_q\subseteq B_q$ and $\sqrt{-1}\in F$, also $\sqrt q\in B_q$. Pair $a$ with $-a$ in $\prod_{a=1}^{q-1}(1-\zeta_q^a)=q$ to see this, using that every $q$-th root of unity is a square in $\mu_q$. Put
$$
 d_\nu=t_\nu/q^{r\nu/2}.
$$
This is a $q$-unit by coprimality. Adjoining a $\nu$-th root of it to $F$ is unramified above $q$, since the defining polynomial has unit discriminant there. If $w_\nu\in B_q$, the root $w_\nu/(\sqrt q)^r$ is in $B_q$ and is therefore fixed by $J$. Conversely a root in $F$ gives $w_\nu\in B_q$. Thus (2) is the exact rational test
$$
\begin{aligned}
 d_4&\in F^{\times4}\cap\mathbb Q^\times=\{1,9,-4,-36\}\mathbb Q^{\times4},\\
 d_6&\in F^{\times6}\cap\mathbb Q^\times=\{1,-1,27,-27\}\mathbb Q^{\times6}.
\end{aligned}                                                         \tag{3}
$$
For a positive power value rotate the root by $\mu_\nu$ to be real in $\mathbb Q(\sqrt3)$. Its real conjugate is itself or its negative, so it is rational or a rational multiple of $\sqrt3$. For negative values divide first by $(1+\sqrt{-1})^4=-4$ or $\zeta_{12}^6=-1$, respectively. This proves both lists, including sufficiency.

## Simultaneous obstruction

A short check using both maps is
$$
 (w_4/w_6)^{12}=t_4^3/t_6^2=-1/s=X_k/X_j.
$$
The ratio of the roots would belong to $F$ by the common correction $(\sqrt q)^r$. The ramification indices $e$ of $F/\mathbb Q$ divide two at every finite prime, from the cyclotomic conductor 12. Thus $12\mid e\,v_\ell(X_k/X_j)$ for every prime $\ell$. Coprimality would make **both companions whole sixth powers**.

In fact whenever both companions are cubes, isolate $|X_i|=z^n$ to give $a^3+b^3=z^n$ with signed nonzero coprime cube roots, $z>1$ and any reduced label $n$ on $|X_i|$. [Chen–Siksek, Theorem 2 and Proposition 2.1(i)–(iii)](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3) exclude $3\le n\le10^9$, including 4. For the remaining primes interchange $a,b$ if needed to make $az$ even. Then $z$ is odd, $3\mid z$ and $v_2(a)=1$. Thus the even term has valuation three, impossible for two sixth powers. See also the [signed reduction](HalfRadical.md#two-cube-terms-at-any-height).

## The two maps separately

**Quartic.** If (2) holds, the odd-term fourth-power witness forces $X_i$ odd by the inertia table. Both companions are whole squares. Indeed all their depths above three are multiples of four and (3) gives even depths at two and three because the two companion coefficients in $v_\ell(t_4)$ are odd. Neither companion can be a fourth power. Otherwise the [fourth-power and second-square theorem](FourthPowerAndSquare.md) would make $|X_i|$ an even cube.

Consequently the odd companion must be $9y^4$, as only 3 can violate fourth-power divisibility there. The even companion must then be $4x^4$, with $x$ even since its original depth at two is at least three. We have $y$ odd and $\gcd(2x,3y)=1$. Now $v_2(d_4)\equiv2\bmod4$ in either order, so (3) forces $t_4<0$. Exactly $i=1,2$ have this sign. Hence $|X_i|$ is a summand and
$$
 |X_i|=|9y^4-4x^4|=|3y^2-2x^2|(3y^2+2x^2).
$$
The factors are odd since $y$ is odd, and prime to three since $3\nmid x$. They are coprime since a common odd prime would divide both $3y^2$ and $2x^2$. Each is 3 or 5 modulo eight and therefore has a prime $\ell\ge5$ of odd depth. These primes are distinct. At least one differs from $q$, contradicting the $X_i$ row of the table.

**Sextic.** By (3) the table for this map also applies at two. At three the requirement is $3\mid v_3(t_6)$, so the depth on either companion there must be divisible by three, with no condition on $v_3(X_i)$. Thus both companions are whole cubes. The signed result above forces $|X_i|$ odd and divisible by three, with even companion of depth three at two. Necessarily $X_j$ is the even one and $|X_k|=v^6$ is odd, since it is prime to three. The table gives $\operatorname{sf}(|X_i|)\mid 3q$.

If $r$ is even, that squarefree part divides three. Since $v^6\equiv1\bmod8$ and the even term is divisible by eight, $|X_i|\equiv\pm1\bmod8$. Thus $|X_i|$ must be a square $t^2$. The two odd squares cannot sum to the even term. The two remaining signs give $t^2=v^6\pm(2u)^3$, hence a rational point $(\pm2u/v^2,t/v^3)$ on $y^2=x^3+1$. The [complete group](SquareBranchCubeRadical.md#repeated-cubes) has only $(2,\pm3)$ off the axes. This would give $u=v^2$ and $v=1$ by coprimality, contrary to the nonunit hypothesis. This proves $r$ odd and gives (1). Conversely (1) gives $d_6$ equal to a signed sixth power times 1 or 27, directly from the formula for $t_6$. Hence (3) holds for either sign of $t_6$.

This excludes the proposed transfer of the given maps. It does not exclude the maps on the actual fields, an unrelated quotient on $B_q$, or a primitive equality. In particular it supplies no upper bound on the [weighted support of simultaneous quotients](YaoDivision.md#scope).

## Checks

[YaoNormDescent.lean](../lean/YaoNormDescent.lean) checks norm surjectivity and the invariant criterion given the two ideal identities and invertible degrees, the scalar obstruction, separation of the two commutator factors, generation given the kernels and determinants, the twist ratio and the quartic residues. [YaoDivision.lean](../lean/YaoDivision.lean) includes the divisibility equivalences for the table. The ideal identities, CM and inertia arguments and application to the three actual powers are written proofs. The existing [PARI check](../scripts/verify_square_branch_cube_radical.py) certifies the group of [36.a4](https://www.lmfdb.org/EllipticCurve/Q/36/a/4).

```sh
lake env lean lean/YaoNormDescent.lean
lake env lean lean/HigherYaoQuotients.lean
lake env lean lean/YaoDivision.lean
uv run --with cypari==2.5.7 python -B -c 'from scripts.verify_square_branch_cube_radical import check_repeated_cubes; check_repeated_cubes()'
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```
