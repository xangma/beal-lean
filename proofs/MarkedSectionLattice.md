# The shortest section on the marked quotient

Let $d,e\ge7$ be distinct primes, $N=de$, $p\equiv1\pmod N$ prime, $K=\mathbb Q(\mu_d)^+\mathbb Q(\mu_e)^+$ and $n=[K:\mathbb Q]$. Use either ordering and two distinct coefficient primes in the marked quotient $z:X\to\mathbb P^1_K$ of degree $D=N(p+1)^2$. Put $D_\infty=(z)_\infty$. Let $E$ contain any $m\le n$ mixed cusp labels with their pole multiplicities, so $\deg E=mp^2$. On the normalization $\mathscr X$ over $\mathbb P^1_{\mathcal O_K}$ take the full lattice
$$
\Lambda_E=H^0(\mathscr X,\mathcal O(4D_\infty))\cap V_E,\qquad
V_E=L(4D_\infty-12E).
$$
Write $M(s)=n^{-1}\sum_\sigma\log^+ H_\sigma(s)$ with $H_\sigma(s)=\sup |s|/\max(1,|z|)^4$. Constants depending on $d,e$ hold with the outside pair fixed as $p$ grows. [Marked quotient, label degrees and the solution lower bound](MarkedComponentHeight.md#mixed-character-interpolation)

**The finite-place and supremum comparisons together cost $O_{d,e}(\log p)$.** The remaining determinant is that of a specific projected lattice in the fibres over 528 fixed algebraic numbers. Consider a primitive signed equality $a^d+c^e=B^p$ with even $|B|=2^kL$, $L$ odd and squarefree. If a surviving odd prime divisor $\ell$ satisfies $\log\ell\ge\tfrac12\log|B|$, then, for sufficiently large $p$, the logarithm of the reciprocal projected covolume for its labels is $\gg_{d,e}p^4$. An effective $o_{d,e}(p^4)$ upper bound on this quantity for all eligible labels and both orderings would exclude those equalities. The argument below isolates the arithmetic information required for that comparison.

## Fixed fibres and their archimedean norm

Let $Z$ be the reduced preimage on $X$ of the roots of
$$
G(z)=(z^{512}-2^{512})\Phi_7(z)\Phi_{11}(z).
$$
The three branch values $0,1,\infty$ are disjoint from this sample in characteristic zero. Its coordinate algebra $A$ is finite étale over $K$ of dimension $528D$. Write $\Gamma=\mathcal O_A$ for the product of the rings of integers. Evaluation on $Z$ is injective even on $L(4D_\infty)$ since $\deg Z>4D$. Put $W_E=\operatorname{ev}_Z(V_E)$. Riemann–Roch gives
$$
r=\dim_K W_E=4D-12mp^2+1-g,\qquad D/2\le r\le 4D+1.
$$
Indeed $12mp^2<3D$ and $2g-2\le D(1-1/d-1/e-1/p)<D$.

At any complex embedding let $S$ be the maximum of $|s|$ on all sampled sheets. Then
$$
H_\sigma(s)\le2S,\qquad S\le16H_\sigma(s). \tag{1}
$$
The maximum principles on the inside and outside of $|z|=1$, applied to $s$ and $u=s/z^4$, put $H_\sigma(s)$ on that circle. It is bounded there by $\max_{|z|=2}|s|$. Each disc of radius $1/2$ centred on $|z|=2$ has separate unramified sheets and $|u|\le H_\sigma(s)$. Cauchy's inequality bounds $|du/dz|$ by $2H_\sigma(s)$ on the circle. The nearest $2\zeta_{512}^i$ is at arc distance at most $2\pi/512$. Lifting that arc and multiplying by $2^4$ gives $H_\sigma(s)\le S+(64\pi/512)H_\sigma(s)$, proving (1). The second inequality uses the sampled radii $1,2$. This estimate is independent of the degree and of $E$.

## Recovering integrality at the bad primes

Set $c_q=1+\lfloor\log_q D\rfloor$ for rational primes $q\mid 2dep$, and
$$
Q=\prod_{q\mid 2dep}q^{c_q}.
$$
Then
$$
Q(\Gamma\cap W_E)\ \subseteq\ \operatorname{ev}_Z(\Lambda_E)\ \subseteq\ \Gamma\cap W_E,\qquad
\log Q=O_{d,e}(\log p). \tag{2}
$$
In fact $Q\le 2depD^4$. The second inclusion uses integrality of all the sample coordinates. For the first inclusion work at a place over $q$ with $v(q)=1$. Choose $j$ from $7,11$ different from $q$. After a finite extension the primitive $j$-th roots supply at least six integral horizontal sections with distinct reductions away from $0,1,\infty$.

Over the valuation ring, let $\mathcal V$ be the algebra of the finite normalization of the projective line. It is locally free by miracle flatness since a normal surface is Cohen–Macaulay. On the complement of the three branch sections, use the generic trace to identify $\mathcal V^\vee$ with the codifferent. At good primes $q\nmid 2dep$ this algebra is étale there, also after extending the base, by the Euler torsion construction. At any other prime,
$$
q^{c_q}\mathcal V^\vee\subseteq\mathcal V
$$
on the same open set. At horizontal points of codimension one the trace pairing is perfect. At the generic point of the special fibre, henselize the Gauss valuation and take one field factor of degree $b\le D$. If an element $x$ of its codifferent had $v(x)\le-c_q$, one could test it against the integral element $q^{-c_q}/x$. The trace of their product is $bq^{-c_q}$ with negative valuation. This proof allows inseparable residue extensions and applies after any finite extension of the local constant field. Henselization separates the factors and preserves the normalized valuation rings. Normality on the source then extends the inclusion from codimension one. [Miracle flatness](https://stacks.math.columbia.edu/tag/00R4) · [Trace pairing and base change](https://stacks.math.columbia.edu/tag/0BJF) · [Good reduction of the torsion cover](MarkedComponentHeight.md#mixed-character-interpolation)

For each chosen node $a$, the specialization $C_a$ of $\mathcal V$ is an order in its étale generic fibre. The integral map $q^{c_q}\operatorname{Tr}^{-1}$ specializes because $\mathcal V$ is locally free. Hence $q^{c_q}\mathcal O_{C_a\otimes K_v}\subset C_a$, using that the normalization is in the trace dual of the order. Here $K_v$ denotes the current local constant field. At a good prime use exponent zero instead.

Now let all sample values of $s$ be integral. Suppose the minimum of its vertical Gauss valuations were less than $-c_q$ (less than zero at a good prime). Make a finite extension of constants to scale $s$ by $\lambda$ of valuation equal to the negative of this minimum. The minimum persists under this extension. Every vertical valuation over the old Gauss point prolongs, and on the extended rational function field the prolongation is still Gauss since the residue of $z$ is transcendental. Take the normalization anew over the extended valuation ring and apply the same trace bound there. Then $\lambda s$ is an integral section and has nonzero restriction to some reduced special-fibre component. Its values at every chosen node lie in the maximal ideal times $C_a$ by the preceding containment. Consequently its restriction to that component vanishes on the **scheme-theoretic pullbacks** of all the distinct nodes. The component maps finitely onto the base line. Subtracting those fibres from $4D_\infty$ leaves negative degree there, even for an inseparable component map. This contradiction proves (2). In particular the index in (2) contributes at most $nr\log Q$ to the logarithmic covolume.

## The determinant left by Minkowski's theorem

Use the ordinary Euclidean norm over all embeddings of $A$, counting a conjugate pair twice on its real plane. In this measure $\operatorname{covol}\Gamma=|\operatorname{disc}_{\mathbb Q}A|^{1/2}$. Put $W=W_E\otimes_\mathbb Q\mathbb R$ in this space, let $P$ be orthogonal projection to $W^\perp$, and define
$$
b_E=\log^+\bigl(1/\operatorname{covol}(P\Gamma)\bigr).
$$
The ambient discriminant satisfies $\log |\operatorname{disc}_{\mathbb Q}A|=O_{d,e}(D\log p)$. Indeed the factor fields are unramified outside primes dividing $2\cdot7\cdot11\cdot dep(2^{512}-1)$. Away from these primes the basepoint fields and $K$ are unramified and all their nodes avoid the branch locus in reduction. At a possibly ramified prime, apply the same codifferent trace test to the number-field factors of total absolute degree $t=528nD$. Their local codifferents are contained in $q^{-1-\lfloor\log_q t\rfloor}\Gamma_q$. The exponent of $q$ in the discriminant is at most $t(1+\lfloor\log_q t\rfloor)$. Only $p$ moves once $d,e$ have been chosen.

The lattice $\Gamma\cap W$ is saturated and spans $W$, so projection of a completed lattice basis gives
$$
\log\operatorname{covol}(\Gamma\cap W)
  =\tfrac12\log |\operatorname{disc}_{\mathbb Q}A|-\log\operatorname{covol}(P\Gamma).
$$
Minkowski's convex body theorem gives a nonzero vector of Euclidean length at most $\sqrt{nr}\operatorname{covol}(\Gamma\cap W)^{1/(nr)}$, by applying it to a cube in $W$. Multiplication by $Q$ in (2) and the first inequality of (1) therefore prove
$$
\min_{0\ne s\in\Lambda_E} M(s)\ \le\ O_{d,e}(\log p)+\frac{b_E}{nr}. \tag{3}
$$
The two comparisons also work at the level of individual minima. Using the largest archimedean norm in place of the mean of $\log^+$ changes upper and lower tests by at most the fixed factor $n$ on logarithms. Thus all the reduction costs in (3) are below the $p^2$ target except for the projected covolume. [Minkowski’s theorem, Milne 4.19](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=78)

There is an intrinsic description of that term. The dual of $P\Gamma$ is $\Gamma^*\cap W^\perp$. Complex conjugation of the embedding coordinates is an isometry taking this lattice to the intersection of the absolute codifferent with the trace annihilator of $W_E$. Since $W_E$ is $K$-linear, absolute and relative trace annihilation agree by nondegeneracy of the trace on $K$. Write $J=4D_\infty-12E$ and $R_z$ for the characteristic-zero ramification divisor. The annihilator consists precisely of the tuples
$$
\left( \frac{h(P)}{G'(z(P))} \right)_{P\in Z},\qquad
h\in L\bigl((528-6)D_\infty+12E+R_z\bigr). \tag{4}
$$
Indeed the differentials $h\,dz/G(z)$ have divisor at least $J-Z$. Their residues annihilate evaluations by the global residue theorem, with field traces at closed points. The kernel of the residue map is $H^0(\omega_X(-J))=0$. Riemann–Roch and $\deg(J-Z)<0$ give its image dimension $\deg Z-r$. This proves equality. Formula (4) shows which global differentials and which integral lattice would need a covolume estimate. Taking the trace dual alone returns the same determinant. [Residue representation of dual evaluation codes, Stichtenoth §8.1](https://link.springer.com/book/10.1007/978-3-540-76878-4)

The weights in (4) can also be removed at a controlled cost. Put $u=G'(z)|_Z$ and $C=|\operatorname{Res}(G,G')|$. Bézout gives $C\Gamma\subseteq u\Gamma\subseteq\Gamma$. The inclusion $u\Gamma\subseteq u\Gamma^\#$ has index $|\operatorname{disc}_{\mathbb Q}A|$, where $\Gamma^\#$ denotes the absolute codifferent. Intersecting with the space of unweighted evaluations in (4) can only decrease either index. At infinity the singular values of multiplication by $u$ lie between two positive constants because $G$ is fixed. Thus the logarithmic covolume of the saturated unweighted residue-function evaluations differs from $\log(1/\operatorname{covol}(P\Gamma))$ by $O_{d,e}(D\log p)$. The residue-function subspace still requires its own arithmetic estimate.

For an explicit control on the same $X$, take the line $K\cdot(z-T)$ for an integer $T$. Its saturated integral evaluations are exactly $\mathcal O_K\operatorname{ev}(z-T)$, since two distinct reductions from one of the cyclotomic grids cannot both equal $T$. At each embedding the squared length of its generator is
$$
D(528T^2+4T+2064).
$$
The 512 points on the outer circle have sum zero and squared radius four. Each of the other two sets has sum $-1$ and squared radius one. Thus even with exact integrality and fixed ambient discriminant the projected determinant varies without bound as the subspace varies.

The same issue persists at the required rank. For $m>0$ the $12mp^2$ jet equations over $K$ are independent by the rank formula. Keep all but one, leaving a space of dimension $r+1$. In its evaluations the ball of any given radius contains finitely many nonzero elements of $\Gamma$. A $K$-hyperplane can avoid them all, since the dual is not the union of finitely many proper hyperplanes. The resulting rank-$r$ space on the same cover satisfies the retained jet equations, has the same sample fields and obeys (1) and (2). Its first integral minimum can exceed any prescribed radius. The last hyperplane in this control varies. Bounding the determinant for the actual last jet requires arithmetic information about that relation.

For an equality in the stated dominant-prime regime, put $T=p\log|B|$. The section-height theorem gives $\min M(s)\gg_{d,e} T/D$ for its $E$, including sections vanishing at the marked point. Equation (3) therefore gives
$$
T\ll_{d,e}D\log p+b_E.
$$
Since $T\gg_{d,e}p^4$, this forces $b_E\gg_{d,e}p^4$. No upper bound of smaller order for (4) has been established here. The earlier effective cutoff in $p$ has not been evaluated. This leaves open the primes $\ell\equiv1\pmod{dep}$ that pass the period test, including the cases $dep\mid B$ and $p\nmid B$. The lattice calculations themselves use neither the multiplicities in $B$ nor a solution. Applying the exclusion criterion to other multiplicities would also require the marked point and the same lower bound. Bounded $p$, dispersed supports and other reduced exponent patterns are outside this implication.

Lean checks the scalar trace test and the rank inequality. The checker computes the genus for each pair of split coefficient primes at $(7,11,463)$. At an outer branch of order $j$, a pair of eigenlines contributes $N$ fixed sheets exactly when its eigenvalue ratio is in $(\mathbb F_p^\times)^N$. All remaining cycles have length $j$. The middle transvection fixes $N$ sheets. These counts check both ranks for every positive label count. The integral-model, analytic and determinant arguments are written proofs. [Lean lemmas](../lean/ThreePowers.lean) · [Arithmetic checker](../scripts/verify_concentrated_support.py)
