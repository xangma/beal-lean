# Which companions can test both septic curves?

[Record](../research/results/descent.md#common-local-images-for-the-paired-descent) · [Lean](../lean/QuarticLocalPair.lean) · [Paired test](QuarticJointLift.md)

The [paired Cassels test](QuarticJointLift.md) needs a class that passes the local tests for **both** elliptic curves. How many independent conditions must we impose on the first 2-Selmer group to reach their intersection? We locate the places where the local images can differ and bound the dimension lost at each one.

Keep [all four unit-branch hypotheses](QuarticKummer.md#statement). In particular $W>0$ is squarefree, $W\equiv7\bmod8$ and $7\nmid W h(\mathbb Q(\sqrt{-W}))$, where $h$ is the class number. Let $F$ be the degree-seven trace field and $K=F(\zeta+\zeta^{-1})$ for a primitive seventh root $\zeta$. Via the [corresponding roots](QuarticJointLift.md#a-common-conic) $e_i,f_i$, both 2-Selmer groups $S_e,S_f$ lie in the space of square classes in $K$ whose norm to $F$ is a square. Put $I=S_e\cap S_f$ and let $\mathcal C$ be the forced nonzero common class.

Here $z\in\{0,2,4,6\}$ denotes the **dyadic residue** specifying the local class of $u$ as $[1+z/\pi^2]$, $\pi^7=2$. The paired test uses the letter $z$ for a representative of $\mathcal C$.

**Theorem.** Put
$$
 t=\#\{q\mid W:\ q\text{ prime},\ q\equiv\pm1\bmod7\},\qquad
 d=\begin{cases}0&z=2,6,\\2&z=0,4.\end{cases}
$$
For either Selmer group the codimension of $I$ is at most $2t+d$. More precisely, impose zero localization at the single unramified degree-one place over each of those $t$ primes and membership in the other dyadic image. These are all the extra conditions. In particular $S_e=S_f$ if $t=0$ and $z=2,6$.

The dimension of $I$ is therefore at least $\max(1,\dim S_e-2t-d,\dim S_f-2t-d)$. The [product of Cassels signs](QuarticJointLift.md#local-rule-and-proof) against $\mathcal C$ factors through $I/\langle\mathcal C\rangle$ by bilinearity and alternation. When $\dim I=1$ the product is always positive. When $\dim I=2$ one independent companion suffices to test this product on all of $I$. A larger common space alone does not force detection. See [Fisher–Schaefer–Stoll §3](https://www.dpmms.cam.ac.uk/~taf1000/papers/casselspairing.pdf#page=3).

The [subsequent comparison](QuarticCompanions.md#one-bound-for-both-codimensions) sharpens this bound by controlling both codimensions together. Here [Lean checks](#verification-and-scope) the coordinate identities and the final dimension implications. The place-by-place identification of local images uses the written argument.

## Places away from two

We use the [local Kummer description and Lemma 1.3](https://www.famaf.unc.edu.ar/~apacetti/papers/2selmer.pdf#page=4). The images have equal sizes at every finite place since the local 2-torsion is identified. At real places the orders of the roots correspond, since $-7u/(2-d_i)$ and $Wu/(2+d_i)$ are monotone in $d_i$ in the same direction. Thus the sign images agree. At nonsplit odd places both images are trivial. At split odd places with unit root differences in both models, the images equal the square-norm unit classes, by the [local calculation](QuarticSeptic.md#global-columns-and-local-conditions). Translation and division of all root coordinates and the abscissa by a common square preserve the Kummer classes.

For the ramification details use the [affine action](QuarticSeptic.md#certifying-the-degree-21-class-group-at-2) on the seven trace indices. At seven the quadratic field is unramified, so inertia acts with all six multipliers from the seventh roots of unity. If it contains translations it is transitive, giving ramification index seven in $F$. Otherwise it is cyclic of order six, fixing one index and permuting the other six transitively. Its orbits give indices one and six. A split place in $K/F$ must contain the totally ramified real cyclotomic cubic locally, forcing index six. With the valuation on $F$ normalized to $\mathbb Z$, each $2-d_i$ and each $d_i-d_j$ for $i\ne j$ has order two, by factoring into two differences of seventh roots of unity. Each $2+d_i$ is a unit. The direct differences thus have order $6+2-4=4$ and the reverse differences have order two. Translating by one root and dividing by a fourth or second power of a uniformizer respectively gives unit differences. The two images agree.

At a prime $q\mid W$, the seventh roots of unity are unramified and $\lambda=\omega/\bar\omega$ reduces to one. Its seventh root reducing to one exists by Hensel. Inertia acts by the reflection $i\mapsto-i$ after choosing that root, since conjugation sends it to its inverse. The unique fixed index is also fixed by the decomposition group, giving one place of degree one. All other places have ramification index two. At those places the reverse scaling $Wu$ has even order, so at split places the same unit calculation applies. The degree-one place splits in $K$ precisely for $q\equiv\pm1\bmod7$ by the action on the real cyclotomic cubic.

At such a place the direct image is the unit space. All reverse root differences have order one. Each nonzero 2-torsion point on the reverse curve gives a Kummer class of valuation parity $(0,1,1)$ up to permutation, using the product of the two differences at the missing coordinate. These three distinct classes exhaust the nonzero image by the local size formula. Thus the common image is zero and imposing it costs at most two dimensions.

## The dyadic comparison

Work over $\mathbb Q_2(\pi)$, residue field $\mathbb F_2$, with valuation $\nu(\pi)=1$. Write $u=U d_0^2$ with $U=1+z/\pi^2$. In coordinates $X=x/u,\ Y=y/(u d_0)$ the direct equation is
$$
 Y^2=U f(X),\qquad f(X)=X^3+14X^2+49X+49 .
$$
Every point with $X\in\pi\mathcal O$ gives a common Kummer class. Indeed in the [common conic](QuarticJointLift.md#a-common-conic) take direct denominator one. The reverse denominator is $-(1+4X/7)/W$, a square since $-W$ is a square and $\nu(4X/7)>14$. Dividing by this square gives the corresponding reverse point, since the product of the three root differences there is square. The local cubic is nonsplit (the real cyclotomic cubic is unramified of degree three at two), so no root coordinate vanishes.

Let $G$ be the subgroup generated by these points. There exists $Q=(X_0,1)$ with $X_0\in\pi\mathcal O$ by Hensel since $f'(0)=49$. If $\nu(X)<0$ then $\nu(Y)=3\nu(X)/2$. The chord formula gives
$$
 U(X-X_0)^2 X(P+Q)=
 U[X_0X^2+(X_0^2+28X_0+49)X+49X_0+98]-2Y .
$$
Every term on the right has valuation strictly above $2\nu(X)$. Thus $P+Q$ and hence $P$ belong to $G$. This leaves unit abscissas.

Set $l=X-1$, $k=Y-(1+l)$. Then
$$
 k^2+2(1+l)k=112+78l+16l^2+l^3+(U-1)f(1+l),\qquad
 f(1+l)=113+80l+17l^2+l^3.                                    \tag{1}
$$
The left side has even valuation if its valuation is below 14. For $z=2,6$ the right side has valuation three if $\nu(l)=1$ and five otherwise, including $l=0$. Hence there are no unit abscissas, and equality of the two images follows from their equal sizes.

For $z=0,4$ put $U=1+\epsilon\pi^{12}$ with $\epsilon=0,1$. At $\nu(l)=1,3,4$ the right side has order $3,9,11$ respectively, all excluded. The other possibilities fall into at most three sets.

* For $\nu(l)=2$, (1) has order six and $\nu(k)=3$. Reduction modulo $\pi^8$ gives $l\equiv\pi^2\bmod\pi^4$. Indeed $k^2$ has no digit at order seven, and that digit of $l^3$ equals the order-three digit of $l$.
* For $\nu(l)\ge5$ (including zero $l$), write $l\equiv\alpha\pi^5+\beta\pi^6\bmod\pi^7$ with binary digits. Then $\nu(k)\ge6$. Writing $\kappa$ for the residue of $k/\pi^6$, (1) modulo $\pi^{14}$ gives $\kappa(\pi^{12}+\pi^{13})\equiv(\alpha+\epsilon)\pi^{12}+\beta\pi^{13}$. Thus $\beta\equiv\alpha+\epsilon\bmod2$, leaving two sets indexed by $\alpha$.

Within any one set two points $P,Q'$ have the same class modulo the image of $G$. Equal abscissas give this immediately since negation fixes a square class. Otherwise put $r=\nu(l-l')$ and
$$
 B=80+17(l+l')+l^2+ll'+l'^2,\qquad
 (Y-Y')(Y+Y')=U(l-l')B.
$$
The abscissa of $P-Q'$ is $(Y+Y')^2/(U(l-l')^2)-14-X-X'$. For it to be a unit requires $\nu(Y+Y')=r$, since $14+X+X'$ reduces to zero. Then $\nu(Y-Y')=\nu(B)$ must equal $r$ for $r<7$, exceed seven for $r=7$, and equal seven for $r>7$, by subtracting from $2Y$ and using residue field $\mathbb F_2$.

In the first set $r\ge4$. For $r=4$ the order-four terms of $17(l+l')$ and $l^2+ll'+l'^2$ cancel, giving $\nu(B)>4$. For $r>4$ the quadratic terms give $\nu(B)=4$. In the other sets $r\ge7$. At $r=7$ the linear term gives $\nu(B)=7$, and at $r>7$ one has $\nu(B)>7$. Each case contradicts the required order, also if $B=0$ with infinite valuation. So $P-Q'$ belongs to $G$.

Including $G$ itself gives at most four cosets in the direct local image modulo the image of $G$. The common image therefore has codimension at most two on each side. Localizing the global spaces into the product of the local quotients now proves the theorem.

## Verification and scope

`lake build QuarticLocalPair` checks the polynomial normalization, denominator ratio, both chord identities, root differences, the low-order and digit exclusions after valuation reduction, the numerical codimension implication and the one-dimensional pairing test. The ramification, Hensel, valuation reductions and Selmer arguments are written. No new twists were enumerated. The comparison specifies the space on which to look for a detecting companion. It does not evaluate the pairing or prove a general obstruction.
