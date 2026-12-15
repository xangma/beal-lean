# Global images at a controlled remainder

[Question](../research/results/remainders.md#global-images-against-the-boundary-comparisons) · [Quartic theorem](../research/results/covers.md#large-projective-image-at-a-quartic-height-target) · [Mixed theorem](../research/results/covers.md#nonsplit-image-required-for-mixed-cm-comparisons)

**The quartic pair cannot be CM on both targets.** In the mixed case both rational curves would have to attain the full nonsplit Cartan normalizers at their respective labels. For the specific mixed pair with $j=0$ the cube-free part of the controlled term must be **12 or 36**. At least height the factor of three is on a specified half. The global mixed comparison in this remaining case is open.

## The hypotheses and the images being compared

Start with any primitive positive $X+Y=H$ in three nonunit powers. The least available reduced labels (4 or an odd prime) can vary independently. Write $D=\operatorname{sf}(XYH)$ and $P_j(T)$ for the largest prime of multiplicity indivisible by $j$ on $T$, using 1 for empty support.

For the sequence statement add a fixed $L\ge5$ with $P_2(XYH)\le L$, a term $I$ with $\min(P_4(I),P_3(I))\le L$, and $H\to\infty$. Use $d=4$ if $P_4(I)\le L$, otherwise $d=6$. In the latter case every depth of $I$ above $L$ is divisible by both 2 and 3. By [the earlier reduction](OneRemainder.md#what-must-escape-together), after removing finitely many heights and passing to a subsequence,
$$
 I=Cz^d,\qquad U=A x^2,\qquad V=B y^2,\qquad
 U\text{ odd},\quad AB\mid\begin{cases}2&d=4,\\6&d=6.\end{cases}
$$
Here $C$ is $d$th-power-free, supported through $L$, and $A,B$ are squarefree. The least labels $r,s$ of $U,V$ both tend to infinity. For a single sum keep the same support and degree choices and assume this displayed shape and $r,s>B_0(L)$, where one effective choice is
$$
 J_L=4\prod_{\ell\le L,\ \ell\ {\rm prime}}\ell,\qquad
 B_0(L)=\max\{F(L),\,2\cdot10^{13},\,50J_L^2\}
$$
with [$F$ from (1)](OddQuarticExponents.md#exponents-on-both-odd-terms-from-the-fourth-power-free-part). The image tests apply at each such height. The final depth-three argument concerns a sequence. Only the descent on the two halves uses least height.

Take $T=U,V$ in turn, $p=r,s$ respectively, and $J=bw^2$ the other target. Use $I$ first in the [two comparisons](JointRemainderTraces.md#which-comparisons-an-equality-gives). They give absolutely irreducible residual actions of $G_{\mathbb Q}$ with weight-two comparisons of bounded level. The newforms can be fixed on a subsequence. We test **conjugacy of the projective actions of this full group** over $\overline{\mathbb F}_p$. There is no identification across two different characteristics. The equation selects neither CM forms nor the [specific boundary pair](JointRemainderTraces.md#a-pair-that-survives-in-each-degree).

An absolutely irreducible CM comparison preserves an unordered pair of lines over $\overline{\mathbb F}_p$ and permutes them by its imaginary quadratic character $\chi$. Indeed, the CM self-twist gives trace zero at unramified inert primes. Chebotarev and Brauer–Nesbitt give the residual self-twist, since determinants agree and we compare irreducible representations. A nonzero intertwiner is invertible and nonscalar, and its square is scalar by Schur's lemma. Its two eigenspaces have the stated action for odd $p$. This also gives a criterion for any reference with such a quadratic self-twist. Scalar twists have no effect. A finite projective group preserving two lines has order prime to $p$ for odd $p$, since its index-at-most-two subgroup is in the multiplicative group of a finite field.

For the explicit mixed boundary $E_*:Y_0^2=X_0^3+24$ the two eigenlines come from the automorphism scaling $X_0$ by a primitive cube root of unity, with character $\chi_{-3}$. For each quartic boundary in [equation (5)](JointRemainderTraces.md#a-pair-that-survives-in-each-degree) use $[i]$ and $\chi_{-4}$. In the latter case every chosen isogeny commutes with the corresponding $[i]$ between source and target, by comparing pullbacks on differentials in characteristic zero. Galois transports $i$ to $i$ or $-i$. The reduced eigenvalues in either construction are distinct by the characteristic polynomial of the automorphism. For the quartic **forms** selected at infinitely many characteristics in the earlier proof, every fixed odd inert prime has eigenvalue zero because its trace vanishes modulo infinitely many different characteristics. Thus these forms too have the required self-twist. This argument does not infer CM from a finite set of traces.

## Poles and local tests

Use the two models and signs of the earlier comparison.

* In degree four put $I+\epsilon J=\pm T$, with $\epsilon=1$ for the height and $-1$ for a summand. Put $\omega^2=-\epsilon Cb$, $K=\mathbb Q(\omega)$, $u=Cz$, $h_\pm=u^2\pm Cw\omega$. On
  $$
     E_T:\quad Y_0^2=X_0^3+4u X_0^2+2h_+X_0
  $$
  one has $h_+h_-=C^3(\pm T)$ and $\Delta=2^9 h_+^2h_-$. At every odd $\ell\mid T$ the radicand is a nonzero square locally since it is $(u^2/(Cw))^2$ modulo $\ell$. At each place exactly one factor vanishes, as their sum is $2u^2$. In $c_4=16(16u^2-6h_+)$ the parentheses reduce to $16u^2$ or $4u^2$, both units. Hence there is a multiplicative pole of depth $v_\ell(T)$ or twice that depth, including at 3 or $p$. For even $T$, 2 splits or $K=\mathbb Q$, and [the dyadic calculation](MedianTarget.md#the-quartic-curve-at-2) gives $v_2(j)=8-k$ or $16-2k$ with $k=v_2(T)\ge p$, $p\mid k$.
* In degree six write $C=a c^3$ with $a$ cube-free and take $h=c z^2$ for the height, $h=-c z^2$ for a summand. Then $a h^3+bw^2=\pm T$. On
  $$
     E_T:\quad Y_0^2=X_0^3+3abh X_0+2ab^2 w
  $$
  one has $\Delta=-1728a^2 b^3(\pm T)$ and $j=1728 a h^3/(\pm T)$. At every $\ell\mid T$ this gives $v_\ell(j)=v_\ell(1728)-v_\ell(T)<0$. The [mixed local calculation](MixedOddTarget.md#the-signed-comparison-over-the-rationals) gives multiplicative reduction for $\ell\ge5$.

Thus all actual curves have a pole and are non-CM by integrality of CM $j$. This uses only the nonunit target and the actual valuations, with no prescribed prime. For either model an even target rules out **any** CM comparison. The same holds for a mixed target divisible by 3. The indicated pole depths are indivisible by $p$ at these places. After a splitting twist, Tate uniformization gives a nontrivial projective unipotent of order $p$ on inertia, unchanged by scalar adjustments. This includes a pure power of 2. [Tate calculation](MedianTarget.md#one-rational-comparison-at-a-time) · [Freitas–Siksek, Lemma 3.4](https://arxiv.org/pdf/1307.3162#page=10)

Here is the split versus nonsplit test for both models. At $p$ the local field of the curve is unramified, with good or multiplicative reduction by the [original conductor check](JointRemainderTraces.md#which-comparisons-an-equality-gives). Inertia acts projectively as on $E_T[p]$. If a pair of lines is preserved, multiplicative or ordinary reduction gives a projective inertia element of order $p-1$ with split eigenlines. Supersingular reduction gives the nonsplit Cartan on the torsion and hence projective order $p+1$. These are Tate uniformization and [Serre, §1.11, Propositions 11–12 and corollaries](https://static1.squarespace.com/static/57bf2a6de3df281593b7f57d/t/600db4f1676f6519410f71e9/1611511026377/serre_1972_translation.pdf#page=20). A nontrivial wild $p$-part would already rule out the pair. Since an element interchanging two lines has projective order two, the displayed element fixes both. Thus the pair is uniquely its eigenpair and its stabilizer over $\mathbb F_p$ is a split or nonsplit Cartan normalizer respectively. In particular conjugating over $\overline{\mathbb F}_p$ cannot evade the distinction.

In the nonsplit case $p\nmid T$, the curve has good supersingular reduction at $p$ and $\chi(p)=-1$. Indeed tame inertia preserves both lines, and a rational Frobenius conjugates its projective generator to its $p$th power, the inverse and distinct. It must interchange the lines. This reasoning also applies when $p$ is inert in $K$, since it uses rational projective Frobenius.

## The quartic comparison

For quadratic $K$ the actual $E_T$ is a strict $\mathbb Q$-curve of degree two. On a conjugate exchanging $h_+,h_-$ the quotient by $(0,0)$ has coefficients $-8u,8h_+$. Its identification with $E_T$ uses $\sqrt{-2}$. Thus $E_T$ is **defined over $K$** even when the isogenies require a larger field. In [the rational descent (5)–(7)](OddQuarticExponents.md#extending-the-action-to-the-rationals) the normalization and cochain are scalars. Projectivizing gives precisely $g\mapsto[\mu_g\circ g]$ in $\mathrm{PGL}_2(\mathbb F_p)$ on the original torsion, as in Le Fourn §1.1. Reversing a sign yields a twist or the conjugate degree-two quotient and preserves this projective class. Since there is no CM, two choices of nonzero isogeny are rationally proportional and the chosen prime-to-$p$ maps have the same projective action.

An isomorphism with the conjugate would give a degree-two endomorphism, impossible since endomorphism degrees are squares. This checks minimal degree. More generally an isogeny $\alpha:E_0\to E_T$ of degree $n$ from any elliptic curve over $\mathbb Q$ would make $\widehat\alpha\mu_g\,{}^g\alpha$ an endomorphism of the non-CM $E_0$ of degree $2n^2$ for $g$ acting nontrivially on $K$. This is impossible too, proving strictness over the algebraic closure.

* For $T=H$ the field is imaginary quadratic. Its absolute discriminant $D_K$ is at most $J_L$, and $p\nmid 2D_K$. By [Le Fourn's main theorem](https://arxiv.org/pdf/1212.4713#page=2) the projective image is all of $\mathrm{PGL}_2(\mathbb F_p)$ for $p>\max(2\cdot10^{13},50D_K^{1/4}\log D_K)$ under precisely these strictness, field and coprimality conditions. Our $B_0(L)$ suffices. Already his [Propositions 2.6 and 2.8](https://arxiv.org/pdf/1212.4713#page=14) rule out the two normalizers here by the pole. No CM reference can match.
* For a summand and $K=\mathbb Q$ the rational point $(0,0)$ of order two gives full linear image for $p>37$ by [Lemos, Theorem 1.3](https://arxiv.org/pdf/1808.03110#page=2). For a real quadratic $K$, Le Fourn's Proposition 2.6 still excludes the split case, since it applies to quadratic fields at $p>13$ prime to the degree. His imaginary quadratic nonsplit result does not apply. A CM comparison here would require an odd target and the nonsplit case just described. Its odd prime divisors satisfy the same signed congruence as in (1) below, allowing 3, since each splits in $K$ and has multiplicative depth divisible by $p$.

Consequently **at least one quartic comparison excludes every CM reference**. If $I$ is a summand, the height is a target. If $I=H$, it cannot be even since then $A=B=1$ and the two odd squares would sum to $2\bmod8$ instead of $0\bmod8$. So one target is even. This conclusion does not require the other form to have CM.

## The mixed comparison

For any one mixed CM match, [Furio–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780#page=3) makes the linear image **the full normalizer of a nonsplit Cartan**. Indeed the curve is rational and non-CM, $p>37$, and the other alternative $\mathrm{GL}_2(\mathbb F_p)$ cannot preserve the pair. The projective image is dihedral of order $2(p+1)$. This is an unconditional dichotomy. It supplies no uniform exclusion of its second case. By [Lemos, Theorems 1.3 and 1.4](https://arxiv.org/pdf/1808.03110#page=2) a match precludes any rational nontrivial cyclic isogeny or containment in a split Cartan normalizer at any other prime.

In this nonsplit case the same $p$ and character $\chi$ satisfy
$$
 (6p,T)=1,\qquad \chi(p)=-1,\qquad
       \ell\equiv\chi(\ell)\pmod p\quad\text{for every prime }\ell\mid T.       \tag{1}
$$
Indeed at each such $\ell$ the multiplicative depth is a multiple of $p$, so residual inertia vanishes and $\chi$ is unramified. Frobenius has eigenvalues $1,\ell$ up to a common sign. A member of the nonsplit torus with rational eigenvalues is scalar. Outside the torus the matrix interchanges the eigenlines and has trace zero. This gives (1) in the two cases, including nonsplit multiplicative reduction. [Earlier use of the Tate test](ComplementaryCubicPowers.md#an-exponent-restriction-from-the-two-factors)

For **two** CM matches, (1) and $AB\mid6$ force $A=B=1$. The remaining term $I$ is even, so $8\mid I$ and it cannot be the sum of the two odd squares. Interchange the targets and their labels if needed to write
$$
    U=H=x^2,\qquad V=y^2,\qquad x>y>0,\qquad
    I=x^2-y^2=a h^3,\qquad h=c z^2>0.
$$
Now $3\mid I$ by the unit squares modulo 3. The two curves use $h,-h$ respectively. Keep the genuine powers $x=X_0^r,\ y=Y_0^s$ with positive integer roots. For example (1) gives $x\equiv\chi_U(x)\bmod r$ by multiplication. Fermat then gives the same congruence on $X_0$. Taking the $r$th power lifts it one digit, giving
$$
             x\equiv\chi_U(x)\pmod{r^2},\qquad
             y\equiv\chi_V(y)\pmod{s^2}.                              \tag{2}
$$
These are necessary even when the characters differ. Each uses the primes and full power of its own target.

For more information on the characters, consider a curve with potentially good reduction at a rational prime $l\ne p$. We use the common finite inertia quotient $\Phi_l$ on prime-to-$l$ torsion. The action on torsion of order $n\ge3$ prime to $l$ is faithful on this quotient, whose order is the ramification degree needed for good reduction over the maximal unramified field. See [Serre's description via Serre–Tate](https://static1.squarespace.com/static/57bf2a6de3df281593b7f57d/t/600db4f1676f6519410f71e9/1611511026377/serre_1972_translation.pdf#page=51). Thus $12\mid |\Phi_l|v_l(\Delta)$ by the change of discriminant. Projectivizing at $p$ loses at most a central sign since the determinant on inertia is one.

* If $l\ge5$ divides $a$, put $i=v_l(a)=1$ or 2. Here $v_l(\Delta)=2i$, and good reduction is achieved by the scale $l^{i/6}$ on the short model (divide the coefficients by its fourth and sixth powers). The extension is tame. Projective inertia has order three since the discriminant forces the factor three and the linear inertia is cyclic of order dividing six in $\mathrm{SL}_2$, with any involution scalar. This inertia fixes the two lines. Frobenius acts on the order-three rotation by the $l$th power, giving $\chi(l)=(\frac{-3}{l})$. In particular $3\mid p+1$.
* Thus each character is unramified away from 2 and 3 by (1), the check at $p$, and good reduction elsewhere. If $3\nmid v_2(I)$, then $v_2(\Delta)=6+2v_2(a)$ is prime to three and reduction is potentially good since $j$ is integral at 2. Projective inertia again contains a rotation of order three. Its normal wild 2-subgroup lies in the rotation group since a reflection and its conjugate by a rotation of order three would generate that order-three subgroup. The tame quotient is cyclic and still contains the order-three rotation. It cannot contain a reflection acting by inversion. Thus $\chi$ is unramified at two as well. The only imaginary quadratic character unramified off 3 is $\chi_{-3}$.

In particular a pair with $3\nmid v_2(I)$ requires $\chi_U=\chi_V=\chi_{-3}$ and $r,s\equiv2\bmod3$. The possible quadratic fields from ramification support alone have square classes $-1,-2,-3,-6$. The [full dyadic argument](#which-mixed-cm-fields-can-persist) below handles the other depths.

### Both division fields from the same parameters

Put
$$
   \lambda=a(x+y),\qquad \mu=a(x-y),\qquad \lambda\mu=(a h)^3.
$$
Take real cube roots $u,v$ respectively, so $uv=a h$. The two cubics on the right of the mixed models, in target order, have real roots $-u+v$ and $-u-v$ by direct expansion. Their discriminants are $-108 a^2 x^2,-108 a^2 y^2$. If $\lambda$ is a cube both curves have rational 2-torsion and the CM comparisons are impossible. Otherwise each real root has degree three since $v=(a h/\lambda)u^2$ and $1,u,u^2$ are independent. Both 2-division fields are exactly
$$
                 \mathbb Q(\zeta_3,\sqrt[3]{\lambda}).               \tag{3}
$$
Sign changes on the square coordinate give the same fields.

For odd $l$, $v_l(x+y)$ is zero or $v_l(I)$ since $(x+y,x-y)=2$. At 2, writing $k=v_2(I)$, the two depths are 1 and $k-1$. As $v_l(a)\equiv v_l(I)\bmod3$, we get
$$
 \begin{aligned}
 3\mid v_l(\lambda)&\iff 3\mid v_l(I) &&(l\text{ odd}),\\
 3\mid v_2(\lambda)&\iff k\equiv2\bmod3 .
 \end{aligned}                                                       \tag{4}
$$
So $\lambda$ is a cube exactly when $a=4$. In all other cases the actual rational 2-isogeny criterion is unavailable on both sides. This does not assert that other rational isogenies exist or that a nonsplit match follows.

## The specific mixed boundary at three

Suppose in this square ordering that one of the comparisons is projectively equivalent to that of $E_*:Y_0^2=X_0^3+24$ at its label $p$. The following restrictions hold in particular when both comparisons are to this boundary. Every prime $l\ge5$ of $a$ is impossible by the order-three inertia above and good reduction of $E_*$ there. Thus $a$ and the class of $\lambda$ modulo cubes are supported on 2 and 3.

**The projective action at 3 detects the ramified 2-division field here.** Both curves have potentially good reduction at 3 since their $j$ are integral there. For either curve let $G$ be the projective inertia image on $p$-torsion, $H_2$ the inertia image on 2-torsion and $\Phi_3$ the common quotient above. The kernels of
$$
                 G\ \longleftarrow\ \Phi_3\ \longrightarrow\ H_2
$$
are 2-groups. On the left this is the scalar sign. On the right use the faithful action on 4-torsion and the kernel of reduction modulo 2. For a finite group $W$ write $O_2(W)$ for its largest normal 2-subgroup. Both $G/O_2(G)$ and $H_2/O_2(H_2)$ are canonically $\Phi_3/O_2(\Phi_3)$ as quotients **of the same inertia group**, by taking preimages.

Let $F=\mathbb Q_3^{\rm nr}$. For $E_*$ the 2-division field over $F$ is $F(\zeta_3,\sqrt[3]3)$ since $24=8\cdot3$. The quadratic is ramified and the cubic is Eisenstein, so $H_2=S_3$ and $O_2(H_2)=1$. By projective equivalence the actual $H_2$ has the same $S_3$ quotient. It is itself a subgroup of $S_3$ and hence has exactly the same kernel on inertia. In view of (3),
$$
                F(\zeta_3,\sqrt[3]{\lambda})
                    =F(\zeta_3,\sqrt[3]3).                           \tag{5}
$$
This step uses the full local inertia module at a bad prime. The earlier construction established compatibility at prescribed finite sets of good primes.

In $F(\zeta_3)^\times$ modulo cubes the classes of 2 and 3 are independent. Valuation detects 3 since its normalized depth is two. The polynomial $(t-1)^3-2$ is Eisenstein at 3 over $F$, so a cube root of 2 cannot lie in the quadratic extension. By (5) the class of $\lambda$ spans the line of 3. Indeed the two nontrivial eigenlines of the cyclic cubic action on the right are generated by $\sqrt[3]3$ and its square, and a nontrivial cube root on the left lies on one of them. Therefore $3\mid v_2(\lambda)$ and $3\nmid v_3(\lambda)$. Together with (4) this proves
$$
                 a\in\{12,36\},\qquad
                 v_2(I)\equiv2\bmod3,\qquad 3\nmid v_3(I).           \tag{6}
$$
In particular if the other reference also has CM, its character must now be $\chi_{-3}$ too. For both labels the reference $E_*$ at an inert characteristic really has full nonsplit normalizer image. The CM eigenalgebra is the nonsplit torus algebra, supersingularity follows from trace zero by the cube bijection, and by Serre §1.11 inertia gives the full torus. Complex conjugation interchanges the lines. Thus matching **image sizes** in the exceptional case would leave the global actions to compare.

### The third power and least height

In degree six $P_4(I)>L$ rules out a whole fourth power. By (6) any actual reduced label $f$ on $I$ is a prime at least five. Let $O,K$ be the odd and even members of $(x+y)/2,(x-y)/2$. They are coprime, $x=O+K,\ y=|O-K|$, and $4OK=I$. The actual $f$th power gives $O=v^f,\ K=2^{f-2}u^f$ with $(v,2u)=1$, allowing units. Now $v_2(K)=k-2$ is a positive multiple of three. If $3\mid O$, every depth of $K$ is divisible by three by (6) and the support restriction on $a$. Hence $O+K=x$ is a strictly smaller primitive three-power equality of nonunits since $O\ge3$, $K\ge8$ and $x<x^2$. This rules out that ordering for a **globally least** counterexample. Otherwise $3\mid K$ and
$$
       O \text{ is a }3f\text{th power},\qquad
       K=3^j t^3=2^{f-2}u^f,\quad j=1\text{ or }2 .
$$
Both signs of $O-K$ remain. This uses the whole power on $I$ and one on the height, in addition to the conditions on both odd labels in (1)–(2).

The [degree-six example (4)](JointRemainderTraces.md#a-pair-that-survives-in-each-degree) has $a=12$, $\lambda=24M^6$, $x=M^6+648N^6$, $y=M^6-648N^6>0$ and $3\mid K$. With $MN\ne0$ in those primitive specializations the global 2-division fields in (3) are both $\mathbb Q(\zeta_3,\sqrt[3]3)$, the boundary field. For two boundary matches one would need $x\equiv1\bmod r^2$ and $y\equiv1\bmod s^2$ by (2), as $3\nmid M$. In the earlier positive specializations the controlled term is a genuine power and the companions satisfy specified local tests, but their maximal global exponents are two. Indeed their two depth-two primes $Q_\pm$ are outside the tested places, prime to $6rs$, and divide the respective target discriminants exactly twice. Each supplies a projective unipotent of order the label by Tate uniformization. The positive controls themselves therefore fail the global CM matches. This argument cannot be transferred to the true targets, whose corresponding depths are divisible by the label.

## Which mixed CM fields can persist

Here both targets have CM matches, so keep the square ordering above. We refine the dyadic argument for $3\mid k$. At two the common $\Phi_2$ maps faithfully to the **linear** actions on both 3-torsion and $p$-torsion. Both determinants on inertia are one. In either action an involution must be $-1$, so the projective kernels are identical. We may compute projective inertia on 3-torsion via the four abscissae representing its four lines. For $h_0=h$ or $-h$, the monic division quartic is
$$
 Z^4+6a h_0 Z^2+8a w Z-3a^2 h_0^2 .
$$
This follows by setting the tangent doubling abscissa equal to $Z$.

* For $k\ge6$ divisible by three, $a$ is odd and $4\mid h_0$. Substitute $Z=2t$ and divide by 16. The monic integral quartic has constant derivative $a w=1$ modulo two. Hence all its roots are unramified and projective inertia is trivial. As before $\chi=\chi_{-3}$.
* For $k=3$ the whole power on $I$ must be a cube, so $a=1$ and $h_0=2n$ for odd signed $n$. Write $T=w^2+8n^3$, an odd square. For any partition of the roots into two pairs, denote their sums by $s_0,-s_0$, their products by $u_0,v_0$, and put $t_0=u_0+v_0$. Comparing coefficients gives
  $$
       (t_0-4n)^3=64T,\qquad s_0^2=t_0-12n .
  $$
  The three values $t_0$ are distinct since the difference for two partitions is a product of root differences. Over $\mathbb Q_2^{\rm nr}$ they are $4(n+\xi d_0)$ for $\xi^3=1$ and $d_0^3=T$, with $d_0\in\mathbb Z_2$ and $d_0\equiv1\bmod8$ by Hensel and $T\equiv1\bmod8$. Thus inertia fixes the three partitions. But $(s_0/2)^2=\xi d_0-2n$ is **not** a square in that unramified field. A square root there would reduce to $\xi^2$ modulo 2 and hence have square $\xi$ modulo 4. No pair sum is fixed. The kernel of the action of $S_4$ on the three partitions is the Klein four group, and each proper subgroup of that kernel preserves some individual pair. Consequently projective inertia is the full Klein four group. It cannot lie in the cyclic rotation group, so $\chi$ ramifies at two.

  At three, (4) gives $\lambda$ the class of 2 or 4 modulo cubes, since $I$ is a cube. Thus the inertia action on 2-torsion is $S_3$ by the Eisenstein calculation preceding (6). The quotient argument there makes $S_3$ a quotient of projective inertia on $p$-torsion too. Hence $\chi$ ramifies at three as well. This forces $\chi=\chi_{-24}$ of $\mathbb Q(\sqrt{-6})$, the only imaginary possibility. In particular this depth is impossible for the explicit $\chi_{-3}$ references even at a single such height.

**In a sequence with both labels escaping, depth three cannot persist for any CM pair.** Suppose otherwise and pass to fixed actual mixed newforms. These linear comparisons have trivial character. At each fixed prime away from $6$ the actual curves eventually have good reduction since $a=1$ and the target primes escape. Their integer traces lie in a finite Hasse interval, so congruence at unbounded characteristics makes the fixed eigenvalues rational integers. At 2 and 3 the models are minimal additive ($v_2(\Delta)=6$, $v_3(\Delta)=3$), and finite nontrivial inertia persists as in the [common good prime check](JointRemainderTraces.md#common-good-primes). At each prime the finite nontrivial inertia has determinant one and order prime to the label, hence no invariant line fixed pointwise. Both primes have level exponent at least two, hence coefficient zero. The Hecke relations give rationality of all coefficients. [Bad-level coefficients and Kraus's Lemma 1](FixedFreyTargets.md#exact-level-and-effective-removal-of-nonrational-forms)

Every $\chi_{-24}$-inert good prime has trace zero modulo infinitely many characteristics, hence exactly zero. By multiplicativity and the Hecke recurrence the form equals its quadratic twist by $\chi_{-24}$, even on coefficients supported at 2 or 3 since those vanish. By [Ribet and Schütt, Theorems 1.1 and 2.4](https://arxiv.org/pdf/math/0511228#page=2) this would be a rational-coefficient theta series of infinity type one over $\mathbb Q(\sqrt{-6})$. Its class group must have exponent dividing one, unconditionally. Yet a prime ideal of norm two exists by ramification and cannot be principal since $u^2+6v^2=2$ has no integer solution. This contradiction uses the **linear** lowered forms that the actual powers supply, even if the extra CM matches were only projective.

Thus for any simultaneous CM comparisons along the sequence, eventually $k>3$, both characters are $\chi_{-3}$ and $r,s\equiv2\bmod3$. The depth-three sequence argument supplies no numerical cutoff. The coefficient restriction (6) uses the particular boundary at 3 and does not automatically extend to a different CM reference.

## Remaining question

Neither the rational image dichotomy nor the two division fields exclude simultaneous exceptional images and the specified global actions for the remaining mixed data. A uniform surjectivity theorem for the rational non-CM curves here would exclude them. No such hypothesis is used. The quartic argument still allows a non-CM form on the height (or on the even target when $I=H$) and potentially a CM form on a real quadratic odd summand. In degree six a single CM match obeys (1), and with no CM condition on either form even two full linear images are consistent with this test. None of these possibilities is an existence result. These conclusions give no height bound for all sums with one controlled remainder. Isolated counterexamples and sequences losing either support bound remain outside the sequence argument.

## Verification

[BoundaryImages.lean](../lean/BoundaryImages.lean) checks the nonsquare degree, the quartic discriminant identity, both real cubic roots, the two depth equivalences (4), the cubic resolvent identity and dyadic substitution, and the lift of a signed power congruence by one digit. The image theorems, local inertia arguments, transfer to the global comparison and descent are written proofs.

~~~sh
lake env lean lean/BoundaryImages.lean
lake env lean lean/JointRemainderTraces.lean
lake env lean lean/MedianTarget.lean
lake env lean lean/MixedOddTarget.lean
lake env lean lean/QuarticInertia.lean
lake env lean lean/OddQuarticExponents.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
~~~
