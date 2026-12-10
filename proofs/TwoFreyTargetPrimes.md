# Two Frey curves at a prime of the target

Write a primitive signed equality as
$$
 A+B=W=Z^p,\qquad A=ax^3,\quad B=by^3,\quad Z>1,\quad \gcd(ax,by)=1.
$$
Here $a,b$ are coprime positive cube-free integers, $xy\ne0$, and $p\ge5$ is prime. A Beal equality supplies $|A|=U^r,\ |B|=V^s$ for its original labels $r,s$, independently 4 or an odd prime. Designating a summand moves the other summand across the equality. Its sign goes into its cube coordinate even when its original label is 4. No minimal-height hypothesis is needed.

**Theorem.** Put $D=\operatorname{rad}(6ab)$. If $(a,b)\ne(1,1)$ and $p\mid Z$, then
$$
 p\ \le\ \max\{163,\exp(c_{\rm BD}D^2\log D)\}
$$
with the effectively computable absolute constant of Bennett–Dahmen, (41) and Theorem 8.4. This includes $Z=p^j$ for every $j\ge1$ and allows arbitrary additional primes and multiplicities. The local exclusion behind the bound holds at every $p\ge7$ for every permitted specialization. It uses the primitive cubic and the target power alone. For fixed $a,b$ there are finitely many primitive heights on this branch by Darmon–Granville, since $2/3+1/p<1$. This last input gives no effective height cutoff. [Bennett–Dahmen, pp. 195–199](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=25) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

## Two-torsion on every permitted reference

Write $F(X,Y)=aX^3+bY^3$, $S=\{q:q\mid6ab\}$, and use the cubic covariant
$$
 J_{x,y}:\quad v^2=u^3+3abxyu+ab(ax^3-by^3).
$$
This is Bennett–Dahmen's twist $t_0=3$ after a rational change of variables. Its discriminant is $-432(ab)^2W^2$. At $q\notin S$ it has multiplicative reduction when $q\mid W$ and good reduction otherwise. Coprimality and cube-freeness give $a/b\notin\mathbb Q^{\times3}$ for $(a,b)\ne(1,1)$, so $F$ is irreducible. In their (35) take $u_0=1$. At index two the companion family equals the original one. Above the displayed bound Theorem 8.4 therefore supplies integers $x_1,y_1$, a nonzero $S$-unit $F(x_1,y_1)$, and a global isomorphism
$$
 J_{x,y}[p]\simeq J_*[p],\qquad J_*=J_{x_1,y_1},\qquad
 N(J_*)=\prod_{q\in S}q^{v_q(N(J_{x,y}))}.
$$
Both curves take the same twist. Choosing $t'\in\{\pm1,\pm3\}$ twists these models by $3t'$. The comparison conductor divides $2^8 3^5\prod_{\ell\mid ab,\ \ell\ge5}\ell^2$. Above 163 the actual module is irreducible. Any invariant geometric line would be one of the two rational eigenspaces of complex conjugation, so it is absolutely irreducible. A global residual comparison gives an isomorphism on the actual modules (by scalar extension for the intertwining space), which can then be restricted to a decomposition group. The specialization conclusion uses the full Theorem 8.4, beyond its Proposition 8.3 on coefficient fields. [Bennett–Dahmen, Theorem 8.4 and Corollary 8.5](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=27) · [Model and twist](FixedCompanionCubes.md#the-actual-comparison)

Let $q\ge5$ actually divide $Z$. Then $q\nmid abxy$. The residue $-ax/y$ is a cube root of $a^2b$ modulo $q$ and lifts to a root $\theta\in\mathbb Q_q$ by Hensel. For **every** reference parameter above, its 2-division polynomial has root
$$
 \rho=-\theta x_1+(ab/\theta)y_1.
$$
Indeed the two summands of $\rho$ have product $-abx_1y_1$ and sum of cubes $-ab(ax_1^3-by_1^3)$. Taking all three $\theta$ gives the full root polynomial, by multiplying the three linear factors. Its discriminant is $-27(ab)^2F(x_1,y_1)^2$, a $q$-unit. Hence the reduction of $J_*$ has at least one nonzero rational point of order two. It has all three if $q\equiv1\bmod3$, and exactly one if $q\equiv2\bmod3$, since Frobenius then interchanges the other two roots. The same holds after an unramified quadratic twist. The reference need not have rational 2-torsion over $\mathbb Q$.

**Take $q=p\ge7$.** The actual $J_{x,y}$ has multiplicative reduction and $J_*$ has good reduction at $p$. Twist both locally by the unramified splitting character of $J_{x,y}$. The split Tate curve has a constant quotient $\mathbb Z/p$ on its generic $p$-torsion, from the exponent of a $p$-th root of its period. A local isomorphism would give this quotient on the generic $p$-torsion of the good twist of $J_*$. The latter extends to a finite flat group scheme over $\mathbb Z_p$. Raynaud extends the quotient map to the constant group scheme, with flat cokernel, since $1<p-1$. Its generic surjectivity therefore gives surjectivity on the special fibre. Over $\overline{\mathbb F}_p$ there are at most $p$ geometric $p$-torsion points of an elliptic curve. They must map bijectively onto the $p$ constant points, so all $p$ are rational over $\mathbb F_p$. Thus the good twist has order divisible by both $p$ and 2. Hasse gives
$$
 0<\#J_*^{\rm twist}(\mathbb F_p)\le p+1+2\sqrt p<2p\qquad(p\ge7).
$$
This proves the exclusion and the theorem. The argument uses a quotient of generic torsion at the bad prime, without assigning a good-fibre Frobenius trace there. For $p=5$ the Hasse interval admits $2p$. No integral-$j$ or non-CM hypothesis on the reference was used. [Tate, “Points of finite order”](https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf#page=18) · [Raynaud, Corollary 3.3.6](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=29)

## The two Tate parameters

Use the displayed $J=J_{x,y}$ and the signed classical curve $E:v^2=u(u-A)(u+B)$. For $q\mid Z$ set $m=v_q(W)=p\,v_q(Z)$, $t=W/A$, $G=A^2+AB+B^2$. Here $A,B$ are units and $v_q(t)=m$. Directly from the invariants,
$$
 j_E=\frac{256G^3}{A^2B^2W^2},\qquad j_J=\frac{6912AB}{W^2},\qquad
 \begin{aligned}
 -c_{6,E}&=64A^3(1+t)(1-2t)(1-t/2),\\
 -c_{6,J}&=1728abA(1-t/2).
 \end{aligned}
$$
Both $j$'s have poles since $m\ge5$. On the split Tate model $-c_6=1-504\sum_{j\ge1}\sigma_5(j)Q^j$ is a local square, including at 2. A quadratic twist multiplies $-c_6$ by the cube of its twist factor, and a change of scale multiplies it by a sixth power. Thus $-c_6$ gives the splitting square class. The factors involving $t$ above are squares, also at 2 where $v_2(t/2)\ge4$. The two splitting square classes at **all** $q\mid Z$ are respectively
$$
 A,\quad 3abA\qquad\text{in }\mathbb Q_q^\times/\mathbb Q_q^{\times2}.
$$
At $q\ge5$ both are unramified, with signs $\epsilon_E=(A/q)$ and $\epsilon_J=(3ab/q)\epsilon_E$. Exchanging the companions twists both displayed curves by $-1$. Permutations and negation in the classical dyadic normalization give a rational change of variables up to a twist by $\pm1$. Each extra twist multiplies its own splitting character by that character and leaves the Tate parameter unchanged. At 2 and 3 the square classes specify any ramified splitting character as well. [Tate uniformization](https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf) · [Classical normalization](JointFreyComparisons.md#the-two-lowered-levels)

Write $Q_E,Q_J\in\mathbb Q_q^\times$ for the periods of the split Tate twists. Inversion of $j(Q)=Q^{-1}+744+\cdots$ over $\mathbb Z$ gives $Q/j^{-1}\in1+j^{-1}\mathbb Z_q$. The exact expressions are
$$
 j_E^{-1}=\frac{W^2}{256A^2}\frac{(1-t)^2}{(1-t+t^2)^3},\qquad
 j_J^{-1}=-\frac{W^2}{6912A^2(1-t)}.
$$
Principal units are $p$-th powers if $q\ne p$. If $q=p$ the corrections lie in $1+p^2\mathbb Z_p=(1+p\mathbb Z_p)^p$, since $m\ge p$ and $v_p(j_i^{-1})=2m$. Removing the known $p$-th power $W^2$ gives the full classes
$$
 [Q_E]=[(16A)^{-2}],\qquad [Q_J]=[Q_E]\,[3]^{-3}
 \qquad\text{in }\mathbb Q_q^\times/\mathbb Q_q^{\times p}.                 \tag{1}
$$
The minus sign is a $p$-th power. At $q=p$ these unit classes are measured by $c\mapsto(c^{p-1}-1)/p\bmod p$, whose kernel on $\mathbb Z_p^\times$ consists of $p$-th powers. At 2 the period valuations are both $2m-8$ and at 3 they are $2m,2m-3$. In the cubic system at either small prime this gives order-$p$ projective inertia, since a splitting extension of degree at most two preserves indivisibility by $p$. Thus a reference with integral $j$ at that place is excluded for $p>163$ by the finite inertia of potentially good reduction. [Small-prime comparison](FixedCompanionCubes.md#unit-coefficients-and-the-finiteness-gap)

At $q\ge5$, $q\ne p$, both residual representations are unramified. After twisting each by its splitting character, it is the extension of $1$ by $\chi_p$ with Kummer class (1). If $q\not\equiv1\bmod p$ the two unit classes vanish. If $q\equiv1\bmod p$, fix the same residue primitive $p$-th root $\bar\zeta$ and put $L_q(c)=\log_{\bar\zeta}(\bar c^{(q-1)/p})$ for a unit. In the Tate bases given by $\zeta_p,Q_i^{1/p}$, arithmetic Frobenius on each split twist has matrix $U(h_i)=\left(\begin{smallmatrix}1&h_i\\0&1\end{smallmatrix}\right)$, where
$$
 h_E=-2L_q(16A),\qquad h_J=h_E-3L_q(3).
$$
Indeed reducing the Frobenius ratio of a $p$-th root gives exactly this residue character. Untwisting restores the two signs. On a rational elliptic comparison, a scalar must match a scalar. When $h_i\ne0$, use a basis on the target with the same Weil pairing value as the Tate basis and its first vector on the unique eigenline, and write $h_*$ for the signed-twist entry there. An intertwiner with diagonal entries $u,v$ satisfies $u h_i=v h_*$. Hence $h_*/h_i$ has the determinant square class of this global isomorphism. Each curve has its own comparison map and multiplier. In particular, even a symplectic condition at several primes for $J_*$ does not give its multiplier to the separate classical target.

The reference therefore satisfies, at each such $q\ge5$, $q\ne p$ dividing $Z$,
$$
 d_q p\mid q+1-\epsilon_J a_q(J_*),\qquad
 d_q=\begin{cases}4&q\equiv1\bmod3,\\2&q\equiv2\bmod3.\end{cases}
$$
The reference has the stated 2-torsion and its signed twist has Frobenius eigenvalue 1 on $p$-torsion. If $q\equiv1\bmod p$ and $h_J=0$, then $d_qp^2$ divides this order. Hasse bounds it above by $(1+\sqrt q)^2$. These tests can reject a proposed reference at an actual divisor. Their upper bound grows with that divisor.

## What both original companion powers supply

Since $-B/A=1-t$ is a local $p$-th power at every $q\mid Z$, the equalities give $[U]^r=[A]=[V]^s$ in (1). When either label is $p$, the common class is trivial and (1) consists of two fixed numerical classes. For labels prime to $p$, both power maps on the Kummer quotient are automorphisms. A fourth-power label gives $\epsilon_E=(\operatorname{sgn}(A)/q)$ when $r=4$, or $\epsilon_E=(-\operatorname{sgn}(B)/q)$ when $s=4$, at odd $q$. A cube label requires its coefficient to be 1.

The labels also enter the classical comparison globally through $v_\ell(|A|)=r v_\ell(U)$ and $v_\ell(|B|)=s v_\ell(V)$. For the dyadically normalized classical twist the weight-two comparison has level
$$
 2^\sigma\!\!\prod_{\substack{\ell\ \mathrm{odd},\ \ell\mid AB\\p\nmid v_\ell(AB)}}\ell .
$$
With $t_2=v_2(|AB|W)\ge3$, one has $\sigma=3$ for $t_2=3$, $\sigma=0$ for $t_2\equiv4\bmod p$, and $\sigma=1$ otherwise. At $\ell=p$ the criterion uses finite flatness. At $q\ge5$, $q\ne p$ dividing $Z$, its good trace satisfies $a_q(g)\equiv\epsilon'_E(q+1)\pmod\lambda$ at its own coefficient prime, with normalized sign $\epsilon'_E$. Its coefficient field and its level can vary with the primes in $xy$. For a nonrational newform the residual comparison is over the coefficient residue field. The determinant square-class statement for two rational elliptic curves supplies no common $\mathbb F_p$ pairing multiplier for this form and $J_*$. [Dieulefait–Soto, Theorem 3.4 and Proposition B.1](https://arxiv.org/pdf/1811.05957#page=11) · [Derivation of the exact level](CubicTargetAtThree.md#an-effective-bound-from-the-retained-companion-primes)

**Local compatibility away from $p$.** Fix $a,b,r,s,p$ and an allowed $J_*$. Start with any coprime signed companions $A_0,B_0$ with these two cube-free parts and actual power labels, with at least one positive. Such starting values exist whenever a cube label has coefficient 1. At each coefficient prime choose a multiplicity divisible by the label with the required residue modulo 3. Set $R_1=\operatorname{lcm}(3,r), R_2=\operatorname{lcm}(3,s)$. Vary $A=A_0 M^{R_1}, B=B_0 N^{R_2}$ with positive integer multipliers.

Take primes splitting completely in the normal closure of the field generated by $J_*[p]$, $\mu_p$, the $p$-th roots of 2 and 3, $\sqrt{3ab}$, $\sqrt{-1},\sqrt3$, and the radicals $A_0^{-1/R_1},(-1/B_0)^{1/R_2}$. Chebotarev gives infinitely many outside $6A_0B_0pR_1R_2$. At any finite nonempty set of these primes $q$, the equations $A=1,\ B=q^p-1$ are soluble in unit multipliers over $\mathbb Z_q$ by Hensel. Impose the resulting residues modulo $q^{p+1}$. Then $A+B$ has valuation $p$ there and is a local $p$-th power, because its quotient by $q^p$ is $1\bmod q$. Both splitting signs are positive, both (1) are trivial, and all three residual actions $E[p],J[p],J_*[p]$ are trivial at each prescribed $q$. This permits any common choice of multiplier for the local matches with the same $J_*$. For earlier prescribed finite-precision conditions at disjoint places one can keep $M,N$ sufficiently close to 1.

At a further split prime $w$ impose $A=1,\ B=w-1\bmod w^2$ by the same unit lifting. CRT realizes these residues, taking each multiplier prime to the opposite coefficient and the second prime to the first multiplier. For opposite signs fix the negative term first and increase the positive one in its progression. Both companions can be nonunits with $A+B>1$. They are global powers; $v_w(A+B)=1$ precludes the third global power. This gives a local compatibility result at the chosen divisors of the same integer sum. It certifies neither a global representation isomorphism nor compatibility at every divisor of a true target. For the benchmark $b=512a-1$ one has $F(8,-1)=1$, and the reference root is $-8\theta-ab/\theta$. Thus the exclusion at $p\mid Z$ applies directly to $J_{8,-1}$. Away from $p$ the construction can preserve that control's earlier conditions. [Nonaxis control and its hypotheses](FixedCompanionCubes.md#a-nonaxis-rational-comparison)

For an integral-$j$ reference at 2 and 3, the open case at large $p$ has $\gcd(Z,6abp)=1$. One would still need the global equality to force an actual divisor of $Z$ failing a test for that same reference, incompatible multipliers on its actual support, or a global comparison independent of these local restrictions. The exponent bound on $p\mid Z$ also covers CM references and nonintegral $j$ at the small primes. The reducible form $(a,b)=(1,1)$, bounded labels, and a bound uniform in varying coefficients have their separate scopes. [Two-cube and fixed-exponent cases](FixedCompanionCubes.md#unit-coefficients-and-the-finiteness-gap)

**Verification.** The [symbolic replay](../scripts/verify_two_frey_target_primes.py), checked with SymPy 1.14.0, computes both sets of invariants, the inverse-$j$ and splitting identities, the resultant and discriminant of the reference root polynomial, the Frobenius intertwining formula and the Hasse inequality at $p\ge7$. The local-field, finite-flat, modular and CRT arguments are written proofs.
