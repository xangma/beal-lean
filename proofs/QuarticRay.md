# One outside prime can supply all the tested characters

[Research record](../research/results/quartic.md#one-outside-prime-for-quartic-characters) · [Support test](QuarticSupport.md) · [Lean](../lean/QuarticRay.lean)

## Question and answer

In any of the nine [quartic trace fields](QuarticTracePower.md#two-power-conditions-in-one-field), put $r=\max\{p:p\mid W,\ p\text{ prime}\}$. The previous argument forces an outside prime. Can reciprocity alone prevent one such prime from supplying the missing vector?

Fix **any finite list** of distinct good split primes $l$ for the exponent $r$ with invertible augmented unit matrix. Write $R$ for the product of the ramified factors of $\mathcal O_F/r$ and $J$ for its radical, with $J^2=0$. Use the [digit and projected logs](QuarticSupport.md#a-linear-equation-in-characteristic-r)
$$
 \chi(x)=(\delta(x),(d_l(x))_l)\ \in\
 G=J\oplus\bigoplus_l\mathbb F_r^{m-1}.
$$
The arguments are units at all places used. Require a unit also at the simple prime over $r$. In this section the generator is part of the choice. Passing to the quotient by unit rows makes the class independent of the generator.

**Realisation theorem.** Let $a\ge3$ be odd with $r\nmid a$. For any $t\in G$ and positive integer $M$, there are infinitely many distinct rational primes $q\equiv1\bmod M$ and totally positive integral generators $\pi$ with
$$
                   N_{F/\mathbb Q}(\pi)=q,\qquad 2a\,\chi(\pi)=t .
$$
We may require $q$ to split completely in any fixed finite Galois extension $L/\mathbb Q$ containing $F$ with $r\nmid[L:F]$, and avoid any finite set. The field for the additional square tests below has this property.

## Proof

Enlarge $M$ to a multiple of $r\prod_l l$. Write $d=[L:F]$. Choose $k$ such that $2a\cdot m\cdot 2d\cdot k\equiv1\bmod r$, possible since $r$ is odd and prime to $amd$.

Choose an integer $x$ of $F$ coprime to $M$ with $\chi(x)=kt$. At the ramified factors of $r$, a digit $v\in J$ is obtained from $1+v$ since $\delta(1+v)=1-(1+v)^{P-1}=v$ in characteristic $r$ for the power $P$ used in the support proof. Take 1 at the simple factor. At each $l$ any desired tuple is obtained by the corresponding product of fundamental units, since $d_l(e_j)$ is the $j$th standard vector. Take 1 at additional primes of $M$. These unit residues lift simultaneously by the Chinese remainder theorem. Higher powers in $M$ need only unit lifts.

In $F^\times$ form
$$
               y=\left(\frac{x^m}{N_{F/\mathbb Q}x}\right)^2.
$$
This is totally positive, is a unit at the modulus, and has norm exactly one. Each tested character kills rational scalars. Thus $\chi(y)=2mkt$. The denominator is legal because we use fractional ideals coprime to the modulus.

Let $H$ be the narrow ray class field of $F$ modulo $M\mathcal O_F$ and all real places, and $\sigma$ the Artin image of $(y)$. Lift $\sigma$ to an automorphism $\tau$ of $HL/F$. Since $L/F$ is Galois of degree $d$, $\tau^d$ fixes $L$ and restricts to $\sigma^d$ on $H$. This power step avoids any disjointness assumption. By [global class field theory](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=5) and [Chebotarev's theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6), the conjugacy class of $\tau^d$ occurs at a positive density of primes of $F$. We can restrict to degree one since primes of higher absolute residue degree have density zero. For such a prime $\mathfrak q$ the rational prime $q$ below it splits completely in $L/\mathbb Q$, as the two Frobenius actions agree at a degree-one prime. We omit ramified primes.

The restriction to $H$ is the same for every conjugate because $H/F$ is abelian. By the [narrow ray class definition](https://math.mit.edu/classes/18.785/2021fa/LectureNotes21.pdf#page=4), $\mathfrak q=(y^d)(z)$ for $z$ totally positive with $z\equiv1\bmod M\mathcal O_F$ locally. Hence $\pi=y^d z$ is integral because its ideal is integral, and its norm is $q$ by positivity and residue degree one. Its congruence with $y^d$ gives $q\equiv1\bmod M$ by taking norms locally (determinants of multiplication in an integral basis). Finally $2a\chi(\pi)=2a\cdot2dmkt=t$.

## Consequence for the nine certificates

Fix a square class $u$, and any unit and allowed-prime exponents $n,y$ in the [support test](QuarticSupport.md#split-primes-and-the-outside-contribution). Whenever each $S_l$ is nonempty, pick $s_l\in S_l$. Use the theorem with the target
$$
         \big(-c-nA-yB,\ (s_l-n-yD_l)_l\big).
$$
In this formula the matrices and row vectors are those of the support test, and $y$ now denotes a row of exponents. The first component belongs to $J$ by construction. A **single** prime ideal with generator $\pi$ and multiplicity $2a$ then makes the ramified equation and every projected split membership hold at once. This is precisely the outside multiplicity for $U=Wq^2$ and $Y=W^{(a-1)/2}q^a$. The choice $y$ may in particular encode orders $a$ at the simple primes over $W$ and zero at the other listed primes. Nonemptiness for all the concrete $S_l$ is checked in the [replay](../scripts/verify_quartic_support.py).

## At the outside prime itself

We can additionally arrange the correct local order of $H=4Z-t^2$ and the trace square condition at $q$. Start with $\mathbb Q(s,\zeta_m,\beta)$ from the [trace construction](QuarticTraceUnits.md#fixing-the-field), where $s^2=-W$ and $\beta^m=\lambda$. This is Galois since the conjugates of $\lambda$ are $\lambda^{\pm1}$. Its degree divides $2m(m-1)$. Adjoin square roots of all conjugates of the allowed $u$ and of $2(\zeta_m^i+\zeta_m^{-i})$ for all indices, closing under conjugation. These quantities are nonzero since $m$ is odd. The degree increases by a power of two, so the resulting $L$ qualifies by the nine coprimality checks.

At a chosen prime above $q$ use $V=1$ locally and $Y=W^{(a-1)/2}q^a$. Take the two $m$th roots $b,c'$ of $1\pm Ys$ congruent to 1 by simple lifting, and set $Z=bc'$. This solves the original equality over $\mathbb Z_q$. Label the embeddings so the chosen prime of $F$ is index zero. The split quadratic algebra allows the two coordinates $b/\beta^k,c'\beta^k$ to define $A_1\pm B_1s$, with $k$ here the inverse of the quadratic class number modulo $m$. Thus the reduced traces are $\zeta_m^i+\zeta_m^{-i}$ up to permutation. Each $2t_i/u_i$ is a square unit by splitting and lifting. In the zero position $b^m-(c')^m=2Ys$ and the complementary sum reduces to $m$, so $v_q(b-c')=a$. In every other position the difference reduces to $\zeta_m^i-\zeta_m^{-i}\ne0$. This gives the desired order $2a$ at the selected prime only.

## Matching the prescribed square part at every listed split prime

For the concrete auxiliary lists we can require substantially more if we allow the congruence of $q$ to change at certain tested primes. Fix one field, one allowed $u$ and any odd $a\ge3$ with $r\nmid a$. There are infinitely many $q$ with the following simultaneous properties for $U=Wq^2$ and $Y=W^{(a-1)/2}q^a$.

* The ramified digit equation holds with the outside contribution. At $q$ the preceding local construction works.
* At every listed $l$ there are local $V,Z$ and a trace direction with this **same prescribed $Y$**, the original equality over $\mathbb Z_l$ and the required square class. The $r$-th power condition on $H$ holds at every place above $l$, even before dropping the scalar column.
* We may impose $q\equiv1$ modulo any fixed integer coprime to the listed primes. The choices of $V,Z$ and direction remain local.

### Residue witnesses

Put $E=(a-1)/2$ and $e=E\bmod 2m$. For each listed $l$, the [Lean tables](../lean/QuarticLocal.lean) supply a bit $\epsilon_l\in\{0,1\}$, a direction $(A,B)$ and $V$ with
$$
 j=(e+2\epsilon_l(2e+1))\bmod 2m,\quad Y_0=W^j,\quad Z=A^2+WB^2,
 \qquad V^4+W Y_0^2=Z^m\pmod l.
$$
All three residues $V,Y_0,Z$ are units. For the ordered roots of $g$ put $t_i=L_i A+M_i B$ and $K_i=M_i A-WL_i B$. The checks include nonvanishing, the square witnesses $2t_i=u_i x_i^2$ and
$$
 \prod_i t_i=2V^2,\qquad
 \prod_i K_i=2(-W)^{(m+1)/2}Y_0,\qquad
 K_i^2+W t_i^2=4WZ .
$$
Indeed, in the notation of the [two families of forms](QuarticProjectionBounds.md#two-families-of-simple-zeros), the two products are $b^m+(c')^m$ and $s^m(b^m-(c')^m)$. Thus the prescribed coefficient of $s$ in $b^m$ is checked with its sign.

There are 43 tables and 518 witnesses. Only four rows use $\epsilon_l=1$, at $(m,W,l)=(5,31,311)$ for $e=4,9$ and $(7,95,4789)$ for $e=0,7$ in class index zero. The bits record successful choices. No uniqueness or necessity of the changes is claimed.

### Adjusting the norm without changing the characters

Use the specific splitting field $L$ in the outside-prime construction. Now $d=[L:F]$ divides a power of two times $m-1$, so $m\nmid d$. Choose $k_0$ with $rdk_0\equiv1\bmod m$. By CRT choose an integral $\theta$ of $F$ with norm congruent to $W^{k_0}$ at each changed $l$ and residue 1 at every other rational prime power of the enlarged modulus. For a changed prime take one component $W^{k_0}$ and all other components 1, possible by complete splitting. Use only the first power of each listed prime in this modulus.

Replace $y$ in the ray construction by $y\theta^{2r}$. The square keeps positivity, and the $r$-th power leaves all tested characters unchanged. The lift now gives
$$
 q\equiv (N\theta)^{2rd}\pmod M,\qquad
 q\in W^{2\epsilon_l}(\mathbb F_l^\times)^{2m}\pmod l.
$$
Consequently $Y/Y_0$ is a $2m$-th power modulo $l$, since $E+2\epsilon_l a\equiv j\bmod 2m$. If this ratio is $h^{2m}$, scale $(A,B)$ by $h^2$, $Z$ by $h^4$ and $V$ by $h^m$. This preserves the square tests and changes every $H_i$ by the same factor $h^4$, leaving its projected logs unchanged. To lift to $\mathbb Z_l$, lift the direction first and compute the coefficient of $s$ in $b^m=\lambda^{k}(A+sB)^m$, where $k$ is the inverse class-number exponent. This coefficient belongs to $\mathbb Z_l$ even when the quadratic field is inert at $l$. Its ratio with the desired $Y$ is 1 modulo $l$. A further common scaling congruent to 1 obtains the exact coefficient by simple $m$-th root lifting. The nonzero square residues of the real part and the trace ratios lift as well.

### Restoring the scalar column

Fix the denominator
$$
       B_* = C \prod_{p\mid W}\Pi_p^a\cdot\pi^{2a},
$$
using the simple prime above each $p\mid W$, no unit exponents and no $m$ correction. This has precisely the prescribed orders outside the units. In the target of the realisation theorem take the rows from $C\prod_{p\mid W}\Pi_p^a$ and the projected vectors of the displayed witnesses. They are determined before choosing $q$. At each $l$, the logs of $H_i/(B_*)_i$ then agree modulo $r$. Their sum is zero since the products in numerator and denominator are $4WY^2$ and $\pm4W^a q^{2a}$, with sign invisible for odd $r$. As $r\nmid m$, every log is zero. Unit $r$-th powers lift at $l\ne r$. This proves the stronger matching assertion.

## Scope and verification

These local solutions do not supply a single rational direction or a common pair $V,Z$. At $r$ only the digit equation is imposed. The $r$-th power condition on conjugates of $\pi$ at $q$ itself is also outside the test. Neither statement constructs a Beal solution.

Run `lake build QuarticRay QuarticMatrices QuarticLocal` and `uv run scripts/verify_quartic_local.py`. The [Lean ray file](../lean/QuarticRay.lean) proves the norm identity, digit section, simultaneous character calculation with CRT, norm adjustment, scaling and scalar recovery. In the simultaneous theorem take the ideals $p^{v_p(M)}\mathcal O_F$ at rational primes of the modulus and use trivial groups at extra primes. The invisible multiplier in the lift is the norm power, with an inverse $r$-th power in the adjusted case. The prime-lifting hypothesis uses the written class field argument. The field identifications, splitting construction and local lifting remain written. The [generator](../scripts/verify_quartic_local.py) recomputes the forms from the certified fields, checks all roots and compares the complete table text. Lean checks the residue equalities on those explicit inputs by kernel reduction.
