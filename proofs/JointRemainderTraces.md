# Two projective traces on a single remainder

[Question](../research/results/remainders.md#simultaneous-traces-for-one-controlled-remainder) · [Necessary comparisons](../research/results/remainders.md#exact-joint-projective-traces-at-one-controlled-remainder) · [Surviving pairs](../research/results/remainders.md#boundary-comparisons-for-the-two-companions)

**Decision.** Along a hypothetical sequence with the stated bounded remainder, two fixed weight-two newforms must pass simultaneous exact projective trace tests at every fixed common good prime. **These tests cannot exclude every pair.** In each degree a pair comes from a single boundary value of the parameters. Any finite set of the tests also admits primitive positive integer specializations with one genuine higher power and both other powers locally. The two missing global powers are essential to the distinction.

## Which comparisons an equality gives

Start with any primitive positive $X+Y=H$ in three nonunit powers with independent reduced labels (4 or an odd prime). Set $D=\operatorname{sf}(XYH)$ modulo squares and
$$
 P_j(W)=\max\big(\{1\}\cup\{\ell\text{ prime}:j\nmid v_\ell(W)\}\big).
$$
Add the hypotheses of one fixed integer $L\ge5$ covering all primes of $D$, one term $I$ with $\min(P_3(I),P_4(I))\le L$, and a sequence with $H\to\infty$. The choice of $I$ can vary. Use $d=4$ if $P_4(I)\le L$ and $d=6$ otherwise. The latter uses even depths above $L$ as well as the cube condition.

By [one-remainder finiteness](OneRemainder.md#when-a-companion-supplies-a-bound), after discarding finitely many heights and passing to a subsequence we may fix the ordering, the degree and one [pair of forms](OneRemainder.md#a-finite-list-of-pairs-of-binary-forms). Write
$$
 I=Cz^d,\qquad U=A x^2,\quad V=B y^2,\quad
 x=F_1(M,N),\quad y=F_2(M,N),\quad z=|R(M,N)|.
$$
Here $U$ is odd, $C$ is $d$th-power-free through $L$, and $AB$ divides 2 in degree four and 6 in degree six. The least actual labels $r,s$ on $U,V$ are odd primes tending to infinity. Repetitions are allowed. Each fixed odd prime in degree four, and each fixed prime above three in degree six, eventually misses **both** $U,V$. This statement holds one finite set at a time. The true roots still impose [all three conditions (3)](OneRemainder.md#what-must-escape-together) at the same coprime $(M,N)$.

Take $T=U,V$ in turn with label $p=r,s$, and let $J=bw^2$ be the other companion ($b=B,A$ and $w=y,x$, respectively). We always use $I$ first.

* For $d=6$, write $C=a c^3$ with $a$ cube-free and take $h=c z^2$ for $T=H$, $h=-c z^2$ otherwise. Then $a h^3+bw^2=\pm T$. The rational mixed curve is
  $$
          Y_0^2=X_0^3+3abh X_0+2ab^2w.
  $$
  Changing the sign of $w$ twists by $-1$. Use the [multiplicative choice](MedianTarget.md#the-mixed-curve-at-2) for an even target.
* For $d=4$, write $I+\epsilon J=\pm T$, where $\epsilon=1$ for $T=H$ and $-1$ otherwise. Put
  $$
   \omega^2=-\epsilon Cb,\quad K=\mathbb Q(\omega),\quad u=Cz,\quad
   h_\pm=u^2\pm Cw\omega,\qquad
   E:\ Y_0^2=X_0^3+4uX_0^2+2h_+X_0 .
  $$
  Indeed if $w=k v^2$ then the fourth-power coefficient on $J$ is $bk^2$ for $k$ squarefree, and the accompanying root of the radicand is $k\omega$. This absorbs its moving factors exactly. In particular $h_+h_-=C^3(I+\epsilon J)$. Changing $z$ to $-z$ twists by $-1$. Changing $w$ or $\omega$ to its negative exchanges the factors and gives the degree-two quotient up to the $-2$ twist. This works also for $K=\mathbb Q$.

In both degrees all needed level bounds precede any trace comparison. No bounded divisor of $T$ is assumed. For $p>F(L)$ use the constants in [MedianTarget](MedianTarget.md#the-even-target) and [the one-coefficient quartic argument](QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes).

* For the mixed curve, Mazur and complex conjugation give absolute irreducibility. The rational modularity and [weight-two lowering proof](MixedOddTarget.md#weight-level-and-trace) applies since $p\nmid6ab$. At primes $\ell\ge5$ of $T$ the minimal multiplicative depth is $v_\ell(T)$, divisible by $p$. This includes $p$ itself if present. Otherwise there is good reduction at $p$. The level divides $2^8 3^5\prod_{5\le\ell\le L}\ell^2$ over primes, with trivial character.
* In degree four use the [rational action (5)–(7)](OddQuarticExponents.md#extending-the-action-to-the-rationals). Its scalar cochain is chosen unramified off $2\operatorname{sf}(IJ)$, with the [dyadic adjustment](MedianTarget.md#one-rational-comparison-at-a-time) for an even target. At odd primes of $T$ the multiplicative depths are $v_\ell(T)$ or $2v_\ell(T)$. At $p$ there is good reduction or the finite-flat unit Tate class over an unramified extension, even if $p$ occurs in $w$. The inertia, torsion and [absolute irreducibility proof](OddQuarticExponents.md#effective-absolute-irreducibility) and strong Serre modularity give weight two and level dividing [$N_L$ in (1)](OddQuarticExponents.md#exponents-on-both-odd-terms-from-the-fourth-power-free-part), allowing the determinant character. The potentially unbounded primes of depth two modulo four on $J$ give good reduction in this second position.

Thus each target has a finite list of newforms, counting embeddings. Pass to one fixed ordered pair $(g_U,g_V)$ by the pigeonhole principle. The coefficient primes over $r,s$ can still move.

## Common good primes

For the indicated normalizations the fixed primes at which both forms are unramified and the curves give simultaneous good reductions on the tail are exactly
$$
 \ell\nmid6a\quad(d=6), \qquad \ell\nmid2C\quad(d=4).
 \tag{1}
$$
The tail may depend on $\ell$. In particular a prime of $I$ can be good. Even $\ell\mid C$ at depth three in $C$ is allowed in degree six if $\ell\ge5$. The mixed discriminant is $-1728 a^2 b^3(\pm T)$, and the quartic discriminant is $2^9 h_+^2 h_-$. The escape of target primes and the fixed supports of $A,B$ give goodness throughout (1).

Here are the exclusions at the other primes.

* For the mixed model the primes $\ell\ge5$ of $a$ have discriminant depth 2 or 4. At 2 and 3 off the target the respective depths are in $\{6,8,9,10\}$ and $\{3,5,6,7\}$. These are minimal, additive and potentially good by the invariants. Their nontrivial finite inertia remains nontrivial modulo $p$ since the principal congruence kernel in $\mathrm{GL}_2(\mathbb Z_p)$ is torsion-free for odd $p$ (use the matrix logarithm). At 2 or 3 on the target the negative $j$-depth is respectively $6-v_2(T)$ or $3-v_3(T)$, indivisible by $p$. Projective inertia survives there by the [Tate calculation](MedianTarget.md#one-rational-comparison-at-a-time).
* At an odd $\ell\mid C$ in degree four, set $m=v_\ell(C)$. In the local field of $\omega$ with integral valuation let $e$ be the ramification index, equal to 2 for odd $m$ and 1 for $m=2$. Then $v(h_\pm)=3em/2=3$ or $9$ since $b,w$ are units. Write this odd value as $j$. Over the maximal unramified extension adjoin $\pi$ with $\pi^4$ a uniformizer and scale $X_0,Y_0$ by $\pi^{2j},\pi^{3j}$. The quadratic coefficient now has positive valuation ($4em-2j>0$ suffices), the linear coefficient and discriminant are units. A tame generator acts on the good reduction with square negation, by [the depth-two argument](QuarticInertia.md#inertia-at-an-odd-coefficient-prime). Its determinant on $p$-torsion is one, so it is nonscalar. This includes 3.
* In degree four with $I$ odd the even target retains 2 by [the dyadic poles](MedianTarget.md#the-quartic-curve-at-2). With $I$ even, $U,V$ are odd squares and $I$ is their difference. The two radicands are $C,-C$. At least one quadratic character ramifies at 2 since their product cuts out $\mathbb Q_2(i)$. With $m=v_2(C)$ and $v(2)=1$ one has $v(h_\pm)=3m/2$, $v(c_4)=5+3m/2$ and $v(\Delta)=9+9m/2$, using $v_2(I)>0$. Thus $v(j(E))=6$ and the curve has potentially good reduction.

  For this ramified character take an inertia element interchanging the two roots. Pass to a finite Galois extension with good reduction and the quotient map defined. On the special fibre the inertia element identifies the source with its conjugate by the identity on reduced coordinates in the conjugate model. Composing with the quotient identification gives an endomorphism of degree two, up to the discarded matrix scalar. Indeed the isogeny extends on good models and has the same degree on reduction by its determinant on every odd Tate module. Its trace $t$ is integral with $t^2\le8$ by nonnegativity of $\deg(m'-n'\alpha)$ for all integers $m',n'$ and this endomorphism $\alpha$. Scalar action on $p$-torsion would give $p\mid t^2-8$, impossible for $p>8$. Thus 2 cannot be good for both forms, even after scalar twists.

For these arguments see [good reduction, torsion and the inertia criterion, §§3.20.3–6](https://math.mit.edu/~setia/7370sp20.pdf#page=61), [extension on abelian schemes, Propositions 22–23](https://www.math.columbia.edu/~chaoli/docs/AbelianVarieties.html) applied to the product, and [trace and determinant, Theorem 6.20](https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/0299e2fef94d866b78e3c3fcd036fb40_MIT18_783S21_notes6.pdf#page=8). The determinant identity also follows from the Weil pairing.

## From residual congruences to exact traces

For a form $g$ of character $\psi$ write
$$
 b_\ell(g)=\frac{a_\ell(g)^2}{\psi(\ell)}.
$$
The projective trace invariant (trace squared divided by determinant) at arithmetic Frobenius is $b_\ell(g)/\ell$. All matrix scalars cancel, including the quartic splitting cochain. At (1), write $t_Q$ for $Q+1$ minus the point count of the indicated reduction over $\mathbb F_Q$. Define
$$
 B_\ell(T)=
 \begin{cases}
    t_\ell^2 & \text{mixed, or quartic with }\omega\in\mathbb F_\ell,\\
    2\ell-\big(\frac{-2}{\ell}\big)t_{\ell^2}
            & \text{quartic with }\omega\notin\mathbb F_\ell .
 \end{cases}                                                        \tag{2}
$$
In the split case use either reduction. The rational degree-two quotient over $\mathbb F_\ell$ takes one to the $-2$ twist of the other, so their traces agree up to sign. This includes the rational field. At an inert prime the curves are conjugate over the quadratic residue field and have the same point count there.

For the inert formula let $F_\ell:E\to E^{(\ell)}$ denote the Frobenius isogeny of the reduced curve and let $\mu:E^{(\ell)}\to E$ be the quotient followed by division of coordinates by $\iota^2,\iota^3$, with $\iota^2=-2$. Up to scalars the matrix on torsion is induced by $D_\ell=\mu F_\ell$ of degree $2\ell$. The [composition law (5)](OddQuarticExponents.md#extending-the-action-to-the-rationals) gives
$$
 D_\ell^2=[-2\big(\tfrac{-2}{\ell}\big)]F_{\ell^2}.
$$
Indeed conjugating the identifying isomorphism changes $\iota$ by precisely that Legendre sign. Thus
$$
   \operatorname{tr}(D_\ell)^2
       =4\ell-2\big(\tfrac{-2}{\ell}\big)t_{\ell^2}=2B_\ell(T).
$$
This computes the rational projective invariant even at an inert place. Merely squaring a Frobenius matrix would leave an ambiguity between the two possible values.

For each fixed common good $\ell$ on the tail, reduction at a coefficient prime above the corresponding $p$ gives
$$
                   b_\ell(g_T)\equiv B_\ell(T).
$$
Here $p\ne\ell$. The right side is an integer in $[0,4\ell]$ by Hasse, and the left side is an algebraic integer with all conjugates of absolute value at most $4\ell$ by the [weight-two bound](OddQuarticExponents.md#a-nonzero-trace-difference-at-the-target-divisor). For a form of level $n$, the degree of the left side is at most $\dim S_2(\Gamma_1(n))\le1+n^4$, by simultaneous conjugacy of the Hecke and diamond eigenvalues. Consequently a nonzero difference forces
$$
                      p\le (8\ell)^{1+n^4}.                         \tag{3}
$$
As $r,s\to\infty$ both congruences become equalities for all sufficiently late terms at each fixed $\ell$. In particular both $b_\ell$ are integers there. Take the maximum of the cutoffs for any finite test set. The same parameters $(M,N)$ work at **both targets and every prime in that set**. This argument gives no uniform tail working for all primes at once.

## A pair that survives in each degree

In the rational factor case with $U=H=I+V$ use these two templates at $D=2$.
$$
 \begin{array}{c|c|c|c}
 d&C&x&y\\\hline
 4&8&M^4+2N^4&M^4-2N^4\\
 6&2592&M^6+648N^6&M^6-648N^6
 \end{array}
 \qquad z=MN,\qquad U=x^2,\quad V=y^2,\quad I=Cz^d.               \tag{4}
$$
In both, take the common residue $(M,N)=(1,0)$. Then $I=0$ and $x=y=1$ in the residue field. **The two target discriminants stay nonzero at every prime in (1).** The power on $I$ allows these residues at any prescribed finite set, as proved below.

Use the very same boundary values over characteristic zero to construct reference forms.

* In degree six $a=12,c=6$. The two signed inputs are $6z^2,-6z^2$. Both curves at the boundary are $Y_0^2=X_0^3+24$. This rational curve has discriminant depths 10 and 5 at 2 and 3, so it is bad at both, good everywhere else, and modular by the [rational modularity input](MixedOddTarget.md#weight-level-and-trace). Use its newform twice. Its conductor divides $2^8 3^5$, and at each bad prime the finite inertia acts faithfully after reduction for large $p$ as above.
* In degree four the boundary curves, in target order $U,V$, are
  $$
       Y_0^2=X_0^3+16\sqrt{-8}\,X_0,\qquad
       Y_0^2=X_0^3+16\sqrt{8}\,X_0.                                \tag{5}
  $$
  They have $j=1728$ and good reduction at all odd places. They retain the marked quotient and the action (5)–(7) of the quartic proof, since the identity $h_+h_-=C^3(\pm1)$ requires no nonzero $z$ here. Both quadratic fields ramify at 2, so the degree-two inertia argument applies to each. Fix one allowed cochain for each field, unramified off 2.

  To see that these give genuine comparison forms over $\mathbb Q$, take an arbitrary prime $p>F(L)$. The odd determinant, absolute irreducibility, conductor and weight arguments cited above apply unchanged. Specifically, at $p$ there is good reduction over unramified fields, at 2 the same semistability bound via 3-torsion, and elsewhere no ramification. The torsion argument in absolute irreducibility needs neither a multiplicative prime nor a non-CM hypothesis. The proof does **not** apply the final removed-prime inequality, for there is no target prime at the boundary. Strong Serre modularity gives two weight-two forms at levels dividing the 2-part of $N_L$. As $p$ ranges over primes a fixed pair occurs on an infinite set of characteristics. Formula (3) now gives exact equality with the traces of (5) at **every odd prime**, since the boundary reductions are fixed. This constructs a pair without an assumption that either quadratic curve descends to a rational elliptic curve.

In each degree there is therefore a fixed pair with exact invariant (2) at every common good prime on (4) at the same boundary. Its two entries need not be equal. For example the scaled traces $b_5$ are $2,18$ in degree four. Bad-prime levels here are allowed by the comparison, and there is also a local realization with nonzero $I$.

## Integer specializations at arbitrary finite sets

Choose three distinct primes $f,r,s>F(L)$, with $r,s$ from the infinite set just obtained in degree four. They stand for the controlled label and the two local companion labels. Take any finite set of test primes and enlarge it through a cutoff $T\ge L$ covering them. Thus even the test set may depend on the labels. Conversely for any prescribed cutoff one can choose the labels larger than $F(T)$. Put $n=df$. Choose positive $h$ and nonnegative $j$ as follows.

* In degree four take $h\in\{1,3\}$ with $hf\equiv3\bmod4$, and $j=0$.
* In degree six take $h\in\{1,5\}$ with $hf\equiv5\bmod6$, and $j\in\{2,4\}$ with $jf\equiv4\bmod6$.

These choices exist because $f$ is prime to $d$. Put $\kappa=2^{hf-2}3^{jf}$. Choose a positive integer $u$ divisible to arbitrarily high precision at every prime through $T$ and at $f,r,s$. Require exact depth one at one further prime $P>T$ outside these labels. Put
$$
 M=v^f,\qquad N=\left(2^{hf}3^{jf}/C\right)^{1/d}u^f,\qquad v\equiv1\bmod u.
$$
These parameters are coprime integers. For $v$ sufficiently large the two roots and the controlled term in (4) are
$$
 x=v^n+\kappa u^n,\qquad y=v^n-\kappa u^n>1,\qquad
 I=(2^h3^j(uv)^d)^f.
$$
The two halves $v^n,\kappa u^n$ are coprime of opposite parity, so the addition is primitive. We have $D=2$ since $h$ is odd and $j$ even. The maximal exponent of $I$ is $f$ by the gcd of the depths at $2,P$. At $P$ its depth $df$ also ensures that it fails the other remainder condition above $T$. The dyadic and 3-adic residues give exactly the $C$ in (4). The even half $\kappa u^n$ and its double have maximal exponents one and two respectively. For the first take the gcd of the depths at $2,3,P$ (omit 3 in degree four). It is $\gcd(hf-2,jf,df)=1$ and for the second replace $hf-2$ by $hf-1$ to get 2. Thus the [known descent using those two numbers](TwiceSquareHalfPowers.md#exact-criterion-for-descent-on-the-halves) has no higher power here.

At every prescribed prime, $(M,N)$ can be made arbitrarily close to $(1,0)$ and both odd roots arbitrarily close to 1. Thus $U,V$ have local $r$th and $s$th roots there, including at the characteristics by Hensel's inequality at 1. Both comparisons give the exact good reductions used above. In particular imposing $I\ne0$ as an integer or a local number cannot delete this residue. Excluding $z=0$ **modulo** each test prime would add an unsupported restriction on the prime divisors of $I$.

For precision the same construction allows the local residual comparisons at the bad primes. For fixed $r,s$, work over a finite Galois extension of the local field containing the quadratic data, the isogenies and the corresponding boundary torsion. In characteristic zero the torsion points are simple solutions of the multiplication equations in smooth coordinates, including the chart at infinity. Hensel lifting gives unique nearby points over that extension for all sufficiently close coefficients. These exhaust the torsion by its order. Addition, Galois permutations and the marked isogeny maps agree under the labelling by proximity, by continuity and separation of the finitely many points. At the identity use the identity section, and no nonidentity odd torsion point is in the order-two kernel. Use this argument also for the conjugate curves and the same scalar cochains. It gives the same local residual modules, hence the same conductor exponents there. One can include $r,s$ among these finitely many places as well. The required precision may depend on the labels. This makes no assertion of a global residual isomorphism for the positive specializations.

Finally force maximal exponent **two** on both companions, so the scope is explicit. As in [the earlier CRT construction](OneRemainder.md#a-control-for-missing-target-primes), $u^n/\kappa$ is an even integer divisible by every tested prime if the depths are large enough. Take distinct primes $Q_\pm$ dividing $u^n/\kappa\pm1$, respectively. They miss $u,n$ and all tested primes. The equations $v^n\pm\kappa u^n=0$ have respective simple roots $v=u^2$ modulo $Q_\pm$. Impose lifts avoiding the unique zero modulo $Q_\pm^2$ and $v\equiv1\bmod u$ by CRT. Arbitrarily large choices remain. Now $Q_+$ on $U$ and $Q_-$ on $V$ have depth exactly two. In particular both companion remainders exceed $T$.

This refutes universal elimination by the simultaneous good-prime tests, including their interpretation as any finite collection of local conditions of the stated type. It supplies no three-power example. A genuine sequence must still realize the two varying global companion powers and their global modular comparisons. Finiteness with one controlled term, unrestricted growth of $D$ and exclusion of isolated heights remain open.

## Checks

* `lake env lean lean/JointRemainderTraces.lean` verifies [six algebraic lemmas](../lean/JointRemainderTraces.lean) on the absorbed square, cubic signs, scalar cancellation, inert trace identity, degree-two obstruction and shared parameter identity. The Galois, modular and specialization arguments are written proofs.
* `python3 -B scripts/verify_joint_remainder_traces.py` checks [the two templates](../scripts/verify_joint_remainder_traces.py) on $\mathbb P^1(\mathbb F_\ell)$ at $\ell=3,5,7,17$ for the quartic and $5,7,17$ for the mixed model, requiring $xy\ne0$. These normalized representatives suffice for the projective values. Scaling the parameters by a unit multiplies the quadratic $z$ by its square and the roots by its $d$th power, inducing isomorphic models. There are 32 quartic parameter pairs (44 split, 20 inert reductions) and 28 mixed pairs. The script tests both quotient signs in the split case and the two mixed twists.
* Independently at inert primes it counts fixed points of $D_\ell$ for both choices of $\iota$. Write $S(X)=X^3+A'X^2+B_+X$ with $A'=4u,B_\pm=2h_\pm$. Affine fixed points have nonzero abscissa and satisfy $P=X^{2\ell}+(A'+2X)X^\ell+B_-=0$. Its derivative is $2X^\ell$, so the gcd with $S$ counts the points with ordinate zero. For the others the second polynomial is $S^{(\ell-1)/2}(X^{2\ell}-B_-)-\iota^3X^{2\ell}$. Each common root with $P$ gives two points. Include infinity. Since $1-D_\ell$ has differential one it is separable, and the count equals $1+2\ell-\operatorname{tr}(D_\ell)$. The square of that trace agrees with twice (2) computed by a separate point count over $\mathbb F_{\ell^2}$. No exponent or level search enters these checks.
