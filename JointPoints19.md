# Rational points on the joint cover at 19

Let $K=\mathbb Q(\sqrt5)$. Choose one coefficient prime above 19 for each Frey representation. Write $X_+,X_-$ for the two genus-four curves of invariant lines, and $Z$ for the smooth projective normalization of their fibre product over $t$. This connected curve has genus 82. Its boundary means the fibres over $t=0,1,\infty$. Write $O_\pm,R_\pm$ for the points of widths 1 and 19 over $t=1$. [Construction of the joint cover](CompanionPrym.md)

Each eligible primitive parameter gives at most one $K$-point on $Z$. Exactly three boundary points are $K$-rational. All have $t=1$, and only $(O_+,O_-)$ lifts through both cubic covers. **Every eligible ordinary point must reduce to this cusp at every place above 23, 29, 41, 71 and 79.** Its first-cover image lifts to one fixed genus-seven curve over $K$. At one place over 71 the reduction selects the lift representing a strict character. If the strict ideal quotient has dimension $q=0$, the point difference on the first Jacobian and the selected class on the Prym are both divisible by two over $K$. The existence of an eligible ordinary point remains open.

## When a projective point supplies the prescribed characters

Take $A,B>0$ coprime, $A$ odd and prime to 15, $t=-B^5/A^3$, and $m_\ell=v_\ell(1-t)\ge13$ for $\ell=2,3,5$. Assume $19\nmid m_2-4$ and $19\nmid m_3-3$. Every solution of $A^3+B^5=C^{19}$ in the branch $3\mid BC$, $5\mid AC$ satisfies these conditions, with $m_\ell=19v_\ell(C)$. The following argument does not require the right-hand side to be a power.

On either normalized representation let $\psi$ be the character of a $K$-stable line. At $2,3,5$ toric reduction gives unipotent inertia after the prescribed twists. The plus toric sign is trivial and the minus sign is $\eta_{D_A}$, where $D_A=(-1)^{(A-1)/2}A$ is prime to 15 and $1\bmod4$. At other residue characteristics $\ell>5$, the plus integral sextic has good reduction when $\ell\nmid A^3+B^5$. When $\ell\mid A^3+B^5$, both sextics have two distinct ordinary nodes, giving toric reduction with unramified signs. This follows by reducing at $t=1$, since $A,B$ are then units and the node and branch discriminants are units away from $2,3,5$. [Plus integral model](Signature3511.md#further-forced-prime-divisors) · [Companion sextic and its nodes](CompanionPrym.md#deriving-the-companion-jacobian) · [Local toric signs](EvenRightBase.md#toric-splitting-at-a-common-parameter)

For the minus Jacobian the remaining bad discriminant factors are the primes $\ell>5$ of $A$. Here $B$ is a unit. At each $r=\pm\sqrt5 B$ substitute $X=r+Au$, $Y=A^2y$ in the integral sextic. Its reduction on this chart is

$$y^2=(\varphi+2)(D_A/A)\big((2ru)^3-27(2r+5B)\big),\qquad \varphi=(1+\sqrt5)/2.$$

Both cubics are separable since $(5+2\sqrt5)(5-2\sqrt5)=5$. The two clusters of three roots each have depth $v_\ell(A)$ and cluster valuation $4v_\ell(A)$, including the leading twist. All six roots separate over an unramified extension. The semistability criterion gives two elliptic components joined at one node on the stable curve. Its Jacobian has good reduction. [Dokchitser–Dokchitser–Maistret–Morgan, Theorems 1.8 and 9.3](https://doi.org/10.1007/s00208-021-02319-y)

It follows that $\psi$ is unramified away from 19. At each of the two places over 19 its inertia exponent is 0 or 1. At good reduction the closure of the stable line in the finite flat 19-torsion has order 19 over an unramified base. At toric reduction the two graded characters are unramified and cyclotomic up to unramified twist. The totally positive unit $\varphi^2$ reduces to $6,16=6^{-1}\bmod19$ at the two places. Global reciprocity on this unit makes the two exponents equal. Narrow class number one now gives $\psi=1$ or $\omega$, the mod-19 cyclotomic character. [Finite flat inertia and the unit argument](EvenRightBase.md#the-two-characters)

For the plus system the two monodromy lengths after quadratic base change at 3 are $2(m_3-3)$. For the minus system the dyadic length in the primitive part is $m_2-4$ up to a 19-adic unit. Our hypotheses make inertia nonidentity unipotent on each indicated factor, so its toric line is the unique invariant direction. The plus sign at 3 is trivial. The unramified quadratic sign of $D_A$ at 2 becomes trivial over the unramified quadratic $K_{(2)}$. Frobenius acts on the toric lines by $9$ and $4\bmod19$ respectively. This forces $\psi=\omega$ on both. Rationality of $t$ transports these lines to the conjugate coefficient primes. Thus the paired modular-equation test at a supplied parameter must return either zero or two rational branches on each norm, and there is a point on $Z$ exactly when both counts are two. [Plus monodromy lengths](EvenRightBase.md#the-kummer-classes-invisible-at-11) · [Minus monodromy, conjugate factors and paired evaluator](CompanionPrym.md)

## Detecting failure at good primes

Fix an ordinary parameter satisfying the depth hypotheses above and one coefficient prime over 19. **On each normalized factor, either there is a unique global cyclotomic line or the image is all of $\mathrm{GL}_2(\mathbb F_{19})$.** In the latter case the local cyclotomic-line test fails at a set of good prime ideals of $K$ of natural density

$$\frac{6121}{6480}=94.4598\ldots\%.$$

In particular, for a primitive parameter already on the first cover, the second cover either lifts globally or its chosen factor fails at exactly this density of good primes. This gives a test for excluding an individual candidate with one good reduction.

Indeed, the specified inertia at 3 for plus and at 2 for minus supplies a nonidentity unipotent. If the image is irreducible, it contains a conjugate of this unipotent with a different fixed line. In a basis of those two lines their powers give all upper and lower unipotent matrices, since 19 is prime. These generate $\mathrm{SL}_2(\mathbb F_{19})$ by elementary row operations. The determinant is cyclotomic and surjective because $K\cap\mathbb Q(\zeta_{19})=\mathbb Q$. In the reducible case the inertia fixes just one direction, and the character calculation above identifies it. [Lean proof of generation](IsogenyCover.lean)

At a good prime $v\nmid19$ write $g$ for Frobenius and $d=\det g=Nv\bmod19$. A local cyclotomic line exists exactly when the eigenvalues are $1,d$, including $d=1$. Among matrices with $d=1$ there are $19^2$ with eigenvalue one, counting the identity and its nontrivial unipotent class. For each $d\ne1$ the matrices that pass form the conjugacy class of $\operatorname{diag}(1,d)$, of size $19\cdot20$. In total $6821$ of the $123120$ matrices pass. Chebotarev gives the stated density for a full image. The count concerns prime ideals of $K$. [Matrix enumeration](verify_joint19.py) · [Milne, Algebraic Number Theory, Theorem 8.31](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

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

For an explicit excluded family take $r=881$ and $M=831750242070$ (the product of the ten primes below 79 already forced for every exponent $p\ge13$). Choose positive $B\equiv1\bmod M^{20}$, $B\equiv r\bmod r^2$, and positive $A\equiv M^{19}/3-1\bmod M^{20}$, $A\equiv1\bmod B$. The Chinese remainder theorem gives infinitely many such coprime inputs. They have $A\equiv219\bmod220$, $B\equiv1\bmod95$ and $v_r(B)=1$. Expanding $A^3+B^5$ modulo each $\ell^{20}$ for $\ell\mid M$ gives valuation exactly 19, also at 3. Yet $r=26\bmod95$, excluding all these parameters on $Z$. As a direct check, the plus and minus curves have 841 and 773 points over $\mathbb F_{881}$. A prescribed line on both coefficient factors requires a count congruent to $-(881+1)=11\bmod19$. [Point-count verifier](verify_joint19.py)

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

## How far the prime-divisor tests can go

**For every finite set $S$ of rational primes there are infinitely many pairs of distinct primes $A=a,B=b$ passing both local line tests and admitting a local nineteenth root of $A^3+B^5$ at every prime in $S\cup\{a,b\}$.** One can require $b\equiv1\bmod95$ and force valuation one at a fresh prime. With $A=a,B=b^2$ the same construction also gives the prescribed lines at *every* prime dividing $A^3+B^5$.

Enlarge $S$ to contain the thirteen primes forced below at this exponent and put $m=\prod_{\ell\in S}\ell$. Let $F/\mathbb Q$ be the normal closure of the field over $K$ of the 19-torsion of the Jacobian of $y^2=3(\varphi+2)(x^6+10x^3+5)$. This is the fixed plus special fibre at $a$ when $B=1\bmod a$. The intersections $F\cap\mathbb Q(\zeta_{m^n})$ stabilize since $F$ is finite. Take $M=m^k$, $N=M^{24}$ and $h=M^{19}/3$, with $k$ large enough that $h$ is divisible by the modulus at stabilization. Then $-1+h\bmod N$ acts on $F\cap\mathbb Q(\zeta_N)$ by complex conjugation.

Choose a prime $r>5$ unramified in $F\mathbb Q(\zeta_N)$ outside $S$. The field $\mathbb Q(\zeta_{r^2})$ is totally ramified at $r$ and disjoint from this compositum. Chebotarev gives a prime $a$ acting on $F$ in the complex-conjugation class, with $a\equiv-1+h\bmod N$ and $a\equiv-1+r\bmod r^2$. Next choose $b$ splitting completely in the normal closure of the compositum of $\mathbb Q(\zeta_{aNr^2},a^{1/19})$ and the 19-torsion fields of both $A=a,B=0$ special fibres over $K$. Infinitely many such $b$ exist.

At $a$, the plus Frobenius squares to the identity and has determinant $a=-1\bmod19$ on each coefficient factor. The companion elliptic trace is zero since $a=-1\bmod3$, giving the same two eigenvalues. At $b$ both Frobenius actions are the identity and $b=1\bmod19$. The sum is $1\bmod a$ and $a^3\bmod b$, both nonzero nineteenth powers that lift locally. For $\ell\in S$, cubing $-1+h$ gives $A^3+B^5\equiv M^{19}\bmod M^{24}$. Hensel's lemma supplies the root even at 19, and $D_A=-a$ is locally square. The split toric lines give both local characters. At $r$ the sum is $3r\bmod r^2$, so it fails the global power condition. With $B=b^2$ all these checks persist. At any further $\ell\mid A^3+B^5$, the congruence $(-a)^3=(b^5)^2\bmod\ell$ makes $D_A$ square. At these primes $\ell>5$ the two ordinary nodes and their branch characters are determined on the special fibre at $t=1$, independent of the thickness. Both tori therefore split there too. [Plus branches](EvenRightBase.md#a-nonsplit-extension-must-ramify) · [Companion branches](CompanionPrym.md#deriving-the-companion-jacobian) · [Chebotarev](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

### An explicit parameter excluded by the companion at 79

Take $a=569$, $A=a^{10}$, $M=37\cdot831750242070$ and $N=M^{22}$. Let $b_0$ be the least nonnegative simultaneous residue

$$
b_0\equiv -a^6+(M^{19}/5)a^{-24}\pmod N,\qquad
b_0\equiv1\pmod a,\quad b_0\equiv5\pmod{79},\quad b_0\equiv7-a^6\pmod{49}.
$$

The integer $B=b_0+45\cdot N a\cdot79\cdot49$ is a 1013-bit prime. The sum is $M^{19}\bmod M^{22}$, has valuation one at 7 and is a unit at 79. At 569 the untwisted plus Frobenius polynomial is $(X^2+569)^2$ and is unchanged by the quadratic twist. The companion elliptic trace is zero. At the prime $B$ the negative class $B=-1\bmod95$ gives both lines. The sum admits local nineteenth roots at these two primes and at every $\ell\mid M$. Since $D_A$ is a global square, both lines also occur at every prime dividing the sum.

At the good place $\sqrt5=20\bmod79$, the plus and companion Frobenius polynomials are respectively

$$X^4-8X^3+174X^2-632X+6241,\qquad X^4-24X^3+302X^2-1896X+6241.$$

The first reduces to $(X-1)^2(X-3)^2\bmod19$, giving the required eigenvalues on both determinant-three factors. The companion trace is $24\not\equiv8\bmod19$, which excludes a global joint lift by conjugacy of the coefficient primes. Dirichlet's theorem gives infinitely many further prime $B$ in this same residue class with the same obstruction. The first-cover check here is local at 79. [Exact prime and point-count verification](verify_joint19.py)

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

## The forced residue disk at 79

**At both places of $K$ above 79 every eligible ordinary point of $Z$ reduces to the single cusp $Q=(O_+,O_-)$.** The first-cover order test leaves $t=1$ or $34\bmod79$. At $34$ both companion orders fail divisibility by $19^2$, so $t=1\bmod79$ is necessary. At each place the residue field is $\mathbb F_{79}$. The cubic character at either $R$ is $\omega^6$, with Frobenius value $79^6=7\bmod19$. Thus its cubic fibre has no rational residue point. At either $O$ the fibre splits. An eligible point lifts through both cubics, forcing both reductions to be $O$. There is a single unramified joint branch above this pair. For an actual solution its parameter lies as deep as $v_{79}(t-1)=19v_{79}(C)$. [Order test at 79](EvenRightBase.md#the-forced-prime-79) · [Cubic fibres](#two-cyclic-cubic-descents)

To justify specialization, the two smooth genus-two families on the ordinary parameter line extend over the punctured neighborhood of $t=1$ in residue characteristic 79. Their discriminants are units there, and their 19-torsion supplies finite étale line and cubic flag covers. Both covers are insensitive to the quadratic twists. Over the strict henselization at the cusp, adjoining a nineteenth root of $t-1$ kills the horizontal inertia in both covers. The local form of Abhyankar's lemma gives disjoint tame charts there, so the cubic maps extend étale at the width-one and width-19 branches. The residue fields of the cubic cusp fibres therefore specialize with the stated Frobenius action. This singles out a disk on the genus-82 curve. Whether that disk contains an eligible ordinary $K$-point remains open. [Models and cusp inertia](CompanionPrym.md) · [Stacks Project, Lemma 58.31.5](https://stacks.math.columbia.edu/tag/0EYG)

## A single global double cover for every eligible point

**The scalar 2-descent value of $[P_+-O_+]$ is trivial for every eligible ordinary joint point.** Thus $P_+$ has two $K$-rational lifts on the *same* genus-seven curve, the étale double cover of $X_+$ pointed above $O_+$. This is unconditional.

Indeed 29 and 41 are already forced. The argument at 79 applies at both places above each of these primes as well. Their sixth powers modulo 19 are 11 and 7 respectively, so the cubic fibres above the width-19 cusps are nonsplit. Hence $P_+$ reduces to $O_+$ at all six places over 29, 41 and 79. The kernel of reduction on the good Jacobian is divisible by two at each, making the local scalar value a square. [Earlier order tests](EvenRightBase.md#testing-the-companion-jacobian-at-19-29-41-and-59) · [Good reduction of the Jacobian](Descent19.md#finite-support-of-the-scalar-descent)

The global scalar Selmer group is generated by the classes of $-19,-3,3\sqrt5(9+\sqrt5)/2,-3(1+5\varphi)$ in that order. These are the values of $D,H,T$ and the extra scalar $\kappa$. The rows below give their quadratic residue bits, with 1 for a nonsquare. All four classes are units at these places.

| Prime | $\sqrt5$ | Bits | $\sqrt5$ | Bits |
| ---: | ---: | :---: | ---: | :---: |
| 29 | 11 | 1110 | 18 | 1101 |
| 41 | 13 | 1111 | 28 | 1100 |
| 79 | 20 | 1001 | 59 | 1010 |

These six rows have rank four over $\mathbb F_2$. The only global scalar class passing all six square tests is $1$. If $f=L_1/L_2$ is the tritangent ratio, the normalization $\widetilde X$ of $y^2=f/f(O_+)$ is the pullback of the scalar isogeny along $P_+\mapsto[P_+-O_+]$. Triviality gives the two rational lifts, including at zeros and poles by the étale cover interpretation. The nonzero 2-torsion class $T$ ensures geometric connectedness, so Riemann–Hurwitz gives genus seven. [Four-dimensional scalar group](SelmerLift19.md#the-dyadic-scalar-image-is-one-dimensional) · [Lean residue calculation](IsogenyCover.lean) · [Normalized cover](ScalarTransfer19.md#computing-the-reference-sign)

### A torsion-free Prym with a known cusp class

Let $\iota$ be the involution of the pointed double cover and $\mathcal P=\operatorname{im}(1-\iota)$ its three-dimensional Prym. **The group $\mathcal P(K)$ is torsion-free and already has rank at least one from the two lifts of $O_+$.** The plane quartic $Y$ attached to the tritangents has Jacobian $\mathcal P$ up to quadratic twist. It has smooth reduction at the following two places. The counts include all projective points. [Prym construction and quartic](Prym19.md#from-the-tritangents-to-a-plane-quartic) · [Smoothness and point counts](verify_prym19.py)

| $\ell$ | $\sqrt5\bmod\ell$ | $\#Y(\mathbb F_\ell)$ | $\#Y(\mathbb F_{\ell^2})$ | $\#Y(\mathbb F_{\ell^3})$ | $\#\mathcal P(\mathbb F_\ell)$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 29 | 18 | 30 | 808 | 24390 | 23880 |
| 31 | 6 | 32 | 1004 | 29792 | 30464 |

The first and third power traces vanish in each row. Newton's identities give the even Weil polynomial $X^6+bX^4+\ell bX^2+\ell^3$, with $b=-17,21$ respectively. The pointed double cover extends étale over the good models at these odd places by its isogeny pullback. Thus $\mathcal P$ has good reduction, and the quadratic twist between the Jacobians is unramified there. Negating Frobenius preserves the displayed polynomial. Evaluating at 1 gives the two orders, whose gcd is 8. Reduction injects prime-to-residue-characteristic torsion. The opposite row also excludes 29- and 31-primary torsion. Finally $\mathcal P[2](K)=W^{G_K}=0$ by the degree-27 bitangent orbit. This eliminates the entire torsion group. [Good reduction](Descent19.md#finite-support-of-the-scalar-descent) · [The fixed subspace of $W$](Prym19.md#the-injection-and-local-conditions)

Write $O_0,O_1=\iota O_0$ for the two rational lifts of $O_+$. The cusp class $D_{\mathcal P}=(1-\iota)[O_0-O_1]=2[O_0-O_1]$ is nonzero. Otherwise $2O_0\sim2O_1$ would make $\widetilde X$ hyperelliptic. Its central hyperelliptic involution would descend to $X_+$ with genus-zero quotient, contradicting the canonical genus-four embedding. Similarly, any lift $U$ of an eligible ordinary point gives a nonzero class $S_U=(1-\iota)[U-O_0]$ since its vanishing would give the distinct linearly equivalent degree-two divisors $U+O_1$ and $\iota U+O_0$. Both $D_{\mathcal P}$ and $S_U$ have infinite order. At one place over 79 we can choose $U$ reducing to $O_0$, so $S_U$ reduces to zero. Whether an ordinary point forces $S_U$ independent of the known cusp class remains open. [Canonical embedding](Canonical19.md)

## The remaining 2-Kummer class at 23

**At exponent 19 every eligible primitive parameter satisfies $t=1\bmod23$, so $23\mid C$ in any solution.** The prime 23 is inert in $K$. It cannot divide $B$ since it is neither $1$ nor $-1\bmod95$. It cannot divide $A$ since it is $2\bmod3$ and differs from $-1\bmod57$. Let $N=23^2$ and suppose $t\ne1\bmod23$. Scaling gives the 21 representatives $(A,B)=(s^3,s^2)$ with $s=-t=1,\ldots,21$. The two integral sextics before twisting are defined over $\mathbb F_{23}$. The twists $3(\varphi+2)$ and $(\varphi+2)D_A$ have respective norms $45$ and $5D_A^2$, both nonsquares modulo 23. Rational scaling factors are squares over $\mathbb F_N$. [Restrictions at the divisors of the bases](#an-elliptic-test-at-every-prime-dividing-the-cubic-base) · [Integral models](CompanionPrym.md#deriving-the-companion-jacobian)

Write the raw Frobenius polynomial as $X^4-cX^3+dX^2-23cX+23^2$. Squaring its roots and then negating them for the twist gives trace $2d-c^2$ and middle coefficient $d^2-46c^2+2N$. Both normalized representations must have polynomial $(X-1)^2(X-N)^2\bmod19$, requiring trace and middle coefficient $(15,17)\bmod19$. Counting the sextic points over $\mathbb F_{23}$ and $\mathbb F_N$ gives the following complete list passing the first trace test. Both rows also pass its middle-coefficient test.

| $t\bmod23$ | First $(c,d)$ | Companion $(c,d)$ | Twisted companion trace mod 19 |
| ---: | :---: | :---: | ---: |
| 18 | $(0,-2)$ | $(0,-30)$ | 16 |
| 17 | $(0,-2)$ | $(0,30)$ | 3 |

Both companion traces fail. At the forced $t=1$ the width-19 cubic fibre has Frobenius $N^6=7\bmod19$. The same tame specialization as at 79 therefore puts the joint point in the disk of $(O_+,O_-)$ at the unique place $v\mid23$. The good Jacobian has a uniquely 2-divisible reduction kernel at $v$, so the full 2-Kummer class $c_P$ of $[P_+-O_+]$ vanishes locally there. [Lean trace certificate](SplitPrimeSieve.lean) · [Independent point counts](verify_joint19.py) · [Tame specialization](#the-forced-residue-disk-at-79)

Globally the scalar component of $c_P$ vanishes by the six square tests above. The isogeny exact sequence lifts $c_P$ to $\operatorname{Sel}^{h^\vee}(J_+)$, which injects into the middle Selmer group $M$. Write $U=\langle T\rangle$, $V=J_+[2]$, $W=U^\perp/U$. At $v$ the lift maps to zero in $H^1(K_v,V)$, so it comes from the boundary of $H^0(K_v,U^\vee)$ for $0\to U^\perp\to V\to U^\vee\to0$. Its image in $H^1(K_v,W)$ is thus zero or the local boundary $\beta_v$. In the bitangent field both have split value at the prime $\xi^2+6\xi+11$ over 23. The normalized middle class $\eta$ has nonsplit value there, and every strict character splits there. Consequently the image of the lift in $M/Q^\vee=\langle\beta,\eta\rangle$ belongs to $\langle\beta\rangle$, where $Q$ is the strict ideal quotient. [Isogeny exact sequences](SelmerLift19.md#the-pairing-that-decides-selmer-liftability) · [Frobenius values at 23](MiddleReciprocity19.md)

The ambiguity between global lifts of $c_P$ is exactly $\langle\beta\rangle$. Removing its coefficient leaves a unique representative in $Q^\vee$. The possible full 2-Kummer classes therefore lie in a subspace of dimension at most $q=\dim Q$. **If $q=0$, then $[P_+-O_+]\in2J_+(K)$ for every eligible point**, for either value of the remaining Cassels–Tate pairing entry. This divisibility still permits a nonzero class of infinite order. The finite zero-free condition for the strict characters, in particular GRH for them, implies $q=0$. [Strict ideal quotient](StrictClasses19.md) · [Zero-free condition](StrictZeros19.md)

## Selecting the global lift at 71

**Exactly one of the two rational lifts of an eligible $P_+$ has Prym Kummer class in $Q^\vee$. It is the lift reducing to $O_0=(O_+,1)$ at $(71,\sqrt5-17)$.** If $q=0$, this is the unique lift $U$ for which $S_U\in2\mathcal P(K)$.

First, 71 cannot divide either base by the same congruences used at 23. At $\sqrt5=17\bmod71$ the first twist is $33$. Among the 69 ordinary representatives $(A,B)=(s^3,s^2)$, only $t=-s=55\bmod71$ has the required trace and middle coefficient $(11,6)\bmod19$. Here the first pair is $(-8,158)$ and the raw companion pair is $(-8,78)$. Its middle coefficient is $2\bmod19$ under either twist. Thus $t=1\bmod71$ and $71\mid C$ for a solution. At both places above 71 the width-19 cubic fibre has Frobenius $71^6=7\bmod19$. Every eligible joint point reduces to the common width-one cusp there. [Independent counts](verify_joint19.py) · [Cubic fibres](#two-cyclic-cubic-descents)

Write $\pi:\widetilde X\to X_+$ and $N=\ker(\operatorname{Nm}:J_{\widetilde X}\to J_+)$. Geometrically $N$ has two components, with identity component $\mathcal P$. The pullback of $V=J_+[2]$ identifies $V/U_T$ with $N[2]$, where $U_T=\langle T\rangle$, and identifies $W=U_T^\perp/U_T$ with $\mathcal P[2]$. Indeed the pullback kernel is $U_T$, and both sides of the first identification have order $128$. The rational class $d_0=[O_0-O_1]$ belongs to the other component. If $d_0=(1-\iota)L$ for a degree-zero line bundle $L$, then $\mathcal O(O_0)\otimes L^{-1}$ would be invariant of degree one. Over the algebraic closure an invariant line bundle descends along this étale double cover, since one can scale the isomorphism with its involute to satisfy the cocycle condition. A pullback has even degree. Consequently the halves in $\mathcal P$ of $D_{\mathcal P}=2d_0$ are $d_0-e$ with $e$ in the other component of $N[2]$. Their Kummer class is the boundary $\beta$ of $1$ for $0\to W\to V/U_T\to\mathbb F_2\to0$. This is nonzero, as detected at 71. [Mumford, *Prym Varieties I*, §§3 and 6](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1974a--PrymVar-I-NC.pdf) · [Boundary at 71](Connecting19.md)

For a lift $U$ of $P_+$ let $A_U=[U-O_0]$ and choose $z\in J_+(\bar K)$ with $2z=[P_+-O_+]$. Then $Y=A_U-\pi^*z$ has norm zero and $2Y=S_U$ since $\pi^*\operatorname{Nm}=1+\iota$. Changing $z$ by an element of $V$ can put $Y$ in $\mathcal P$. Its Kummer cocycle is then $-\pi^*(\sigma z-z)\in W$, so $\sigma z-z\in U_T^\perp=\ker h^\vee$. In particular $h^\vee z$ is rational and gives an isogeny Selmer lift of $c_P$ whose image in $M$ is the Prym Kummer class of $S_U$. Replacing $U$ by $\iota U$ replaces $S_U$ by $-S_U-D_{\mathcal P}$. Their two Kummer classes therefore differ by $\beta$ and give precisely the two middle lifts considered at 23.

At the degree-one bitangent prime over $(71,\sqrt5-17)$ with slope $63$, the class $\beta$ is nonsplit and every strict character is split. The two lifts of $P_+$ reduce to $O_0,O_1$. Their Prym classes specialize respectively to $0,-D_{\mathcal P}$, because the kernel of good reduction is 2-divisible here. The first has split Kummer coordinate and the second has nonsplit coordinate at the indicated prime. Since 23 already removed the $\eta$ coefficient, this proves the selection and conditional divisibility. [Boundary squareclass](Connecting19.md) · [Principal small primes](StrictClasses19.md)

In the three Prym-canonical sections the projective tangent of $U\mapsto S_U$ at $O_0$ is $[1:0:0]$. The differential pairs with the anti-invariant differentials by their evaluations at $O_0$, up to a common factor of two. These evaluations are projectively the values of the three sections at $O_+$, which are $(25,0,0)$ in the stored coordinates modulo $(71,\sqrt5-17)$, with the last two identically zero at the cusp. A solution has $v_{71}(1-t)=19v_{71}(C)\ge19$ in the selected width-one disk. Comparing the 71-adic logarithm of $D_{\mathcal P}$ with this tangent to sufficient precision would test whether such a point forces a second independent Prym class. The logarithm and a rank upper bound remain to be determined. [Prym-canonical sections](Prym19.json) · [Tangent check](verify_prym19.py)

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
