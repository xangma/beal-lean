# The same 2-division field on both mixed targets

[Question and answer](../research/results/covers.md#shared-two-division-field-in-the-mixed-comparison) · [Effective transfer](../research/results/division.md#effective-transfer-and-irreducibility-of-the-mixed-two-torsion) · [Odd cube](../research/results/division.md#two-large-labels-off-an-odd-cube)

**Both actual curves have the same 2-division field.** For sufficiently large companion labels the common action is irreducible, and every rational elliptic curve in either of the two lowered isogeny classes has exactly this field. The threshold below is effective and no CM hypothesis is needed. In the reducible case parity of the traces alone would lose the quadratic field. The proof uses group orders modulo four and bad reduction to eliminate that case.

## Inputs and range

Start at any height with a primitive positive sum $X+Y=H$ of three nonunit powers with independent reduced labels, meaning 4 or an odd prime. Choose a term $I$, call the others $U,V$ with $U$ odd, and write
$$
 I=a h^3,\qquad U=A x^2,\qquad V=B y^2,\qquad
 A x^2-\delta B y^2=\sigma I.
$$
All coordinates are positive integers, $a$ cube-free and $A,B$ squarefree. In order of height $I,U,V$ take $(\delta,\sigma)=(-1,1),(1,1),(1,-1)$. Write $P_j(T)$ for the largest prime $\ell$ with $j\nmid v_\ell(T)$, or 1 if absent.

The field identity requires only this signed equation. For quantitative transfer suppose
$$
 L\ge\max(5,P_3(I),P_2(U),P_2(V)).
 \tag{1}
$$
At a fixed $L$ this is an extra hypothesis. In particular it holds on the [degree-six branch](OneRemainder.md#what-must-escape-together) with $P_2(XYH)\le L$ and $P_3(I)\le L<P_4(I)$. There $I=Cz^6$, $C=a c^3$ and $h=c z^2$. Condition (1) by itself allows arbitrary odd multiplicities on $I$ above $L$ provided they are divisible by three.

Use the following deliberately generous integer constants with products over primes.
$$
 S=\prod_{\ell\le L}\ell,\quad
 M=2^8 3^5\prod_{5\le\ell\le L}\ell^2,\quad
 W=S^{504\cdot12577},\qquad B_2(L)=(4W)^{M^2}.
 \tag{2}
$$
If $U,V$ have actual labels $r,s>B_2(L)$, the transfer and irreducibility assertions apply **to this one sum**. For the stated degree-six branch with heights tending to infinity, the [bounded companion theorem](OneRemainder.md#when-a-companion-supplies-a-bound) forces both least labels to tend to infinity. The threshold is then met eventually. No bound on the height at which this happens is claimed.

## Signed Cardano factors

Use the rational [mixed curves](JointRemainderTraces.md#which-comparisons-an-equality-gives) with $I$ first. Their 2-torsion cubics are
$$
 f_U(Z)=Z^3+3a B\delta\sigma h Z+2a B^2 y,\qquad
 f_V(Z)=Z^3-3a A\sigma h Z+2a A^2 x.
$$
Indeed $\delta\sigma I+B y^2=\delta U$ and $-\sigma I+A x^2=\delta V$. The signs of $x,y$ in the constant terms can be reversed independently by twisting by $-1$, including the required [multiplicative choice at two](MedianTarget.md#the-mixed-curve-at-2). Every quadratic twist acts identically on 2-torsion.

Put $t=\delta AB$, choose $\rho^2=t$, and set $K=\mathbb Q(\rho)$, including $K=\mathbb Q$ for $t=1$ with $\rho=1$. The two factors $\theta_\pm=Ax\pm\rho y$ have product $A\sigma I$. Put
$$
 \lambda=-aA\theta_-,\qquad u^3=\lambda,\quad v^3=-aA\theta_+,\quad
 uv=aA\sigma h,\qquad m=-\rho/A .
$$
The product condition is consistent. With $\zeta$ a primitive cube root of unity set $u_i=\zeta^i u,\ v_i=\zeta^{-i}v$ for $i\bmod3$. Then
$$
 Z_{V,i}=u_i+v_i,\qquad Z_{U,i}=m(u_i-v_i).                 \tag{3}
$$
These are the respective roots since $m^2 A=\delta B$ and $m^3 A\rho=-B^2$. In each triple the roots are distinct. The cubics have discriminants $-3t(6a B x)^2$ and $-3t(6a A y)^2$ in $U,V$ order. Under Galois the pairs $(u_i,v_i)$ permute, with their entries interchanged precisely in the construction for $\rho\mapsto-\rho$ (in which case $m$ changes sign). Hence the **same permutation** acts in (3). This gives an isomorphism on 2-torsion since any bijection of the three nonzero vectors extends linearly.

Write $F$ for the shared 2-division field. The mod-two actions are reducible, equivalently each curve has a rational 2-point, exactly when $\lambda\in K^{\times3}$. If a cube, all roots are in the extension $K(\zeta)$ of 2-power degree and there is a fixed root. In this case $F=\mathbb Q(\sqrt{-3t})$, possibly trivial. Otherwise the obstruction remains in $K(\zeta)$ since the extension over $K$ has degree at most two. Over $K(\zeta)$ adjoining $u$ gives a 3-cycle on both triples. The irreducible group is $C_3$ if $t=-3$, and $S_3$ otherwise. Irreducibility here is over $\mathbb F_2$.

### A finite list

Under (1), $F$ is unramified outside $S$. At $\ell>L$ each curve is good away from its target primes. At a target prime the multiplicative discriminant depth is the full depth of the target, even by (1). The splitting twist is unramified and the square root of the Tate parameter is unramified since the residue characteristic is odd. This proves the assertion, including when a target prime is one of the original labels.

For instance $[F:\mathbb Q]\le6$ and $|\operatorname{disc} F|\le S^{18}$. For degree $n$ use the [different bound](LiftedPointHeight.md) $v_\ell(\operatorname{disc})\le n(1+\lfloor\log_2 n\rfloor)$ from the local Eisenstein derivative, summing with residue degrees. To list the possibilities, include all quadratic fields supported on $S$ and the trivial field. An irreducible cubic subfield generated by a root has discriminant at most $S^6$ by the same bound. Put $R=2S^2$. In its archimedean lattice use $|\operatorname{Tr}| \le 1/2$ and bound two coordinates by $R$ (two real embeddings, or real and imaginary parts of the complex one). This symmetric convex body has volume $4R^2$ exceeding eight times the covolume, which is at most $S^3$. [Minkowski](https://math.mit.edu/classes/18.785/2021fa/LectureNotes14.pdf#page=5) gives a nonzero trace-zero integer, necessarily a generator, with all conjugates bounded by $3R$. Thus include splitting fields of $Z^3+d Z+e$ for $|d|\le27R^2,\ |e|\le27R^3$.

In the degree-six templates one gets **one field per template** without a discriminant search. In the [nonsplit parametrization](OneRemainder.md#quadratic-factors), $\theta_+=\alpha(\gamma^2/h_0)^3$ and $\theta_-$ is its conjugate. The multiplier $h_0=1$ or 2 is retained. In the [split parametrization](OneRemainder.md#rational-factors), $\theta_+=h_1 c_+ M_1^6,\ \theta_-=\sigma h_1 c_-N_1^6$ with $h_1=1$ or 2. Remove these cubes from the radicands of $u,v$ in (3). The removed cube roots belong to $K$, are interchanged in the nonsplit case and are rational in the split case. Their product scales $uv$ by exactly the required rational factor. Thus the action on the **indices** in (3) is fixed, even if evaluating the forms at a convenient boundary would give a singular model. The [earlier count](OneRemainder.md#recovery-and-scope) gives at most $72\cdot6^{2\pi(L)+1}$ possibilities in this range.

## The two linear comparisons

Assume (1) and $r,s>B_2(L)$. Apply the [rational level calculation](MedianTarget.md#one-rational-comparison-at-a-time) at $p=r,s$ separately, writing $T=U,V$ respectively. Its hypotheses use $p>\max(163,L)$, the signed inputs, pairwise coprimality, and the true $p$th power on $T$. The odd primes dividing $T$ above three are multiplicative of depth divisible by $p$, including the characteristic if present. Otherwise there is good reduction at $p$. Mazur, modularity and weight-two lowering give a **linear** residual comparison with a newform $g_T$ of trivial character and level $n\mid M$. At 2 or 3 on $T$ the pole depths $v_2(T)-6$ or $v_3(T)-3$ are indivisible by $p$, so these primes remain. All additive potentially good places at $2,3$ and the coefficient primes above three retain nontrivial inertia by the [original inertia check](JointRemainderTraces.md#common-good-primes). That check allows $A,B$ supported through $L$ since at any new prime of the square coefficient the discriminant depth is three, with integral $j$.

At every prime $l\le W$ off the level the eigenvalue is congruent to an integer, either the actual good trace or $\pm(l+1)$ at removed multiplicative reduction. Indeed $p>W$. By the [weight-two bound](OddQuarticExponents.md#a-nonzero-trace-difference-at-the-target-divisor) every conjugate of the difference has absolute value at most $4W$. The degree is at most $\dim S_2(\Gamma_0(n))\le M^2$ by the weight-two [Sturm bound](https://www.lmfdb.org/knowledge/show/cmf.sturm_bound). A nonzero norm would be divisible by $p$, contradicting (2). Therefore the traces agree **as integers** and the removed alternative in this range is impossible by Hasse. In particular no prime in $[5,W]$ divides either target, so $AB\mid6$.

Bad-level coefficients at primes are $0,\pm1$ for trivial character. Since $M^2\le W$, the Hecke relations and Sturm bound now give rationality of every coefficient by comparison with each conjugate. [Earlier rationality argument](FixedFreyTargets.md#exact-level-and-effective-removal-of-nonrational-forms) · [Eichler–Shimura over $\mathbb Q$, Theorem 8](https://arxiv.org/pdf/1307.3162#page=8)

Consequently there is a rational elliptic curve $F_T$ of conductor $n$ giving the same eigenvalues. We can take **any** curve in that isogeny class. Its residual action at $p$ is isomorphic to the actual one by absolute irreducibility and the equality of characteristic polynomials away from the bad primes (Chebotarev and Brauer–Nesbitt). In particular each prime $L<l\le W$ is good for both models with
$$
                  \#F_T(\mathbb F_l)=\#E_T(\mathbb F_l).           \tag{4}
$$
Here $E_T$ denotes the actual mixed curve with its chosen sign. There is no need to equate the two labels or twist one comparison into the other.

### Why a finite bound suffices for the field test

For a fixed target take the compositum of $F$, $\mathbb Q(F_T[2])$ and $\mathbb Q(\sqrt S)$. Its degree is at most $6\cdot6\cdot2=72$ and its ramification set is exactly the primes through $L$, by good reduction of $F_T$ outside $S$ and the even squarefree radicand $S$. The different bound above gives absolute discriminant at most $S^{504}$. By [Ahn–Kwon, Theorem 1.1](https://www.numdam.org/article/AIF_2019__69_3_1411_0.pdf#page=4), every conjugacy class is represented by a prime $L<l\le W$. We also use this argument with up to three quadratic fields unramified outside $S$ in place of the two division fields, still adjoining $\sqrt S$. These are bounds only. No primes up to $W$ need to be enumerated.

For an odd good prime the order is odd exactly when Frobenius permutes the three roots as a 3-cycle. Thus by (4) the subsets acting as 3-cycles on the two triples coincide in the joint Galois group. If nonempty, each root action has image $C_3$ or $S_3$. In either group the set of the two 3-cycles has trivial stabilizer under left translation. Its preimage therefore has stabilizer precisely the kernel of the root action. This proves
$$
                \mathbb Q(F_U[2])=F=\mathbb Q(F_V[2])               \tag{5}
$$
in the irreducible case, as subfields of the same algebraic closure. The actions are isomorphic, since the automorphisms of each image are realized by permutations of the three roots.

### The reducible ambiguity

An empty subset gives only a rational 2-point on each $F_T$. The representations then have trivial semisimplification, regardless of their quadratic extension classes. We need more than parity.

Choose a rational 2-point and write its model as $Z_1^2=Z(Z^2+d Z+c)$ with the point at zero. The 2-division fields on the model and its [degree-two quotient](OddQuarticExponents.md#extending-the-action-to-the-rationals) are
$$
             K_1=\mathbb Q(\sqrt{d^2-4c}),\qquad K_2=\mathbb Q(\sqrt c).
$$
At odd good primes the group order is divisible by four exactly when at least one field splits completely. Indeed full rational 2-torsion on either reduction suffices. Conversely, if the original reduction has a unique rational 2-point and order divisible by four, an order-four point maps to a rational 2-point distinct from the dual kernel since the composite is doubling. This proves the assertion including primes where an arbitrary chosen equation is nonminimal.

Whenever $l$ splits in $F$, the actual group order is divisible by four. Hence **one of $K_1,K_2$ is contained in $F$**. Otherwise over $F$ the two quadratic characters are nontrivial and some element is negative on both, since two proper subgroups cannot cover a group. Apply the quadratic version of the finite bound to $F,K_1,K_2$ and use (4). This contradicts the divisibility just proved. Thus one may choose a comparison within the rational isogeny class with 2-field contained in $F$. This statement alone permits the trivial field.

## Irreducibility forced by the two targets

Suppose $\lambda$ is a cube in $K$. Each odd $l\mid I$ misses $2ABxy$. In the quadratic case $t\equiv (Ax/y)^2\bmod l$ so it splits, and only one of $\theta_+,\theta_-$ vanishes at either place. Hence at one place the depth of $\lambda$ is $v_l(a)$ and at the other it is $v_l(a)+v_l(I)$. In the rational split case the depth is one of the same two numbers. Modulo three these possibilities are $v_l(I)$ or $2v_l(I)$. Thus **every odd prime on $I$ has multiplicity divisible by three**. The two parities now give different contradictions.

### Odd controlled term

Here $a=1$, and $V$ is even since $U$ is odd. The lowered curve $F_V$ has good reduction outside $2,3$. Its $j$ has a pole at 2. Indeed the actual projective inertia there contains an element of order $s$ by the [even-target calculation](MedianTarget.md#the-mixed-curve-at-2), impossible for potentially good reduction since finite inertia in that case embeds into the action on 3-torsion of order dividing 48. See [Serre–Tate's common inertia quotient as recalled by Serre](https://static1.squarespace.com/static/57bf2a6de3df281593b7f57d/t/600db4f1676f6519410f71e9/1611511026377/serre_1972_translation.pdf#page=51).

No rational elliptic curve with these properties can have a rational 2-point. In the preceding notation $d=0$ would give $j=1728$. Otherwise put $w=4c/d^2$, so
$$
             j=64(4-3w)^3/(w^2(1-w)).
$$
A pole at 2 implies either $v_2(w)\ge3$ or $v_2(1-w)\ge3$. Indeed, negative $v_2(w)$ gives depth six for $j$, and depths one or two cannot give a pole either. Thus $1-w$ or $w$ is a dyadic square. One of $K_1,K_2$ splits at 2 and is therefore trivial, because both are unramified outside $2,3$ and only 1 among $\pm1,\pm2,\pm3,\pm6$ is a dyadic square. One curve in this rational isogeny class now has full rational 2-torsion. Its $j$ still has a pole at two by the same residual inertia.

Scale the two gaps between its three ordered roots to coprime positive integers $u,v$. Then
$$
 j=\frac{256(u^2+uv+v^2)^3}{u^2 v^2 (u+v)^2}.
$$
The odd primes of $uv(u+v)$ are poles, so only 3 is allowed. The even member must have depth at least five for a pole at two. This forces $|2^i-3^j|=1$ with $i\ge5$ and $j>0$ by coprimality. Modulo eight $3^j$ must be 1 and $j$ even. The factors $3^{j/2}\pm1$ would be two positive powers of two differing by two, giving only $i=3$. This proves the contradiction.

### Even controlled term

Here $8\mid I$ and $AB\mid6$ imply $A=B=1$ and $\delta=1$ by the [odd residues modulo eight](OneRemainder.md#what-must-escape-together). Indeed at most one square class is 3. A sum cannot give zero and a difference requires equal classes. Thus $F=\mathbb Q(\sqrt{-3})$. The depths of $x\pm y$ at two are $1,k-1$ for $k=v_2(I)$. The cube condition on $\lambda$ gives $k\equiv2\bmod3$ and therefore $a=4$ by the odd-prime result. [Earlier square-pair calculation](BoundaryImages.md#both-division-fields-from-the-same-parameters)

Select a target $T$ prime to 3, which exists by coprimality. Its comparison has good reduction outside 2 and 3. The actual curve has integral local $j$ at both of these primes and discriminant depths $10,3$ respectively. If $\Phi$ is the linear inertia image on $p$-torsion, $12\mid |\Phi|v_l(\Delta)$ at each prime by the same common inertia theorem and the discriminant change at good reduction. Hence the respective inertia orders are divisible by 3 and by 4. A potentially multiplicative curve has inertia order dividing $2p$ there, by the Tate description up to a quadratic twist. Thus every comparison in this isogeny class has integral $j$ everywhere.

Select the representative with 2-field contained in $\mathbb Q(\sqrt{-3})$ supplied by the modulo-four test. For full rational 2-torsion, integrality forces all three gaps $u,v,u+v$ in the preceding formula to be powers of two and hence $u=v=1$, giving $j=1728$. In the quadratic case $d^2-4c=-3e^2$ with $e\in\mathbb Q^\times$. Write $d/e=u/v$ in lowest terms, $v>0$. The same invariant is
$$
                 j=-\frac{64(u^2-9v^2)^3}{3v^2(u^2+3v^2)^2}.
$$
An odd prime dividing $v$ is impossible, as is any prime above three dividing $u^2+3v^2$. Integrality at three forces $3\mid u$ and $v_3(u^2+3v^2)=1$. If $v$ is even, $u^2+3v^2$ must be 3, impossible. Hence $v=1$. For $u$ even one gets $u^2+3=3$. For $u$ odd the sum is $4\bmod8$, so $u^2+3=12$. These give only $j=1728$ or $0$.

Both possibilities have CM. But $E_T$ has a rational 2-point and a pole at every prime of the nonunit target since $j(E_T)=1728(\pm I)/T$ and $T$ is prime to six. By [Lemos, Theorem 1.3](https://arxiv.org/pdf/1808.03110#page=2), its linear image is full for $p>37$. Curves with either CM invariant preserve a pair of lines projectively via their automorphisms, as in [the image comparison](BoundaryImages.md#the-hypotheses-and-the-images-being-compared). This contradicts the actual residual comparison.

This proves irreducibility in every placement under the threshold hypothesis and completes (5). In particular **$I=4h^3$ is excluded** when (1) holds and both labels exceed (2). It would give $A=B=1$, $\delta=1$ and $\lambda$ a rational cube by the same coprime factor depths in reverse. Neither argument uses minimal height.

## An odd whole cube

If $I$ is an odd whole cube then $a=1$. Under the same label bound, the only possibility is
$$
  t=2,\quad U=x^2,\quad V=2y^2,\quad
  I=|x^2-2y^2|,\quad 3\nmid IUV,\qquad
  F=\operatorname{Spl}_{\mathbb Q}(Z^3+3Z-2).
  \tag{6}
$$
Here $U$ or $V$ can be the height as far as the conclusion goes.

To prove this, $t=1$ would give $\lambda$ a rational cube by coprimality of $x\pm y$. For nonsquare $t$, $(\lambda)$ is an ideal cube. At a prime of $I$ this follows from splitting and the full cube depth. At a prime of $A$ the factor $A$ contributes two and $\theta_-$ contributes one by ramification and its norm. These are all contributions. By [the class-group calculation](OneRemainder.md#quadratic-factors) for $t\in\{-1,\pm2,\pm3,\pm6\}$ there is no 3-torsion, so $\lambda$ is a unit times an integral cube. For $t=-1,-2,-6$ every unit is a cube. For $t=-3$ the prime 2 is inert and $\lambda\equiv1\bmod2$ since $A,x$ are odd and $y$ is even. Cubes of units reduce to 1 in $\mathbb F_4$ and the units $\mu_6$ reducing to 1 are cubes.

For $t=3,6$ put $\rho=\sqrt t$. At three the ring modulo 3 is $\mathbb F_3[\rho]/(\rho^2)$, whose unit cubes are constant. If $3\mid B$ then $3\mid y$ by the large label on $V$, so $\lambda$ reduces to a nonzero constant. If $3\mid A$ then $3\mid x$. After removing the cube $\rho^3$, the term $-A^2 x/\rho^3$ vanishes modulo 3 and $A\rho y/\rho^3=y/B$ is a unit. In either case the unit multiplier has constant reduction. This forces it to be a cube because the group of real quadratic units modulo cubes has order three, and $2+\sqrt3$ or $5+2\sqrt6$ respectively has nonconstant reduction. [Dirichlet's unit theorem](https://math.mit.edu/classes/18.785/2019fa/LectureNotes15.pdf#page=8)

Finally $t=2$ gives $A=1,B=2,\delta=1$. Three is inert and cannot divide $I$. Write $\rho=\sqrt2$. For every unit at three its 24th power is 1 modulo 9 by reduction to $\mathbb F_9$ followed by cubing. The unit $\varepsilon=1+\rho$ satisfies $\varepsilon^8=577+408\rho\equiv1+3\rho\bmod9$, so its class generates the real unit group modulo cubes. If $3\mid UV$, then $9\mid x$ or $9\mid y$ by the full label depth. Thus $\lambda^8$ is rational modulo 9, impossible for either nontrivial unit class times a cube. The noncube $\lambda$ is $\varepsilon$ or its conjugate times a cube. Removing the cube in (3) and possibly exchanging the two radicals leaves the same permutation action as for cube roots of $1\pm\sqrt2$ with product $-1$. Their sums are the roots of $Z^3+3Z-2$. This proves (6).

## Consequences and limits

At fixed $L$ on the original degree-six branch, take an unbounded sequence and pass to fixed paired parameters in the sense of a fixed **template**, with the integer arguments still moving, and two fixed newforms. At each fixed common good prime the two linear traces eventually agree with their respective curves by the same Hasse argument. The two fixed forms are rational, and all their elliptic representatives must have the very same irreducible mod-two action (5), including the cubic field itself when the group is cyclic. This does not force the two forms to coincide or to have CM. A non-CM pair with distinct 2-division fields is therefore excluded. The transfer does not give a comparison between the two curves at either large characteristic.

In particular the reducible templates give only finitely many heights at fixed $L$ in the original branch, by the earlier bounded-label result. That finiteness is ineffective. The label threshold (2) and the finite field lists are effective. No assumption here forces every primitive sum to have a controlled remainder, or forces a common field to be impossible. The irreducible templates, varying supports and isolated equalities remain.

## Checks

[MixedTwoDivision.lean](../lean/MixedTwoDivision.lean) verifies the signs, Cardano ratio and both roots, discriminants, conjugate swap, neighboring quadratic class, cleared integral-$j$ identity and real unit computation. The Galois actions, image, trace and level arguments, field bounds, number-field arguments and exclusions are written proofs.

~~~sh
lake env lean lean/MixedTwoDivision.lean
lake env lean lean/OneRemainder.lean
lake env lean lean/JointRemainderTraces.lean
lake env lean lean/BoundaryImages.lean
lake env lean lean/MixedOddTarget.lean
lake env lean lean/MedianTarget.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
~~~
