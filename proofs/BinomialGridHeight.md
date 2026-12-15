# Heights and prime divisors from rectangle ratios

[Height record](../research/results/binomial.md#height-from-binomial-rectangle-roots) · [Prime count](../research/results/binomial.md#prime-divisors-from-binomial-rectangle-roots) · [Exact checks](../scripts/verify_binomial_grid.py)

## Statement

Use [the grid](BinomialFactorGrid.md#the-grid) for the primitive signed equality $B^s-A^r=C^p$ with distinct odd primes $r<s<p$ and nonunit bases. Write $n=rs$, $D=(r-1)(s-1)$, $g=nD$, $H=\max(|A|^r,|B|^s,|C|^p)$, $d=\log\operatorname{rad}|rsAB|$ and $Y_*=\log\max(|X|,|Y|)$ with $X^s=A,Y^r=B$.

**Extra hypothesis.** All rectangle ratios $R_{ih;jl}$ have $p$th roots in $K=\mathbb Q(\mu_n,X,Y)$. The [local obstruction](BinomialFactorGrid.md#a-local-test-independent-of-irreducibility) restricts when this can happen. Neither the separate factor roots nor irrationality of $X,Y$ is assumed.

At every height,
$$
 \boxed{\log\log H\le 2^{10} n^3 d.}                                   \tag{1}
$$
For the following count only, set $N=p^{n-1}$, $R=8nN$ and require $Y_*\ge100N^2R^2\log(2pNR)$. Then each of $A,B$ has at least
$$
 \boxed{\left\lceil p^{D-1}/(2g)\right\rceil-1}                         \tag{2}
$$
different prime divisors $q\equiv1\bmod np$ for which both $X,Y$ lie in $\mathbb Q_q$ under an embedding. Thus $s\mid v_q(A)$ on the first side and $r\mid v_q(B)$ on the second. Nonzero valuations are counted. These are necessary conditions only.

## Four points suffice for the height

Use rows 0 and 1 and columns $j=0,1,2,3$ (available since $s\ge5$). Put
$$
 f_j(Z)=\frac{1-\eta^j Z}{\omega-\eta^j Z},\qquad y_j^p=f_j(z).
$$
All $y_j/y_0$ lie in $K$ for a suitable choice of roots by the rectangle hypothesis. Thus
$$
 t=\frac{(y_0-y_2)(y_1-y_3)}{(y_0-y_3)(y_1-y_2)}
$$
belongs to $K$ and differs from 0 and 1 since the $f_j(z)$ are distinct. Both $t,1-t$ are units outside $S$, the places at infinity and over $rsAB$. In fact at any other place, including one above $p$ if applicable, $X,Y$ are units and at most one grid entry vanishes in reduction. Every determinant $T_{0j}T_{1l}-T_{0l}T_{1j}$ for $j\ne l$ is a unit by its factorization into $XY$ times differences of roots of unity. Thus among the $y_j$ at most one has a pole, and every pair of integral entries has distinct reductions. This calculation can be made in any extension containing the roots. A pole appears once in the numerator and once in the denominator, also for the complementary cross-ratio. This cancellation is why the primes of $C$ outside $rs$ can be omitted.

Apply the [explicit unit estimate](GlobalRootHeight.md#explicit-height-of-the-difference-ratio) with degree parameter $n$ and support $\operatorname{rad}|rsAB|$. Its numerical argument still applies here. Indeed $K=\mathbb Q(\mu_n,z)$ since $z^s=A/Y^s$ and $z^r=X^r/B$ recover $Y,X$ by Bézout. Multiplying $z$ by a rational number reduces every exponent of $z^n=A^r/B^s$ to the interval $[0,n-1]$, so the new integral radicand has absolute value at most $\exp((n-1)d)$. Thus $[K:\mathbb Q]\le n^2$, $\log|\Delta_K|\le4n^3d$ by the same polynomial discriminants, and $|S|\le [K:\mathbb Q](1+\omega_0)$ for $\omega_0$ the number of primes in $rsAB$. Both primes of $n$ were included from the start, so the factorial estimate with $1+\omega_0$ suffices. The [Győry–Yu bound](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3) therefore gives $\log(1+h(t))\le100n^3d$ in absolute logarithmic height.

### Recovering the original ratio

Over $K(\mu_p)(Z)$ take $u_j^p=f_j(Z)$. The four independent simple zeros (none a pole of any $f_l$) give all $p^4$ rotations. Form the product of
$$
 (u_0-u_2)(u_1-u_3)-t(u_0-u_3)(u_1-u_2)
$$
over the rotations. Each factor is nonzero as a function, since rotating $u_0$ alone changes the cross-ratio by an injective fractional linear transformation of its value as a point. Equivalently, in a putative identity all $p$ choices of the first point would have the same cross-ratio with three distinct fixed points. The product is invariant in the formal variables under each rotation. Only powers divisible by $p$ remain and the individual degrees before substitution are at most $p^4$.

After substituting the $f_j$ and multiplying by $\prod_j(\omega-\eta^j Z)^{p^3}$ we get a nonzero polynomial over $K(\mu_p)$ vanishing at $z$. This uses the formal rotation product, with no assumption of independence at specialization. The polynomial has degree at most $4p^3$ and projective coefficient height at most
$$
 p^4(h(t)+\log8)+4p^3\log2 .
$$
Indeed each factor has coefficient sum at most $8\max(1,|t|)$ at infinity and maximum coefficient norm at most $\max(1,|t|)$ at finite places. Each cleared linear factor costs at most two at infinity. The polynomial root bound adds at most $\log2$, and $nh(z)=\log\max(|A|^r,|B|^s)$ by coprimality. Hence $\log H\le 10np^4(1+h(t))$. The [signed estimate](LeastBasePrime.md#the-cost-of-the-other-exponent) gives $\log p\le680 r^2 d$ by selecting $|B|^s$. Therefore
$$
 \log\log H\le\log(10n)+2720r^2d+100n^3d\le2^{10}n^3d,
$$
since $s\ge5$. This proves (1).

## Projecting away both margins

Here are the details extending the [phase count](EqualExponentPhases.md#projecting-the-choices-of-roots) to this grid. Let $E$ be the arrays over $\mathbb F_p$ modulo the subspace of sums of a row function and a column function. This space has dimension $D$. Use the coordinates $a_{ij}-a_{i0}-a_{0j}+a_{00}$ for $i,j\ne0$. Choose roots $c_{ij}^p=T_{ij}$ so that all ratios
$$
 c_{ij}c_{00}/(c_{i0}c_{0j})
$$
belong to $K$. Choose the first row and column arbitrarily and use the prescribed rectangle roots to define the other entries. Then every rectangle of the $c_{ij}$ belongs to $K$. The extension of $\mathbb Q(\mu_n)$ to $K$ has degree dividing $n$, so cannot include $\mu_p$ since $p-1$ is even and $n$ is odd. For any automorphism of the full splitting field, the $c_{ij}$ are permuted by an element of
$$
 G=\operatorname{Aff}(\mathbb F_r)\times\operatorname{Aff}(\mathbb F_s),\qquad |G|=g,
$$
up to powers of a chosen primitive $p$th root $\xi$. Uniqueness of roots for the rectangles implies that the discrepancy exponents have zero image in $E$.

For $q\mid A$, $q\ne p$, normalize $c_{ij}$ by dividing by $\omega^{li}$, $lp\equiv1\bmod n$, so their powers are $Y-(\eta^j/\omega^i)X$. Taking ratios to the first normalized entry gives reductions $\xi^{a_{ij}}$. Classify the image of the list in $E$ up to a nonzero scalar and $G$, with zero its own type. Equivalently take the discrete logarithms of all reduced rectangles in $K$. This is well-defined up to the indicated actions, since normalization cancels in every rectangle. At $q\mid B$ use $-\eta^{lj}$ instead, interchanging $X,Y$. Assign zero at $p$.

### The norm comparison

On each side every nonzero orbit except possibly one must occur at or above the stated threshold. We specify how the [contact construction](RequiredBinomialReductions.md#contact-at-all-other-lists) applies. On the first side use $P=Y,Q=X$ and the $n$ slopes $\eta^j/\omega^i$ which are precisely the $n$th roots of unity. On the other side invert the slopes and interchange $P,Q$. The new denominator parameter $T=Q/(P-Q)$ satisfies $h(T)\ge Y_*-\log2$. Use exponent $p$, list count $N$, contact order $R$ and any demanded nonzero orbit. If $u$ of the $N$ lists starting with zero project into that orbit, impose contact on the other $N-u$. All coordinates of $E$ are accessible since fixing $a_{00}=0$ only removes a constant.

The degree count, coefficient bounds and nonvanishing by height in the [original construction](RequiredBinomialReductions.md#specialization-and-the-infinite-places) use distinct slopes and remain valid for this composite $n$, including $n>p$. Specifically the weight bound $(n-1)(p-1)+\lceil p(N-u)R/N\rceil$ is at most $2pR$ since $R\ge n$. The formal radicals of the $n-1$ nonconstant linear functions are independent by their distinct zeros. Use the norm in the full splitting field divided by its degree. In using the local estimates the following points matter.

* Away from $p$ at $q\mid |Q|^n$ simple lifting gives depth $R v_q(Q)$ for the cleared polynomial if the projected list is in the complement. This membership holds at all places or none by the rectangle description. The valuation has $v_q(q)=1$ and can be fractional.
* At $p$ the depth $R(v_p(Q)-2)$ suffices if $v_p(Q)>2$. The principal analytic roots of the normalized ratios then exist in the completion of $K$. Their discrepancy with the actual choices projects to zero because every rectangle belongs to that completion, which contains no primitive $p$th root. Indeed its ramification index divides $r$ or $s$ (or is one), since at most one of $A,B$ is divisible by $p$, and $s<p-1$. The same binomial series losses as in the [finite estimate](RequiredBinomialReductions.md#finite-depths-and-the-missing-mass) apply.
* When $Y_*-\log|Q|>\log8$, use at each embedding analytic roots near one of $1-(\eta^j/\omega^i)X/Y$ on the first side and their interchanged versions on the second. The arguments are merely permuted across embeddings. The common scaling disappears in the rectangles, so the discrepancy rule gives one projected orbit at infinity. Omit this orbit if nonzero. When the gap is at most $\log8$ no omission is needed.

For clarity, put $J=\log(2pNR)$ and let $L$ denote the sum of $v_q(Q)\log q$ over the primes assigned to the demanded orbit. Write $W$ for the weight bound above. The finite contribution to the normalized log norm is at least $R(\log|Q|-L)-2R\log p$. In the upper bound at infinity contact subtracts $R(Y_*-\log|Q|-\log8)$, which is harmless when nonpositive. Hence as in the original estimate
$$
 R(Y_*-L)\le (W/p)Y_*+20NR^2J,\qquad
 W/p\le (N-u)R/N+n .
$$
Since $n/R=1/(8N)$ and $20NRJ/Y_*\le1/(5NR)$, this gives $\sum_q v_q(Q)\log q\ge uY_* /(2N)>0$ over the primes assigned to the demanded orbit, exactly as in [the projected count](EqualExponentPhases.md#how-many-orbits-must-occur). Here the sum over the entire finite support is $\log |Q|$ since $Q$ is a pure radical.

### Counting orbits with trivial stabilizer

Consider lines in $E$ with trivial stabilizer in $G$. For such a type the decomposition group at the realizing prime acts trivially on indices. Indeed it preserves the projected line by its action on $\mu_p$ in the residue field. The index action on $K$ is faithful since the indexed roots generate it. Thus the prime splits completely in $K$, excludes $r,s$, and has $q\equiv1\bmod n$. A nonzero rectangle exponent in its residue field gives $q\equiv1\bmod p$ as well.

To count these lines identify $E$ with the tensor product of the two permutation spaces modulo constants. On the factor of prime degree $a=r$ or $s$, a nonidentity translation has simple eigenvalues over an algebraic closure. Any other nonidentity affine element has one fixed point and cycles of length $e\ge2$ elsewhere, so the multiplicity of each eigenvalue after removing constants is at most $(a-1)/e$. All actions are diagonalizable since $p\nmid g$. Every nonidentity element in the product therefore has eigenspaces of dimension at most $D/2$, by decomposing the other factor into eigenvectors. The union of its eigenspaces contains at most $2(p^{D/2}-1)$ nonzero rational vectors, by concentrating the dimensions into two parts of size $D/2$ (merging dimensions or transferring one from a smaller part to a larger one increases the sum of powers).

Since $p^{D/2}+1\ge4(g-1)$, at least half of the $p^D-1$ nonzero vectors remain after the union bound. For $s=5$ use $r=3,p\ge7$. For $s\ge7$ use $D/2\ge s-1$ and $s^6>4s^4>4g$. Divide by $(p-1)g$ and allow one lost orbit at infinity to get (2). No upper bound on the available number of such primes has been proved.
