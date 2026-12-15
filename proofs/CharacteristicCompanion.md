# Why the characteristic prime stays in the level

[Exponent question](../research/results/division.md#companion-exponent-at-the-characteristic-prime) · [Local comparison theorem](../research/results/remainders.md#characteristic-prime-inertia-and-local-match) · [Earlier transfer away from the characteristic](CompanionExponent.md)

**Result.** In the large-$r$ comparison for $x^p+2^k y^p=z^r$ below, the place over $p$ has a different monodromy length from the places away from $2p$. Write $n=v_p(z^r)$. The integral length after a quadratic twist is
$$
 m=(p-1)n-p\equiv-p\pmod r .
\tag{1}
$$
It gives projective inertia of order $r$ on **each** residual rank-two factor. This persists over any extension of ramification index prime to $r$. In the coefficient-one elliptic construction the multiplicative choices have minimal discriminant valuation $2m$, and the alternative choices have good reduction. In each case there is a modular elliptic curve over the same field, good outside $2p$, matching the full local residual module after scalar extension. Thus this single-place trace comparison gives no bound for $r$. The [effective bound question](#what-the-test-decides) remains open.

## The equality and the two primes

Take a primitive positive equality $X+Y=H$ in nonunit powers at any height. Choose **any** actual prime exponent $p\ge5$ on one term. If some odd $\ell\ne p$ has $p\nmid v_\ell(XYH)$, the [retained-prime theorem](CompanionExponent.md) bounds every reduced label on its term in terms of $p$ and the maximum retained prime. Suppose henceforth that there is no such $\ell$ for this $p$ alone.

Since $8\mid XYH$, the [odd-prime argument](FreyDivisionFields.md#the-equality-supplies-a-transvection) forces $p$ itself to have multiplicity indivisible by $p$. It divides just one companion. Present that term as $Z=z^r$, $z>1$, for **any** of its reduced labels. Move it to the right and absorb the signs into odd $p$th powers to obtain
$$
 U=x^p,\quad V=a y^p,\quad U+V=Z,\quad a=2^k,\quad 0\le k<p,
 \qquad n=r v_p(z)\ge3,\quad p\nmid n .
\tag{2}
$$
The three magnitudes are pairwise coprime nonunits and $p\nmid axy$. In particular $r\ne p$. The third term $|V|$ retains its own reduced exponent $e$. Thus $e\mid k+p v_2(y)$ and $e\mid p v_t(y)$ at odd $t$, including when $|y|=1$. Also $z=2^\mu p^\nu z_0^p$ with $(z_0,2p)=1$, $\nu>0$, $p\nmid\nu$. For $k>0$ the even term is $|V|$, $\mu=0$, and raising $(-x/y)^p\equiv2^k\bmod p^2$ to $p-1$ forces $2^{p-1}\equiv1\bmod p^2$. For $k=0$ the even term can be placed on either side in the calculation. See [the signed normalization](DiagonalFreyPrime.md#signed-normalization-and-reciprocity) for additional restrictions. No maximality of $p$ or failure for another label is needed.

It suffices to test prime $r>p$, as $3,4$ and all smaller labels are already bounded. Put
$$
 g=(p-1)/2,\quad K=\mathbb Q(\zeta_p)^+,\quad h_i=\zeta_p^i+\zeta_p^{-i},
 \qquad \pi=2-h_1.
$$
At the unique $\mathfrak p\mid p$ in $K$, write $v(\pi)=1$. We have $v(p)=g$ and residue field $\mathbb F_p$. Indeed $\pi=(1-\zeta_p)(1-\zeta_p^{-1})$ and $p$ ramifies totally. For $1\le i\le g$,
$$
 \lambda_i=(h_i-2)/\pi \equiv-i^2\bmod\pi .
\tag{3}
$$
This follows by dividing both factors of $2-h_i$ by those of $2-h_1$ and reducing the geometric sums. These residues are distinct and nonzero, since $i+j<p$ for two distinct such indices.

## Separating the colliding roots

Use the [Dickson model and rational twist](CompanionExponent.md#nontrivial-coefficient) for all $0\le k<p$. Put
$$
 h=-axy,\quad b=a^g(V-U),\quad f(T)=D_p(T,h)+b,\quad
 J=\operatorname{Jac}(W^2=f(T)),\qquad b^2-4h^p=a^{p-1}Z^2.
$$
Here $D_p(u+v,uv)=u^p+v^p$. Modulo $p$ we have $x=-ay$, $h=x^2$, $b=-2a^g x$. Hensel gives $s\in\mathbb Z_p^\times$ with $s^2=h$ and $\bar s=\overline{a^g x}$ since $a^{2g}\equiv1$. Hence $b-2s^p$ is a unit and $v(b+2s^p)=2gn$.

There is an exact factorization
$$
 D_p(T,h)-2s^p=(T-2s)\prod_{i=1}^g(T-s h_i)^2 .
$$
Indeed put $T=u+s^2/u$ and multiply by $u^p$. The left side becomes $(u^p-s^p)^2$. The right side is the same product by pairing the indices $i,-i$. This calculation takes place before reduction.

Use $T=2s+\pi t$ and divide $W$ by $\pi^g$. The equation becomes $w^2=\pi F(t)$, where
$$
 F(t)=t\prod_{i=1}^g(t-s\lambda_i)^2+\delta,\qquad
 \delta=(b+2s^p)/\pi^p,\qquad v(\delta)=2gn-p=m>0 .
\tag{4}
$$
Thus $w^2=F(t)$ is the local model of the **twist by $\pi$**. This twist is defined globally over $K$. Alternatively $K(\sqrt\pi)/K$ is totally real quadratic and ramified of index two here, and the original curve acquires this model there with lengths doubled.

By (3) the special fibre has one simple finite branch point, smooth infinity and $g$ nodes at $t=s\lambda_i$. Each node has thickness exactly $m$. In its completed local ring write $F(t)=(t-s\lambda_i)^2 u(t)+\delta$ with $u$ a unit. After unramified extension take its square root to get the product of two parameters equal to $\delta$. The normalization is rational, so the dual graph has a single vertex and $g$ loops. Arithmetic Frobenius fixes every node. Its action on the two branches has the **same sign** at all nodes,
$$
 \eta=\left(\frac{-\bar s}{p}\right),
$$
because the tangent square class at $i$ is $\bar s\bar\lambda_i=-\bar s i^2$. This proves totally toric reduction of the twisted Jacobian. Compare [Billerey–Chen–Dieulefait–Freitas (BCDF), Proposition 5.9 and Theorem 5.16(c)](https://arxiv.org/pdf/2205.15861v5#page=29) for the potential type in the unit-coefficient case. Here (4) also determines the integral length for $a=2^k$.

## Inertia on each factor

Over the unramified splitting field, the valuations of the toric periods in loop bases have matrix $mI_g$ by [Baker–Rabinoff, (2.7.1), Theorem 2.9 and §4.1](https://arxiv.org/pdf/1308.3864#page=5). Subdivision to a regular model preserves the sum of the lengths around each loop. The $r$-torsion is obtained by taking $r$th roots of the periods, with submodule $\mu_r^g$ and quotient the period lattice modulo $r$. Unit roots are unramified since $r\ne p$. For a generator $\sigma$ of tame inertia, the operator $\sigma-1$ therefore has square zero and rank $g$ on the twisted $J[r]$. In fact, after fixing a primitive $r$th root of unity and a tame generator acting by it on $\pi^{1/r}$, the off-diagonal matrix is $mI_g$ modulo $r$. Equation (1) makes it invertible.

It matters that this rank survives in **every** factor. Here is the integral argument. On the smooth projective cover
$$
 W^2=u^p+h^p/u^p+b
$$
let $\tau(u)=h/u$, $\rho(u)=\zeta_p u$, both fixing $W$. The map $j$ given by $T=u+h/u$ is the degree-two quotient by $\tau$. Use $A=j_*\rho_*j^*$ on the Jacobian. It is integral and defined over $K$, since $\rho^{-1}=\tau\rho\tau$ gives the same operator. The identities $j^*j_*=1+\tau_*$ and $j_*j^*=2$ give
$$
 j^* A=(\rho_*+\rho_*^{-1})j^* .
$$
Also $(1+\rho_*+\cdots+\rho_*^{p-1})j^*=0$. Its image is fixed by both generators, and the full quotient has rational function field generated by $W$ (first take $u^p$, then $u^p+h^p/u^p=W^2-b$). Equivalently the full group sum factors through the zero Jacobian of that quotient and equals twice this map.

Let $\Psi_p$ be the minimal polynomial of $h_1$, so $t^g\Psi_p(t+t^{-1})=1+\cdots+t^{p-1}$. Then $j^*\Psi_p(A)=0$, hence $\Psi_p(A)=0$ since $j^*$ has finite kernel. This gives the integral action of $\mathbb Z[h_1]=\mathcal O_K$. Indeed $\mathbb Z[\zeta_p]=\mathbb Z[h_1]+\zeta_p\mathbb Z[h_1]$ by the quadratic relation, and its real part fixed by conjugation is the first summand. It is the real multiplication of [BCDF, Proposition 2.25, Theorems 2.26 and 2.38](https://arxiv.org/pdf/2205.15861v5#page=16). Indeed scaling $u$ by $\sqrt{-h}$ changes $u+h/u$ to $\sqrt{-h}$ times the coordinate $u'-1/u'$ of their cover, preserving the rotations. On pullback the endomorphism is the sum of opposite rotations as in (2.29)–(2.31). Quadratic twisting preserves it as well.

The rational Tate module has rank two over $K\otimes\mathbb Q_r$ by comparison with rational homology, which has dimension $2g$ over $\mathbb Q$ and thus two over $K$. At each coefficient prime over $r$ its integral summand is torsion-free and hence free of rank two over the corresponding local ring. As $r\ne p$, reduction over $\overline{\mathbb F}_r$ therefore gives a **direct sum** of $g$ two-dimensional modules. On each, $\sigma-1$ has rank at most one, so total rank $g$ forces rank one on every summand. This argument concerns actual inertia before taking any local semisimplification.

On each twisted factor Frobenius acts on the quotient by $\eta$, by its action on the oriented loops. The determinant is cyclotomic, so the submodule has eigenvalue $\eta p$. The twisted action has conductor exponent one. The original action is its ramified quadratic twist by $\chi_\pi$, so it has conductor exponent two. Indeed wild inertia is trivial and twisting a transvection by the nontrivial tame sign leaves no inertia invariants. The projective inertia has order $r$ in either case. Over any local extension of ramification index $d$ the tame parameter is multiplied by $d$ up to a unit. Thus $r\nmid d$ precludes removal, even after a scalar twist. In particular over $K(\sqrt\pi)$ the scalar ramification disappears but the transvection still has order $r$. Every extension of degree bounded independently of $r$ has this property once $r$ exceeds that bound.

## The elliptic choices when the coefficient is one

For $k=0$ the [previous elliptic construction](CompanionExponent.md#unit-coefficient) uses $F_i=x^2+h_i xy+y^2$ for $0\le i\le g$, with $h_0=2$. As $p\mid x+y$ by (2), lifting the exponent gives $v(x+y)=g(n-1)$. Thus
$$
 v(F_0)=2g(n-1),\qquad F_i/\pi=(x+y)^2/\pi+\lambda_i xy\equiv i^2 x^2\bmod\pi\quad(i>0).
$$
For three distinct indices $i,j,l$ write $P=(h_j-h_l)F_i/\pi^2$ and $Q,R$ by cyclic permutation. Their sum is zero. Dividing by $\pi^2$ on the three factors is the integral normalization of the original elliptic model (scale the abscissa by $\pi^2$ and the ordinate by $\pi^3$). Use $w^2=t(t-P)(t+Q)$. Cyclic permutations just translate the roots. Swapping $j,l$ sends $(P,Q,R)$ to $(-P,-R,-Q)$, again translating the roots.

* **Index zero included.** Set $i=0$. Then $v(P)=2g(n-1)-1=m$, $Q\equiv-(jlx)^2$ and $R\equiv(jlx)^2$. Hence $c_4$ is a unit, $v(\Delta_{\min})=2m$, and the tangent square class is $-1$. The Tate parameter has valuation $2m\not\equiv0\bmod r$. The residual module has the same description as the semistable one above with sign $\left(\frac{-1}{p}\right)$, including persistence under bounded extensions.
* **All indices nonzero**, possible for $g\ge3$. All three normalized factors are units. Reduction is good, with $P\equiv(l^2-j^2)i^2x^2$ and cyclic versions for $Q,R$. Removing the common square $x^2$ gives exactly the reduction of this same elliptic construction at $(x,y)=(1,-1)$. That specialization is nonsingular for this choice of indices, since all $2-h_i$ used are nonzero. Their norms are supported on $p$, as are those of the differences $h_j-h_l$. It gives an elliptic curve over $K$ good outside $2p$, with the very same good trace and unramified residual module here. The specialization has zero target and is used only for comparison.

## What the test decides

For all sufficiently large $r$ the same global comparison prerequisites as in [the retained-prime proof](CompanionExponent.md#one-level-bound-and-the-trace) are available over $K$.

* For $k>0$ the mod-$p$ Legendre transvection used in [modularity](CompanionExponent.md#modularity-supplied-by-the-retained-prime) now comes from $p$ itself. The integral curve with roots $0,U,-V$ is multiplicative there with minimal discriminant valuation $2n$. Splitting and adjoining $\mu_p$ multiplies this valuation by $p-1$, still prime to $p$. The Tate parameter thus gives a transvection, and the [full-image argument](FreyDivisionFields.md#the-equality-supplies-a-transvection) applies. The coefficient prime $2$ supplies [potentially good reduction](CompanionExponent.md#potentially-good-reduction-at-a-bounded-place) and effective irreducibility at $r$. This works with either twist, since $\pi$ is a unit outside $\mathfrak p$, and potential good reduction is invariant under twisting.
* For $k=0$ use the elliptic curves above and the [elliptic modularity and irreducibility bounds](CompanionExponent.md#unit-coefficient). In particular there is no need to assume a bounded place of potentially good reduction for the coefficient-one Jacobian.
* In both cases [the calculation outside $2p$](CompanionExponent.md#every-moving-prime-of-the-target) and its elliptic version still remove the moving primes away from $r$ and give finite flatness at $r$, even for $r\mid z$. Absolute irreducibility ensures that the global residual comparison retains the local extensions computed on the given lattices. Taking a separate local semisimplification would discard precisely the transvection at issue.

For example take the [earlier effective cutoffs](CompanionExponent.md#one-level-bound-and-the-trace) $17,p,R_0,R_1$ with $B_0=p$ and also the narrow ray class number for
$$
 \mathfrak N=(2)^{2(1+g(1+v_2(M)))}\mathfrak p^2,\qquad
 M=|\mathrm{GL}_{2g}(\mathbb F_3)|\,|\mathrm{GL}_{2g}(\mathbb F_5)|.
$$
Above their maximum the same weight and level theorem gives a parallel weight-two form of trivial character and level dividing $\mathfrak N$. The factor at $\mathfrak p$ has the exact residual exponent computed above. This is a coarse bound at $2$.

At the multiplicative place the trace on the **full** representation of a lift of arithmetic Frobenius, after removing the ramified sign if present, is $\eta(1+p)$. This is compatible with a Steinberg target of sign $\eta$, whose bad-prime coefficient is $\eta$. The good-prime Hasse bound on a two-dimensional unramified representation cannot be imposed here.

In fact an explicit modular target realizes the same local action. Put $\lambda=h_1-1=1-\pi$ and use
$$
 E_*:\quad w^2=t(t-1)(t-\lambda).
$$
Here $\lambda=(1+\zeta_p^3)/(\zeta_p(1+\zeta_p))$ is a unit since $p\ge5$ and both cyclotomic sums have absolute norm one. This curve has good reduction outside $2p$ and split multiplicative reduction at $\mathfrak p$ with $v(\Delta_{\min})=2$. Choose a positive odd $j$ prime to $p$ for which $\left(\frac{j}{p}\right)=\eta$, and twist by the real cyclotomic unit
$$
 u_j=\zeta_p^{(1-j)/2}\frac{1-\zeta_p^j}{1-\zeta_p}.
$$
Its reduction is $j$, so we get the required sign. For the original ramified type twist additionally by $\pi$. These curves and the good specialization above are modular over $K$ by the [same elliptic modularity theorems](CompanionExponent.md#unit-coefficient). Their conductors divide the common allowance $\mathfrak N$. At $\mathfrak p$ this follows from the indicated types. At $2$ the field is unramified, so the [torsion-extension and Serre bounds](CompanionExponent.md#one-level-bound-and-the-trace) give residual conductor exponent at most $2(2+v_2(M))$. The Swan conductor is unchanged on reduction since the finite wild image is a 2-group and $r$ is odd (averaging commutes with reduction). The characteristic-zero tame contribution is at most two, still within $2(1+g(1+v_2(M)))$ since $g\ge2$.

To see the full residual match, divide out the common scalar characters locally. The tame generator and a Frobenius lift have matrices
$$
 \begin{pmatrix}1&u\\0&1\end{pmatrix},\qquad
 \begin{pmatrix}p&w\\0&1\end{pmatrix}
$$
over $\overline{\mathbb F}_r$, with $u\ne0$. The change of basis by
$\left(\begin{smallmatrix}1&w/(p-1)\\0&u\end{smallmatrix}\right)$
takes them simultaneously to the pair with $u=1,w=0$, since $r>p$. Wild inertia is trivial, so this proves local isomorphism. Restricting to an extension preserves it.

These targets demonstrate compatibility at $\mathfrak p$ in a bounded level space. No match at the exact dyadic level, preservation of a chosen pairing, or global residual isomorphism is asserted. The comparison curves are not claimed to come from three powers. The local computation starts on the genuine integers in (2) and holds whatever their additional whole-power conditions. The whole exponent $r$ makes the first summand of $(p-1)n-p$ vanish modulo $r$, leaving $-p$. To bound $r$ one still needs an independent restriction excluding compatible global targets or a different argument. No counterexample to that bound or to Beal follows.

[Lean checks](../lean/CharacteristicCompanion.lean) cover the algebra in the Dickson factorization, the distinct positions, the length and divisibility arithmetic, the elliptic sign and unit identities and the simultaneous matrix conjugation. The geometric and modular steps are written proofs.
