# A global period test for a full point field

Let $A^r+B^s=C^u$ be a hypothetical primitive positive equality with bases greater than one. Put $t=A^r/C^u$. Each exponent is $4$ or an odd prime. Assume the triple contains at least two distinct exponents and has maximum at least seven. The marked three-point cover then has geometric group $G=\mathrm{PSL}_2(\mathbb F_q)$, where $q$ is the least prime congruent to $1$ modulo $2\operatorname{lcm}(r,s,u)$. Write $d=q(q^2-1)/2$. The following tests concern a candidate field with **full** specialized image. The support of $ABC$ is unrestricted. [Cover construction](LiftedPointHeight.md) · [Group calculation](DeckOrbitHeights.md#when-the-right-base-is-a-prime-power)

**Field exclusion.** Let $J$ be the Jacobian of the untwisted cover over the labelled field $K$, and $L/K$ a descended candidate. Suppose $J(L)[q]=J(K)[q]$. A degree-one class on the candidate twist forces both of the following.

* For each subgroup $S$ of order $q$ in $\operatorname{Gal}(L/K)$, the rank of $J(L)$ exceeds that of $J(L^S)$ by at least $(q-1)^2/2$.
* For every prime $\lambda\nmid d$, the ordinary $\lambda$-Selmer group of $J/L$, with its arithmetic and deck actions, admits a nonzero map from the labelled augmentation module in (3) below.

Failure of either condition proves that $q$ divides the period over $K$, and so excludes a rational point over $F_0$. The rank criterion works for both labels. The Selmer criterion can be checked for each label by finite linear algebra once the indicated finite groups and actions are computed. An actual point forces the larger rank increment $d-1$ over $K$ outside a computable finite set of parameters for the cover, even if $J$ gains $q$-torsion.

## The twist and its marking

Write $X_0/F_0$ for the based, unlabelled cover, $P_*\in X_0(F_0)$ for the mark above the **parameter** $2$, and $X=X_{0,K}$. The field $F_0$ is the compositum of the maximal real prime cyclotomic fields for the distinct odd exponents, with $\sqrt2$ adjoined if the number of fourth powers is odd. The deck action on $X$ is on the right. Its arithmetic action $\alpha$ over $F_0$ factors through $\operatorname{Gal}(K/F_0)$. Take a full $L/K$, unramified away from $2d$, with $L/F_0$ Galois and the same outer action as $\alpha$. Fix one identification $\rho:H=\operatorname{Gal}(L/K)\simeq G$. Transport conjugation on $H$ to an action $\beta$ of $\Gamma_{F_0}$. The centre of $G$ is trivial, so $\beta_\gamma=\operatorname{Int}(z_\gamma)\alpha_\gamma$ determines the cocycle $z$ uniquely. Its restriction over $K$ is $\rho$. [Descent and outer action](ConjugateFrobenius.md#the-descent-forced-by-rationality)

The twist $T_\rho/F_0$ has geometric curve $X_{\overline K}$ and descent action $P\mapsto(\gamma P)\cdot z_\gamma^{-1}$. A point over an unramified parameter $t$ is fixed precisely when its original orbit obeys $\gamma P=P\cdot z_\gamma$. Inner changes of $\rho$ change the choice of sheet. There are two identifications modulo inner automorphism since $\operatorname{Out}G$ has order two. Full image makes them inequivalent as twists over the identity of the target. A field exclusion must cover both.

Over $L$ the mark still gives a point. Over $K$ its twisted fibre is one closed point of degree $d$ with residue field $L$, since $H$ acts regularly. The fibre also has degree $d$ and is transitive over $F_0$. Its divisor and the reduced boundary divisors of degrees $d/r,d/s,d/u$ give upper bounds on the index. The period is the least positive degree of a Galois-invariant geometric divisor class. Such a class may have a Brauer obstruction to representation by a rational divisor. All degree-one tests below apply to the class itself.

## The order-\(q\) obstruction

Choose $S=\langle\sigma\rangle\subset H$ of order $q$ and put $E=L^S$. Let $g$ be the deck map $P\mapsto P\cdot\rho(\sigma)^{-1}$. It acts freely, since the only nontrivial geometric stabilizers have orders $r,s,u$, all prime to $q$. Every $g$-invariant geometric line-bundle class has degree divisible by $q$. Indeed, an isomorphism from its pullback to itself has $q$-fold composite a scalar. Rescaling by a $q$-th root gives cyclic descent data. The line bundle descends through the étale quotient of degree $q$. This proves divisibility for invariant **classes**, including those initially given without an invariant divisor. [Goldstein–Guralnick–Joyner, Theorem 3.5](https://arxiv.org/pdf/math/0407036#page=4)

Put $D_*=[P_*]$, $a=gD_*-D_*\in J(K)$, $M=J(L)$, and $\tau=g\sigma$ on $M$. The two ordinary actions commute. The $q$-part of the period over $K$ is nontrivial exactly when
\[
       [a]\ne0\quad\text{in}\quad
       \ker(1+\tau+\cdots+\tau^{q-1}:M\to M)/(1-\tau)M.                    \tag{1}
\]
In fact an $E$-rational degree-one class on the twist is precisely $D_*+x$ with $x\in M$ and $(1-\tau)x=a$. The norm of $a$ telescopes to zero. The quotient is finite and killed by $q$, since $M$ is finitely generated and $q-(1+\cdots+\tau^{q-1})$ is divisible by $1-\tau$. The torsor splits over $L$. Restriction to $E$ detects its $q$-part over $K$ by restriction and corestriction, since $[E:K]=d/q$ is prime to $q$. These claims concern the period over $K$. A vanishing restriction leaves other obstructions over $F_0$ possible.

For the pure deck action $g$ the class of $a$ in the corresponding quotient of $J(K)$ has **exact order $q$**. A coboundary would give a $g$-invariant degree-one class, which the étale quotient precludes. The arithmetic action $\sigma$ in (1) is the possible cancellation.

There is a finite one-sided computation directly on (1). Choose $b\ge0$ such that $q^b$ kills the $q$-primary torsion of $M$, and set $n=q^{b+1}$. The $q$-part of the order of $J$ over the residue field of one good place of $L$ away from $q$ gives such a bound by reduction. The group in (1) injects into $(M/nM)/(1-\tau)(M/nM)$. Indeed, if a norm-zero element is $(1-\tau)x+n y$, then $nN_\tau y=0$ and $N_\tau(q^b y)=0$. Consequently $ny\in(1-\tau)M$. Under Kummer, a nonzero image
\[
   \delta_n(a)\quad\bmod (1-\tau)\operatorname{Sel}_n(J/L)                  \tag{2}
\]
excludes this labelled candidate. Both deck maps and field automorphisms act on Kummer classes and preserve the local Selmer conditions, with field automorphisms permuting the places of $L$. The Selmer group is finite and computable in principle from equations. Replacing $M/nM$ by Selmer can enlarge the coboundaries. Reducing the cocycle modulo an integer coprime to $q$ always kills its class, since $q$ then acts invertibly on the coefficients. Projecting deck differences to an abelian group on which the entire deck group acts trivially also always gives zero. Indeed $h\mapsto D_*\cdot h-D_*$ becomes a homomorphism there and $G$ is perfect. Neither vanishing supplies a degree-one class. [Bruin–Poonen–Stoll, §1 and Appendix A](https://math.mit.edu/~poonen/papers/genus3.pdf) · [Serre–Tate, §2](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf)

## What can cancel the geometric class

Let $I_R=\ker(R[G]\xrightarrow{\mathrm{aug}}R)$ for $R=\mathbb Z,\mathbb Q$ or $\mathbb F_\lambda$. Give it the commuting arithmetic left multiplication by $\rho(H)$ and geometric right multiplication by $G$. An invariant class $D$ on $T_{\rho,K}$ of any degree prime to $q$ becomes an $L$-rational class on $X$ with $\gamma D=D\cdot\rho(\gamma)$ for $\gamma\in H$. Its orbit gives an equivariant map
\[
        I_{\mathbb Z}\longrightarrow M,\qquad
                    \sum_h n_h h\longmapsto\sum_h n_h(D\cdot h).
\]
Assume $J(L)[q]=J(K)[q]$. Then $H$ fixes all the $q$-primary torsion of $M$. If $qx$ is fixed, $\gamma\mapsto\gamma x-x$ is a homomorphism to the fixed $q$-torsion and vanishes by perfection. Induct on the order. A sufficient finite field test is $L\not\subseteq K(J[q])$, since $L/K$ is simple Galois and then the intersection is $K$. In the containment case one can still compare $J(L)[q]$ and $J(K)[q]$ inside the division field.

The orbital map must have positive rank. Otherwise its image is finite. The $q$-primary component of the arithmetic cocycle $\gamma D-D$ is then a homomorphism to fixed torsion and vanishes. For $\gamma=\sigma$, the order $v$ of $D\cdot\rho(\sigma)-D$ would be prime to $q$. But $vD$ would be fixed by the free geometric subgroup and have degree prime to $q$.

This gives a test with coefficients away from $d$ that still sees the group actions. For every prime $\lambda\nmid d$ a necessary condition is
\[
 \operatorname{Hom}_{\mathbb F_\lambda[H\times G^{\rm op}]}
             (I_{\mathbb F_\lambda},\operatorname{Sel}_\lambda(J/L))\ne0.     \tag{3}
\]
To see it, pass to the torsion-free lattice $\Lambda=M/M_{\rm tors}$. Divide the nonzero orbital map into $\Lambda$ by the largest common power of $\lambda$ in its image. Reduction gives a nonzero equivariant map $I_{\mathbb F_\lambda}\to\Lambda/\lambda\Lambda$. The surjection $M/\lambda M\to\Lambda/\lambda\Lambda$ splits equivariantly by averaging, since $\lambda\nmid d^2$. Kummer embeds $M/\lambda M$ equivariantly into Selmer. This proves (3) for every degree prime to $q$, so a missing summand proves the asserted period **lower** bound. Checking (3) amounts to solving linear equations intertwining generators of the two actions.

For the numerical bound let $V$ be the rational image of the orbital map. Neither copy of $G$ has invariants in $V$, as $V$ is a semisimple quotient of the augmentation ideal with its two regular actions. A Sylow $q$-subgroup of either copy normally generates it. On $V_\mathbb C$ choose a nontrivial arithmetic Sylow character. Its space is stable under the deck group, so some deck Sylow character occurring there is also nontrivial. In each copy, diagonal matrices independently conjugate the unipotent parameter by all nonzero squares of $\mathbb F_q$. The simultaneous character exponents therefore contain a rectangle of $((q-1)/2)^2$ pairs. Rationality of $V$ gives a second disjoint rectangle by applying a common nonsquare automorphism of $\mathbb Q(\zeta_q)$. All these weights are nontrivial on $S$. Since $(M\otimes\mathbb Q)^S=J(E)\otimes\mathbb Q$, they give the claimed rank increment over $E$.

## The stronger test supplied by an actual point

Given the marked cover, one can compute a finite set $Z_\pi$ of parameters, independent of $L$, outside which every full point field obeys
\[
 \operatorname{rank}J(L)-\operatorname{rank}J(K)\ge d-1,\qquad
 \operatorname{rank}J(L)-\operatorname{rank}J(E)\ge d-d/q.                   \tag{4}
\]
Here the rational orbital map for an actual point is injective on the **entire** augmentation ideal. Its kernel is a two-sided ideal. To test each nontrivial rational simple block choose its central idempotent, clear denominators and write the resulting element as $\sum_h c_hh$. The map $f:X\to J$, $P\mapsto\sum_h c_h[P\cdot h]$, is nonconstant whenever the block acts nontrivially on $J$, since differences of points generate $J$.

Every nontrivial block does act. Write $\eta=1/r+1/s+1/u$. Lift the cell decomposition of the sphere by two faces and three edges with vertices at the three branch points. In the complex representation ring this gives $H^1(X)=2\mathbf1+\mathbb C[G]-\sum_{i=1}^3\mathbb C[G/I_i]$, with $I_i$ the three inertia groups. All their nonidentity elements are split semisimple by construction. For each nontrivial irreducible character $\chi$ the split semisimple column gives $|\chi(h)|/\chi(1)\le 2/(q-1)$ on these elements. Thus the multiplicity of $\chi$ divided by $\chi(1)$ is at least $1-\eta-2(3-\eta)/(q-1)>0$, using $\eta\le17/21$ and $q\ge43$. Since $H^1(X)=H^1(J)$, every chosen idempotent acts nontrivially. [Böhmler–Farrell–Lassueur, §2.5, Table 1](https://publications.mfo.de/bitstream/handle/mfo/3916/OWP2022_02.pdf?sequence=1#page=12)

Choose two good places $v_1,v_2$ of $K$ of distinct residue characteristics. Let $N$ be the product of $\#J(k_{v_i}^{(j)})$ over $i=1,2$ and $1\le j\le d$, where the superscript denotes residue field extension degree. Reduction injects torsion of order prime to the residue characteristic, so $N$ kills all torsion over every extension of $K$ of degree at most $d$. Take $Z_\pi$ to be the union of the projections $\pi(([N]\circ f)^{-1}(0))$ for the finitely many blocks. These are computable zero-dimensional fibres from equations for the marked cover and its Jacobian. For a full point outside $Z_\pi$, each block therefore has nontorsion image. Simplicity of each block as a two-sided ideal gives injectivity. Arithmetic acts regularly on $\mathbb Q[G]$. Its augmentation has zero $H$-invariants and $d/q-1$ dimensions of $S$-invariants, proving (4). At a rational parameter in $Z_\pi$ the three powers can be checked directly in its reduced fraction.

In this range (3) strengthens to an **injection** of the entire labelled $I_{\mathbb F_\lambda}$ into Selmer. Saturate the orbital copy of $I_{\mathbb Z}$ in $\Lambda$, with finite quotient $C'$ between the two lattices. Their reductions modulo $\lambda$ have the same composition factors. The kernel and cokernel of the reduction map are $C'[\lambda]$ and $C'/\lambda C'$, which have the same composition factors by multiplication by $\lambda$ on $C'$. Since $\lambda\nmid d$, both lattice reductions are semisimple and hence isomorphic. The saturated lattice injects modulo $\lambda$ into $\Lambda/\lambda\Lambda$ and the lifting argument for (3) applies. A missing constituent with its required multiplicity therefore reduces this candidate to the explicit finite test on $Z_\pi$, even in the torsion-field case.

**Remaining arithmetic.** For a twist with points at every completion of $F_0$, a nonzero class in (1) detects a global obstruction to degree one. Full image alone permits (1) to vanish. For example, the rational full specializations constructed in the common-parameter test have a point on their own twist, and their extra ramification at a good prime disqualifies them as Beal fields. Numerical or module Selmer upper bounds for the surviving fields have not been established here. No individually specified, everywhere locally soluble candidate is excluded in this calculation. The same arithmetic input remains in the dyadic index-one case with all outside primes small relative to both left exponents. Equations (1)–(4) cover repeated exponents and every placement of $4$ in the stated mixed full-image range. Lower mixed signatures or proper specialized groups require their own group action. Equal exponents are covered by Fermat's Last Theorem. Fixed-signature finiteness does not determine these Selmer groups or remove the exceptional parameters across signatures. [Full rational specializations with extra ramification](ConjugateFrobenius.md#which-candidate-fields-large-primes-distinguish)

The geometry, degree, descent and representation arguments are written proofs. Six Lean lemmas check the cyclic norm identity, reduction modulo the torsion bound, additive displacements, the projection with trivial deck action, the two disjoint character rectangles and the multiplicity inequality. [Lean certificates](ThreePowers.lean)
