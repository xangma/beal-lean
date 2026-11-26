# Rational points on the joint cover at 19

Let $K=\mathbb Q(\sqrt5)$. Choose one coefficient prime above 19 for each Frey representation. Write $X_+,X_-$ for the two genus-four curves of invariant lines, and $Z$ for the smooth projective normalization of their fibre product over $t$. This connected curve has genus 82. Its boundary means the fibres over $t=0,1,\infty$. Write $O_\pm,R_\pm$ for the points of widths 1 and 19 over $t=1$. [Construction of the joint cover](CompanionPrym.md)

**Every prime divisor of the quintic base $B$ of an eligible ordinary point is $1$ or $-1\bmod95$.** At each prime of the positive class the two covers also impose a fifth-power condition on $A$. Each surviving parameter gives at most one $K$-point on $Z$. Exactly three boundary points are $K$-rational. All have $t=1$, and only $(O_+,O_-)$ lifts through both cubic covers below. The existence of an eligible ordinary point remains open.

## When a projective point supplies the prescribed characters

Take $A,B>0$ coprime, $A$ odd and prime to 15, $t=-B^5/A^3$, and $m_\ell=v_\ell(1-t)\ge13$ for $\ell=2,3,5$. Assume $19\nmid m_2-4$ and $19\nmid m_3-3$. Every solution of $A^3+B^5=C^{19}$ in the branch $3\mid BC$, $5\mid AC$ satisfies these conditions, with $m_\ell=19v_\ell(C)$. The following argument does not require the right-hand side to be a power.

On either normalized representation let $\psi$ be the character of a $K$-stable line. At $2,3,5$ toric reduction gives unipotent inertia after the prescribed twists. The plus toric sign is trivial and the minus sign is $\eta_{D_A}$, where $D_A=(-1)^{(A-1)/2}A$ is prime to 15 and $1\bmod4$. At other residue characteristics $\ell>5$, the plus integral sextic has good reduction when $\ell\nmid A^3+B^5$. When $\ell\mid A^3+B^5$, both sextics have two distinct ordinary nodes, giving toric reduction with unramified signs. This follows by reducing at $t=1$, since $A,B$ are then units and the node and branch discriminants are units away from $2,3,5$. [Plus integral model](Signature3511.md#further-forced-prime-divisors) · [Companion sextic and its nodes](CompanionPrym.md#deriving-the-companion-jacobian) · [Local toric signs](EvenRightBase.md#toric-splitting-at-a-common-parameter)

For the minus Jacobian the remaining bad discriminant factors are the primes $\ell>5$ of $A$. Here $B$ is a unit. At each $r=\pm\sqrt5 B$ substitute $X=r+Au$, $Y=A^2y$ in the integral sextic. Its reduction on this chart is

$$y^2=(\varphi+2)(D_A/A)\big((2ru)^3-27(2r+5B)\big),\qquad \varphi=(1+\sqrt5)/2.$$

Both cubics are separable since $(5+2\sqrt5)(5-2\sqrt5)=5$. The two clusters of three roots each have depth $v_\ell(A)$ and cluster valuation $4v_\ell(A)$, including the leading twist. All six roots separate over an unramified extension. The semistability criterion gives two elliptic components joined at one node on the stable curve. Its Jacobian has good reduction. [Dokchitser–Dokchitser–Maistret–Morgan, Theorems 1.8 and 9.3](https://doi.org/10.1007/s00208-021-02319-y)

It follows that $\psi$ is unramified away from 19. At each of the two places over 19 its inertia exponent is 0 or 1. At good reduction the closure of the stable line in the finite flat 19-torsion has order 19 over an unramified base. At toric reduction the two graded characters are unramified and cyclotomic up to unramified twist. The totally positive unit $\varphi^2$ reduces to $6,16=6^{-1}\bmod19$ at the two places. Global reciprocity on this unit makes the two exponents equal. Narrow class number one now gives $\psi=1$ or $\omega$, the mod-19 cyclotomic character. [Finite flat inertia and the unit argument](EvenRightBase.md#the-two-characters)

For the plus system the two monodromy lengths after quadratic base change at 3 are $2(m_3-3)$. For the minus system the dyadic length in the primitive part is $m_2-4$ up to a 19-adic unit. Our hypotheses make inertia nonidentity unipotent on each indicated factor, so its toric line is the unique invariant direction. The plus sign at 3 is trivial. The unramified quadratic sign of $D_A$ at 2 becomes trivial over the unramified quadratic $K_{(2)}$. Frobenius acts on the toric lines by $9$ and $4\bmod19$ respectively. This forces $\psi=\omega$ on both. Rationality of $t$ transports these lines to the conjugate coefficient primes. Thus the paired modular-equation test at a supplied parameter must return either zero or two rational branches on each norm, and there is a point on $Z$ exactly when both counts are two. [Plus monodromy lengths](EvenRightBase.md#the-kummer-classes-invisible-at-11) · [Minus monodromy, conjugate factors and paired evaluator](CompanionPrym.md)

## Which primes can divide the quintic base?

Suppose an ordinary point exists under the hypotheses above. For **every** rational prime $\ell\mid B$ one has

$$\ell\equiv 1\ \text{or}\ -1\pmod {95}.$$

In particular $B\equiv\pm1\bmod95$. In the positive class one also needs $-9A^2/2$ to be a fifth power and $3D_A$ to be a square modulo $\ell$. These are tests on the prime divisors of the actual input, applicable at arbitrarily large primes.

Indeed $2,3,5$ are units in $B$ by the depth conditions, and $19\nmid B$ by the existing order test forcing $19\mid A^3+B^5$. At $v\mid\ell$ let $q=Nv$. On either normalized genus-two Jacobian the characteristic polynomial of Frobenius on the full 19-torsion must be $(X-1)^2(X-q)^2$. Since $\ell\mid B$, the two good reductions have equations $y^2=h x(x^5+c)$ with $c_+=12A$, $c_-=-54A^3$. The plus twist has squareclass $h_+=3(\varphi+2)$ and $h_-=(\varphi+2)D_A$. For the plus twist this uses $\theta=\eta_3\eta_5$ and $(\zeta_5-\zeta_5^{-1})^2=-(\varphi+2)$ for a choice of $\zeta_5$. [Integral model and twists](Signature3511.md#further-forced-prime-divisors) · [Order test at 19](EvenRightBase.md#testing-the-companion-jacobian-at-19-29-41-and-59)

The order-five automorphism $\sigma(x,y)=(\zeta_5x,\zeta_5^3y)$ has four distinct primitive eigencharacters on 19-torsion. For instance the reciprocal curve is $z^2=h(1+cu^5)$ and its order-five quotient is the $z$-line. Hence $1+\sigma+\cdots+\sigma^4=0$ on the Jacobian. The degree-four characteristic polynomial of this endomorphism has coefficients in $\mathbb Z$, so it is $\Phi_5$, separable modulo 19. The Weil pairing pairs the $i$ and $-i$ eigenspaces perfectly. Frobenius of the residue field preserves that pairing up to the multiplier $q$ and sends the $i$-space to the $q^{-1}i$-space, since $F\sigma F^{-1}=\sigma^q$. [Endomorphisms and Weil pairings, Milne, §§9 and 12](https://www.jmilne.org/math/CourseNotes/AV110.pdf)

- If $q=-1\bmod5$, Frobenius exchanges the members of each paired set. Its trace is zero, forcing $2(1+q)=0\bmod19$. In fact each two-dimensional block has determinant $q$, hence square $-qI$. An inert $\ell$ would give $q=\ell^2=-1\bmod5$ and $\ell^2=-1\bmod19$, which is impossible. A split $\ell$ in this case must be $-1\bmod95$. Conversely at such a divisor of $B$ the two local tests on the normalized Jacobians pass. Frobenius squares to one modulo 19, and each rank-two coefficient factor has determinant $-1$.
- If $q=1\bmod5$, then $\ell$ splits in $K$ and $q=\ell$. Frobenius acts by a scalar on each primitive eigencharacter. The coefficient-field automorphism $x\mapsto x^{19}$ exchanges $i$ and $-i$ since $19=-1\bmod5$. All Frobenius eigenvalues belong to $\mathbb F_{19}$, so the scalars on the paired spaces are equal. Each scalar $e\in\{1,q\}$ satisfies $e^2=q\bmod19$ by the pairing. Thus $q=1\bmod19$ and Frobenius is the identity on all the 19-torsion.

In the latter case an isomorphism over $\overline{\mathbb F}_\ell$ from the plus curve to the minus curve is $(x,y)\mapsto(ux,u^3v y)$ where $u^5=c_-/c_+=-9A^2/2$ and $v^2=h_-/h_+=D_A/3$. Its Frobenius conjugate differs by an order-dividing-ten automorphism generated by $\sigma$ and the hyperelliptic involution. This group acts faithfully on 19-torsion. The two identity Frobenius actions force that automorphism to be trivial. Thus $u,v\in\mathbb F_\ell$. Conversely these two residue tests transport identity Frobenius from plus to minus. [Lean residue and scaling identities](IsogenyCover.lean)

Identity Frobenius requires $\#J_+(\mathbb F_\ell)\ge19^4$. The Weil bound $(\sqrt{\ell}+1)^4$ excludes $\ell=191$, the only prime below 379 in either residue class. Thus **every prime divisor of $B$ is at least 379**. At 379 the negative-class calculation proves the local test passes on both factors.

In fact $-9A^2/2$ must be a fifth power **modulo $B$**. Fifth powering is bijective in the negative prime class, and roots at every prime lift to its powers by Hensel's lemma. The Chinese remainder theorem combines them. For an actual solution $C^{19}\equiv A^3\bmod B$, so $C/A^2\equiv(C^4/A)^5\bmod B$. Equivalently $-9C/2$ must be a fifth power modulo $B$.

For an explicit excluded family take $r=881$ and $M=831750242070$ (the ten forced primes). Choose positive $B\equiv1\bmod M^{20}$, $B\equiv r\bmod r^2$, and positive $A\equiv M^{19}/3-1\bmod M^{20}$, $A\equiv1\bmod B$. The Chinese remainder theorem gives infinitely many such coprime inputs. They have $A\equiv219\bmod220$, $B\equiv1\bmod95$ and $v_r(B)=1$. Expanding $A^3+B^5$ modulo each $\ell^{20}$ for $\ell\mid M$ gives valuation exactly 19, also at 3. Yet $r=26\bmod95$, excluding all these parameters on $Z$. As a direct check, the plus and minus curves have 841 and 773 points over $\mathbb F_{881}$. A prescribed line on both coefficient factors requires a count congruent to $-(881+1)=11\bmod19$. [Point-count verifier](verify_joint19.py)

## An elliptic test at every prime dividing the cubic base

Let $\ell\mid A$ and put $e=D_A/A\in\{1,-1\}$. Both elliptic components of the companion reduction above are isomorphic over $k_v$ to the same curve over $\mathbb F_\ell$,

$$E:\quad y^2=x^3-675eB.$$

Indeed scaling the chart by $h=e(\varphi+2)$ gives the constant $-27h^3(5\pm2\sqrt5)B$ in a monic cubic. The two constants differ from $-675eB$ by $\varphi^6$ and $1$, respectively. Thus the reduced Jacobian is $E^2$. Write $a_\ell=\ell+1-\#E(\mathbb F_\ell)$. Comparing its polynomial with the required 19-torsion gives the exact companion Frobenius trace test

$$
\begin{array}{ll}
a_\ell\equiv 1+\ell\pmod {19}, & \ell\text{ split in }K,\\
a_\ell\equiv \pm(1+\ell)\pmod {19}, & \ell\text{ inert in }K .
\end{array}
$$

For an inert prime the relevant Frobenius trace on $E$ is $a_\ell^2-2\ell$ over $\mathbb F_{\ell^2}$. If $\ell=2\bmod3$, cubing permutes $\mathbb F_\ell$, so $a_\ell=0$. Hence **every prime divisor of $A$ that is $2\bmod3$ must be $-1\bmod57$**, irrespective of its splitting in $K$. As with the restriction on $B$, a failure at one factor rules out the entire primitive parameter. [Component identities](IsogenyCover.lean)

## The residue fields of the boundary

On $X_+$ the four points over $t=0$ form a closed point of degree four. Over $t=\infty$ the residue degrees are six and two. Thus $Z$ has no $K$-point in these two fibres. Over $t=1$ the pairs $(O_+,O_-),(R_+,O_-),(O_+,R_-)$ each have a single rational branch. For the last pair $(R_+,R_-)$ one must normalize the two ramified branches. [First-cover fibres](Level19.md#the-equation-and-its-identification)

Put $s=t/(t-1)$ and let $Y_\pm$ be the modular coordinates. At $R_\pm$ the residue of $Y_\pm^{19}/s^8$ is a nonzero constant $k_\pm$. The maximal-weight terms $19i+8j$ in the coefficient of $s^iY^j$ give a linear polynomial in $W=Y^{19}/s^8$ on the chosen plus factor, and a quadratic on the norm of the two minus factors. Their roots over the two orientations are

$$k_+=3^{24}5^{20}\varphi^{\pm8},\qquad
  k_-=2^{32}3^{24}5^{20}\varphi^{\pm24}.$$

The residue of $Y_-/Y_+$ has nineteenth power $k_-/k_+$. Its valuation at $(2)$ is therefore $32/19$ with $v(2)=1$. Every residue field above this pair has degree divisible by 19. There are exactly 19 geometric branches, since both local maps have tame index 19. Consequently these branches form **one closed point of degree 19** for either choice of orientations. This accounts for all 22 geometric points over $t=1$. [Exact edge computation](verify_joint19.py) · [Milio's modular equation](https://members.loria.fr/EMilio/files/PolQ5Gundlach-19.tar.gz)

## Two cyclic cubic descents

On either line cover write $a,d$ for the multipliers on the invariant line and its quotient, with $ad=\omega$. The ratio $a/d$ is intrinsic to the projective action. The character

$$\chi=((a/d)/\omega)^6=d^6\ \in C_3=(\mathbb F_{19}^\times)^6$$

is invariant under quadratic twisting. It defines a connected cyclic cubic cover $T_\pm\to X_\pm$. Indeed the geometric image on a line is a Borel in $\operatorname{PSL}_2(19)$ and its ratios run through the squares. The cubic cover extends étale over the cusps. Inertia of order five fixes no line, unipotent inertia has ratio one, and order-three inertia has ratio killed by the sixth power. Each $T_\pm$ has genus ten. The two cubic extensions remain geometrically independent on $Z$ by the product monodromy. [Joint monodromy](CompanionPrym.md#independence-of-the-two-covers) · [Character identities](IsogenyCover.lean)

Write $\kappa=\omega^6$, a nontrivial character of $G_K$, and use additive notation for $H^1(K,C_3)$. At $O_\pm$ the invariant direction is toric, so $a/d=\omega$ and the cubic fibre splits. At $R_\pm$ the 19 directions complementary to the toric line form one inertia orbit. A lift of a residue Galois element can be multiplied by inertia to fix a chosen complement. Its ratio there is the inverse toric ratio, giving $\chi(R_\pm)=\omega^{-12}=\kappa$. The Abel–Jacobi map based at $O_\pm$ induces abelianized geometric fundamental groups isomorphically. Each pointed cyclic cover is therefore the pullback of a degree-three isogeny onto $J_\pm=\operatorname{Jac}(X_\pm)$ with constant kernel $C_3$. Its connecting homomorphism $\partial_\pm$ evaluates the cubic fibre on a point minus $O_\pm$. [Abel–Jacobi and abelian covers, Fargues, §1](https://webusers.imj-prg.fr/~laurent.fargues/ICBS.pdf)

Push a class of $J_Z(K)$ down by the two projections, then apply $(\partial_+,\partial_-)$. Relative to $Q=(O_+,O_-)$ the three rational cusps give $(0,0),(\kappa,0),(0,\kappa)$ in the order above. **The joint kernel has index at least nine.** Every ordinary point $P$ carrying the prescribed lines satisfies $[P-Q]$ in this kernel, since $d=1$ on both factors.

On the plus Jacobian this also gives $J_+(K)_{\rm tors}\simeq\mathbb Z/2$. Its order divides six and it has rational 2-torsion. Dualizing the cubic isogeny embeds $\mu_3$ in $J_+[3]$ using the principal polarization. A rational point of order three would generate a distinct line since $K$ is real. Both lines would specialize independently over $\mathbb F_{31}$, which contains $\mu_3$, whereas $9\nmid\#J_+(\mathbb F_{31})=663558$. [Reduction orders](Level19.md#a-global-point-of-infinite-order) · [Rational 2-torsion](Descent19.md)

For the known classes $D=[O_+-R_+]$ and $H=[E_1-3O_+]$, one obtains $\partial_+(D)=-\kappa$, $\partial_+(H)=0$. To see the second assertion, write $D_0,D_1$ for the reduced ramified divisors over $s=0,1$. Then $5D_0\sim19R_++O_+$ gives $\partial_+([D_0-4O_+])=2\kappa$. At a point of $D_1$ the decomposition group normalizes the split torus of the order-three inertia. Adjusting by inertia fixes a representative direction outside its eigenlines. Its stabilizer in that normalizer has order two, so the character is $\omega^{-6}$ on the residue field. Corestriction for the degree-six divisor gives $-6\kappa=0$. Finally $(ds)=4D_0+2D_1-20R_+-2O_+$ and $2E_1\sim K_{X_+}$ give $2\partial_+(H)=(8-20)\kappa=0$. Hence a class $mD+nH$ plus rational torsion can pass this cubic test only when $3\mid m$. [Marked classes and tritangent](CuspLog19.md)

## A threefold governing the plus cubic lift

Write $T=T_+$, $X=X_+$ and let $\delta$ generate the deck group. Put $H_0=(\mathbb F_{19}^\times)^3$. The 60 flags of $T$ are nonzero covectors modulo $H_0$, with permutation action $g^{-t}$ for a two-dimensional Galois matrix $g$. The multiplier on a quotient covector is $d^{-1}$, giving the same cover up to inversion of its deck generator. Twist the permutation action to $(\det g)^2g^{-t}$ and denote the resulting curve by $T_b$. Its determinant is a cube. The twists agree over $L=K\,\mathbb Q(\zeta_{19})^{H_0}$, a cyclic cubic extension split at both places above 11.

On the flags define a symmetric correspondence $M$ by $\det(x,y)\in H_0$. The twisted action preserves it. A flag has 19 neighbours. Distinct flags on the same line have none in common. For independent flags the two determinants can be prescribed independently in $H_0$, giving $6^2/6=6$ common neighbours. These permutation correspondences extend by closure over the parameter line. Their products on the Jacobian follow the same matrix identities, since the finite correspondences are determined as cycles over the ordinary locus. On $P_b=\operatorname{im}(1-\delta)\subset J_{T_b}$, the sums over each line vanish, so $M^2=19$ and $M\delta=\delta^{-1}M$. [Incidence check](verify_joint19.py)

On $P_b$ one has $1+\delta+\delta^2=0$ and $(5+2\delta)(5+2\delta^{-1})=19$. Thus $I=(5+2\delta)^{-1}M$ is a rational involution. The invertible operator $\delta-\delta^{-1}$ exchanges its two eigenspaces, each of dimension three. Let $V$ be the image of $1+I$ after clearing denominators. The varieties $V,\delta V$ span $P_b$ up to isogeny, since an element in their common tangent space would be killed by $\delta-\delta^{-1}$. Hence $P_b\sim_K V^2$. Untwisting gives for $P=\operatorname{im}(1-\delta)\subset J_T$

$$\operatorname{rank}P(K)=\operatorname{rank}V(L)-\operatorname{rank}V(K).$$

Indeed $P_b(L)\otimes\mathbb Q$ identifies with $V(L)\otimes\mathbb Q(\zeta_3)$ by $1,\delta$. In descent back to $P$ the cyclic cubic Galois generator acts on the second factor by $\zeta_3$ or its inverse. Taking invariants selects the nontrivial rational isotypical part of $V(L)\otimes\mathbb Q$ with its original dimension.

The following table gives counts over $\mathbb F_{11^n}$ in order $n=1,2,3$. The curves have good reduction here. Indeed $X$ has good reduction, and the degree-three pointed cover extends by pulling back the isogeny over the good Jacobian. The dual kernel $\mu_3$ extends inside its finite étale 3-torsion. The twist is locally trivial.

| $\sqrt5\bmod11$ | $\#X$ | Parameters with projective order nine | $\#T_b$ | $\#V(\mathbb F_{11})$ |
| --- | --- | --- | --- | ---: |
| 4 | 17, 167, 1340 | 5, 49, 459 | 21, 207, 1266 | 1729 |
| 7 | 11, 119, 1304 | 2, 36, 420 | 21, 141, 1392 | 2221 |

For an ordinary parameter $T_b$ splits on an eigenline exactly when its eigenvalue ratio is a cube. Here 11 is a square modulo 19, so Frobenius acts in $\operatorname{PSL}_2(19)$. The only elements fixing lines with noncube ratio have projective order nine and cycle type $1^2 9^2$. They are detected by degree-nine factors of the specialized modular coordinate. An orbit of nine could collapse to degree three or one only with coordinate multiplicity at least three, while every ordinary collision has multiplicity two. At the marked fibres all rational branches split in the cubic. At $t=1$ this uses $11^6=1\bmod19$. At $t=0,\infty$ a direction outside the inertia eigenlines has stabilizer of order at most two in the torus normalizer. At $t=\infty$ the two eigenlines are exchanged by 11-Frobenius. Its antidiagonal representative squares to a scalar, and changing the lift by inertia contributes at most order three. Thus the two branches also split whenever rational. [Normalized fibres and collision checks](verify_cover19_reduction.py)

If $b_n$ is the middle count, then $\#T_b=3(\#X-2b_n)$ and the $n$th power trace on $V$ is $(\#X-\#T_b)/2$. Newton's identities and reciprocity give the two Frobenius polynomials

$$x^6+2x^5+12x^4+9x^3+132x^2+242x+1331,\qquad
x^6+5x^5+18x^4+63x^3+198x^2+605x+1331.$$

Both are irreducible with no root-of-unity quotient between distinct roots. Thus $V$ is absolutely simple. The two orders are coprime. Torsion injects over these unramified 11-adic fields of good reduction, so $V(L)_{\rm tors}=0$ and $P(K)_{\rm tors}=0$, using the squared reduction orders for $P$. [Frobenius calculation](verify_joint19.py) · [Good reduction of the first cover](Level19.md)

The split fibre of $T$ at $O_+$ supplies three rational points $U_i=\delta^iU_0$. The element $S=(1-\delta)[U_1-U_0]$ in $P(K)$ is nonzero. Vanishing would give $2U_1\sim U_0+U_2$, hence a degree-two map to the line. A hyperelliptic curve cannot have this free order-three action. The action descends to the hyperelliptic line and has a fixed point there, whose fibre has at most two points. It follows that $S,\delta S$ are independent over $\mathbb Q$, since $P(K)$ is torsion-free and $\delta$ satisfies its irreducible quadratic. **The rank growth in $L/K$ is already at least two from cusps alone.**

For a Beal candidate the plus point lies in the disk of $O_+$ at both places over 11. Choose its cubic lift $U$ to reduce to $U_0$ at one place. Then $(1-\delta)[U-U_0]$ lies in the kernel of reduction on $P(K)$. It is nonzero for $U$ outside the cusp fibre by the same degree-two divisor argument. Deciding which global classes meet this curve in the prescribed disk, or proving the existing rank-two upper-bound target for $J_+$, would advance the ordinary-point problem. The two reduction orders give torsion control. A rank upper bound and an enumeration of eligible parameters remain open. [Existing rank obstruction on $J_+$](CuspLog19.md)

The verifier reads the stored first-cover model. Supplying Milio's original archive also checks the companion edge with its pinned SHA-256. [Archive download and verification](Level19.md#reproduce)

~~~sh
uv run --python 3.12 verify_joint19.py --archive /tmp/PolQ5Gundlach-19.tar.gz
~~~
