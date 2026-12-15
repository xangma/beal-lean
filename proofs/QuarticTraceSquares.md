# The square relation in the quartic trace field

[Square classes](../research/results/quartic.md#square-classes-of-the-quartic-dickson-traces) · [Unramified extension](../research/results/quartic.md#unramified-squares-at-deep-even-targets) · [Local tests](../research/results/quartic.md#local-tests-for-a-square-dickson-trace) · [Checks](../scripts/verify_quartic_trace_squares.py)

## What the fourth power supplies

Keep the [missing quadratic root](QuarticTraceField.md#statement) in
$$
 V^4-\varepsilon N=z^m,\qquad N=U^a,\qquad z=\delta Z,
 \quad |\varepsilon|=|\delta|=1,
$$
where $V,U,Z>1$ are pairwise coprime, $m\ge5$ prime and $a$ a reduced exponent. Put $s^2=\varepsilon N$, $E=\mathbb Q(s)$, $f=V^2-s$, $f'=V^2+s$ and assume $A=f/f'$ is not an $m$th power in $E$. This covers [dimension three](QuadraticPhases.md#when-the-quadratic-root-is-missing). The preceding fourth-power theorem excludes square $N$. Write
$$
 x^m=A,\quad J=E(x),\quad J_0=J^{\iota},\quad
 \iota(s)=-s,\ \iota(x)=1/x,\quad L=J(\xi)
$$
with $\xi$ primitive of order $m$. Define $h=(m-1)/2$, $b=f/(zx)^h$, $c=z/b$. Then $b^2=zx$, $b^m=f$, $c^m=f'$, $x=b/c$ and $\iota$ exchanges $b,c$.

For indices modulo $m$ set $t_i=\xi^i b+\xi^{-i}c$ and $t=t_0$. The conjugates of $t$ are precisely these $m$ distinct integers of $L$. Indeed coincidences would give $x\in\mu_m$, and the cyclic group over $E(\xi)$ gives every shift since the degree there is $m$. Thus $J_0=\mathbb Q(t)$ has degree $m$. For the [Dickson polynomial](CompanionExponent.md#nontrivial-coefficient) $D_0=2$, $D_1=T$, $D_{j+1}=TD_j-zD_{j-1}$, we have
$$
 D_m(T,z)-2V^2=\prod_i(T-t_i),\qquad
 \prod_i 2t_i=(2^{h+1}V)^2.                                          \tag{1}
$$
In particular, in the earlier [trace estimate](QuarticTraceField.md#a-field-of-degree-m), the unit denoted there by $z$ is **exactly** $(t^2-4z)^{-m}$ in the present notation, since $P=c/(c-b)$. The norm square in (1) uses the fourth power. For an arbitrary square $B^2$ in its place the constant would instead be $2B$.

**Theorem.** In $L^\times/L^{\times2}$ the classes of the $2t_i$ have rank either zero or $m-1$. Rank zero is equivalent to $2t$ being a square already in $J_0$. In particular (1) gives the only independent relation whenever **any** of the following hold.
$$
             \varepsilon=-1,\qquad 8\nmid Z,\qquad m\mid V.            \tag{2}
$$
Thus the square condition cuts down the possible behavior, but does not force a second relation by this argument.

## From one nonsquare to the full rank

The field $L$ is normal over $\mathbb Q$, since each embedding permutes $\xi$ and sends $b$ to a multiple of $b$ or $c$ by a power of $\xi$. The action on indices consists of translations and affine multipliers. A generator $\tau$ over $E(\xi)$ can send $b$ to $\xi b$, and an automorphism $g$ sending $\xi$ to $\xi^u$ has multiplier $u$ or $-u$ according as it fixes or exchanges $s,-s$.

If $\varepsilon=+1$ every multiplier occurs. Indeed $E$ is real, so complex conjugation fixes it. For any $u$ lift the automorphism of $\mathbb Q(\xi)$ to $L$. If this lift exchanges $s,-s$, composing with complex conjugation gives the desired multiplier. The permutation space over $\mathbb F_2$ is a direct sum of constants and the sum-zero subspace since $m$ is odd. The latter is irreducible. Over an algebraic closure the shift has distinct eigenvalues and the multipliers permute its nonconstant eigenlines transitively. Since (1) kills constants, the rank is zero or $m-1$.

If $\varepsilon=-1$ then $z>0$, and $b,c$ are complex conjugates since $bc=z$ and $|b|=|c|$. All $t_i$ are real. Complex conjugation is central in $\operatorname{Gal}(L/\mathbb Q)$ since it fixes the entire list and its restriction on $E(\xi)$ commutes with all automorphisms. A square in $L$ made from a product of the $2t_i$ must have constant sign at all embeddings. Indeed conjugation acts by a fixed sign on its square root, hence by the same sign on every conjugate of that root. The negative entries form a nonempty proper consecutive block cyclically by the cosine formula for $t_i$. If a binary list gives a square, its dot product modulo two with every translate of this block is constant. Subtract consecutive translates. Entries separated by the block length agree, so all entries agree by primality of $m$. This proves rank $m-1$ in this case without a multiplier assumption.

If $y^2=2t$ in $L$, any automorphism $g$ fixing $t$ sends $y$ to $\pm y$. It normalizes $\langle\tau\rangle$ and therefore sends $\prod_i\tau^i y$ to that same sign times itself. But this product equals $\pm 2^{h+1}V$ by (1). Thus the sign is positive and $y\in J_0$. This proves the descent assertion.

## The prime m on V

For $m\mid V$ the polynomial $D_m(T,z)$ has linear coefficient $m(-z)^h$ and all other terms have degree at least three. Write $e=v_m(V)$. Substitute $T=m^{2e-1}Y$ in $D_m(T,z)-2V^2$ and divide by $m^{2e}$. Modulo $m$ only the linear term with unit coefficient and the nonzero constant remain. Simple lifting gives a root of odd valuation $2e-1$ in $\mathbb Q_m$. This embedding of $J_0$ excludes a square $2t$.

## The dyadic calculation

Use $v(2)=1$. If $Z$ is even, $E$ splits at two. Choose a place with $v(f)=1$ and $v(f')=m v_2(Z)-1$ as in [the quadratic test](QuadraticPhases.md#when-the-quadratic-root-is-missing). Thus $v(b)=1/m$. Locally $J$ is $\mathbb Q_2(b)$ of degree $m$ by Eisenstein, also the completion of $J_0$ since its local degree divides out at most two and the extension over $\mathbb Q_2$ has odd prime degree. Use integral order with uniformizer $b$. The element $2b$ is square there since
$$
 (2b)^m=2^{m+1}V^2\left(1-\frac{f'}{2V^2}\right)
$$
and the correction has $v(f'/(2V^2))\ge3$. Odd powers preserve square classes. Thus $2t$ is square locally exactly when $1+z/b^2$ is square.

* If $v_2(Z)=1$, the increment has odd order $m-2<2m$. A putative square root $1+y$ has increment $2y+y^2$, whose order below $2m$ must be even.
* If $v_2(Z)=2$, the increment has order $2m-2$, so $y=b^{m-1}u$ for a unit $u$. One would have
$$
                  u^2+(2/f)b u=z/f^2.
$$
Modulo $b^2$ the right side is one as an odd rational dyadic unit, while the left side is $1+b$ since the residue field is binary.
* If $8\mid Z$, the increment has valuation at least $3-2/m>2$ and simple square lifting in the form $v(F(1))>2v(F'(1))$ gives a square.

Now suppose $Z$ odd. Let $R$ be a finite unramified extension of $\mathbb Q_2$ containing $\xi$. Locally $L$ is contained in $R(s)$ after enlarging $R$ unramifiedly if necessary. Indeed $b,c$ are units and adjoining odd roots of units is unramified by separable reduction. Shift indices so $c/b$ reduces to one, possible since $f'/f$ reduces to one and multiplication by two permutes the indices. Write $r_i=\xi^i$. For $i\ne0$ the $t_i$ are units. Moreover
$$
 \frac cb\equiv
 \begin{cases}
  1 & N\text{ even},\\
 -1 & V\text{ even}
 \end{cases}
 \pmod{4}.
$$
For even $N$, $v(f'-f)=1+v_2(N)/2>2$, and for even $V$, $v(f'+f)=1+2v_2(V)>2$. In both cases raising the two units of equal reduction to $m$ preserves the valuation of the difference.

For $i,j\ne0$ the ratio $t_i/t_j$ thus differs from $u_i/u_j$ by a multiplier congruent to one modulo four, where $u_i=r_i+r_i^{-1}$ for even $N$ and $u_i=r_i-r_i^{-1}$ for even $V$. Such a multiplier becomes square after an unramified extension, by solving $y^2+y=(\text{multiplier}-1)/4$ and squaring $1+2y$. Work over the union of unramified extensions of $\mathbb Q_2$. Adjoining $s$ kills at most one nontrivial square class of the union, represented by $\varepsilon N$ if nonsquare there. This follows by squaring $a_0+a_1s$. When $v_2(N)$ is odd no unit class is killed.

Here is an elementary distinction of the $u_i$ even after arbitrary unramified enlargement. For a unit $u$ in an unramified field choose $d$ lifting the square root of its residue and put
$$
                 \partial(u)=\overline{(u-d^2)/(2d^2)}
$$
in the residue field, using a bar for reduction here. Changing $d$ by a multiple of two preserves this value, and multiplying lifts shows that $\partial$ is additive on products and zero on squares. Take $d=r_i^{1/2}+r_i^{-1/2}$ using roots in $\mu_m$. With $r=\bar r_i$ this gives
$$
 \partial(u_i)=
 \begin{cases}
  1/(r+r^{-1}) & N\text{ even},\\
  1/(1+r) & V\text{ even}.
 \end{cases}
$$
For even $V$ the $m-1$ distinct values cannot collapse into a single class on adjoining $s$. For odd $v_2(N)$ the $(m-1)/2$ different values in the first row also cannot collapse. Thus in either case some ratio is nonsquare. In the last case, $N$ even with even depth, $b$ is congruent modulo four to an unramified unit since $f\equiv V^2\bmod4$ and one can match its odd root in residue. Hence each $2t_i$, $i\ne0$, has the class of an unramified-field element of odd valuation after an unramified enlargement. Adjoining $s$ of integral valuation cannot kill any odd-valuation class since $v_2(\varepsilon N)$ is even. This completes (2).

## A class group consequence at deep even targets

Assume $8\mid Z$ and $m\nmid V$. Put
$$
          L^+=L(\sqrt{2t_i}:0\le i<m).
$$
Here the superscript denotes this particular extension. If $2t$ is nonsquare in $J_0$, then
$$
 \boxed{\operatorname{Gal}(L^+/L)\simeq(\mathbb Z/2)^{m-1},
 \quad 2^{m-1}\mid h_L.}                                                \tag{3}
$$
In fact the class group of $L$ **modulo the classes of all primes above $Z$** still surjects onto this elementary abelian group. For $\varepsilon=-1$ the nonsquare hypothesis is automatic. For $\varepsilon=+1$ the nonsquare case also requires an even class number of $J_0$, even after quotienting by classes above $Z$.

To see this, at any odd prime where $t_i$ has positive order, (1) forces the prime to lie over $V$. The quotient $D_m(t_i,z)/t_i$ is a unit there since its reduction is $m(-z)^h$. Thus the order of $t_i$ is even. Outside two, adjoining its square root is unramified by removing even powers of a uniformizer. At odd primes over $Z$ all $2t_i$ are squares locally, since $t_i^m\equiv2V^2$ there, so $(2t_i)^m$ reduces to a nonzero square. At two all are local squares by the deep case proved above. These local statements hold also in $J_0$ for $2t$.

The field $L$ has no real places. For $\varepsilon=+1$, choose $b,c$ real. The other $t_i$ are nonreal as $b\ne c$, while $t>0$ by $b^m+c^m=2V^2>0$. Hence the one real place of $J_0$ also splits in $J_0(\sqrt{2t})$. Now (3) follows by [Kummer theory](https://www.jmilne.org/math/CourseNotes/FT.pdf#page=75) and [unramified class field theory, §24.4](https://math.mit.edu/classes/18.785/2018fa/LectureNotes24.pdf#page=8), since primes splitting completely have trivial Artin symbol. Apply the same class field statement over $J_0$ for the final assertion. These are necessary conditions on varying fields, with no bound on their class numbers independent of the input.

## Local tests for the square alternative

Suppose $2t$ is square in $J_0$. By (2) this requires $\varepsilon=+1$, $8\mid Z$ and $m\nmid V$. For each pair in the following table **at least one** of the following holds.

* $q\mid Z$.
* $q\mid U$ with $v_q(U)$ even, and the additional sign condition (4) below holds.

| $q$ | Tested $m$ |
|---:|:---|
| 3 | 5, 29, 41, 53, 73, 97, 101, 149, 173, 193, 197 |
| 5 | 13, 31, 67, 71, 127, 181, 191 |
| 7 | 181, 193 |
| 11 | 61 |
| 13 | 17, 61, 157 |
| 17 | 13, 29, 71, 101 |
| 19 | 181 |
| 23 | 53 |
| 29 | 67, 181 |
| 31 | 37, 181 |
| 37 | 43, 67, 89, 137, 191, 199 |
| 41 | 109, 137, 191 |
| 43 | 37, 193 |
| 47 | 97 |

For example at $m=181$ this requires $5,7,19,29,31$ all to divide $UZ$. If $U$ is squarefree, their product divides $Z$. This is a condition on the square alternative only.

To verify the table, assume $q\nmid Z$. Reduce $D_m(T,z)-2V^2$ modulo $q$ with $z\ne0$. For a monic irreducible factor $g$ of degree $d$ with nonzero constant, the residue of twice its root has norm $(-2)^d g(0)$ to $\mathbb F_q$. A nonsquare norm means that the residue is nonsquare. If $g$ has multiplicity one, lifting gives an embedding into the unramified extension of degree $d$ of $\mathbb Q_q$ with $2t$ nonsquare. This is impossible under the hypothesis.

For the 46 pairs the [exact check](../scripts/verify_quartic_trace_squares.py) finds a factor with nonsquare norm in every model. It has multiplicity one whenever $V^4-z^m\not\equiv0\bmod q$, even allowing $V\equiv0$. Thus $q\mid N$ is necessary. The check uses $D_m(r^2T,r^4z)=r^{2m}D_m(T,z)$ for $r\in\mathbb F_q^\times$, so scaling permutes the possible $V^2$ and preserves root square classes. This reduces 12884 residue models to 1456. For each witness the script checks irreducibility by the finite-field Frobenius criterion and verifies the factorization by exact division.

When $q\mid N$, choose the indexing locally with $b\equiv c$ by a shift. Their common residue is $w=V^2/z^h$ in $\mathbb F_q^\times$, a square since $w^m=V^2$. The roots reduce to $w(\xi^i+\xi^{-i})$, with the simple root $2w$ and the remaining roots double, paired by $i,-i$. All the latter have degree $d$, the least positive integer with $q^d\equiv\pm1\bmod m$. This follows from the action on the pair of roots of $X^2-(\xi^i+\xi^{-i})X+1$. The nonsquare witness necessarily lies on a double root.

If $v_q(N)$ is odd, inertia interchanges $s,-s$, fixes $\xi$ and interchanges $b,c$ since they are the unique lifts of the prescribed residue for their respective $m$th powers. Thus inertia interchanges the two lifts of the double root. The local degree of either lift is at most $2d$ by Hensel factorization of the coprime primary factors, and its residue degree is divisible by $d$. With ramification index at least two the residue degree must be exactly $d$, again impossible. Hence $v_q(N)$ is even and so is $v_q(U)$ since $a$ is odd.

In this case the local extension is unramified. Write $\chi_q$ for the Legendre symbol of $N/q^{v_q(N)}$ modulo $q$. Frobenius acts on indices by $i\mapsto\chi_q q i$, since it fixes or exchanges $b,c$ according as it fixes or exchanges $s,-s$. To avoid residue degree $d$ at the nonsquare witness, its $d$th power must interchange the two indices. Consequently
$$
                         (\chi_q q)^d\equiv-1\bmod m.                 \tag{4}
$$
The table imposes no bound on $V$ or $Z$. It gives no contradiction when all the listed primes divide $Z$. The class group condition likewise leaves open the size of the smallest nontrivial generator in the [height estimate](QuarticTraceField.md#statement).
