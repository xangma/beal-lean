# A necessary prime divisor of the even right-hand base

Under the hypotheses of the [uniform parity argument](UniformParity.md), let $p\ge13$, $K=\mathbb Q(\sqrt5)$, $t=-B^5/A^3$ and $J=\operatorname{Jac}(C_t)$. For each coefficient prime $\lambda\mid p$, we already have

$$330\mid C,\qquad J[\lambda]^{\rm ss}=\theta\oplus\theta\omega,$$

where $\theta$ cuts out $\mathbb Q(\zeta_{15})^+/K$ and $\omega$ is the mod-$p$ cyclotomic character. We prove that $C$ has a rational prime divisor $\ell\nmid 330p$ with $N(v)\equiv1\bmod p$ for a place $v\mid\ell$ of $K$. Thus $\ell\equiv1\bmod p$ if it splits in $K$, and $\ell\equiv\pm1\bmod p$ if it is inert. Since $p-1$ and $p+1$ are even and larger than 2, $\ell\ge2p-1$. In particular $330\ell\mid C$ and $C\ge330(2p-1)$.

## Endomorphisms of the Frey surface

The surface has real multiplication by $\mathcal O_K$ over $K$ and totally toric reduction at $(2)$. Up to geometric isogeny, a decomposable surface with this multiplication must be a square $E^2$. For nonisogenous elliptic factors the projection of $K$ to either factor would embed a real quadratic field in $\mathbb Q$ or an imaginary quadratic field. Toric reduction also excludes a CM square, which has potentially good reduction. Hence in the decomposable case the geometric endomorphism algebra is $M_2(\mathbb Q)$. [Jaswal, Proposition 2.2, Lemma 2.22 and supplement §S1.1](https://doi.org/10.5281/zenodo.23149238)

Galois acts on that matrix algebra through a finite group of inner automorphisms fixing $K$ pointwise. A conjugating matrix therefore belongs to the centralizer $K^\times$ and is determined modulo $\mathbb Q^\times$. For $\sigma$ the nontrivial automorphism of $K$, the map $u\mapsto u/u^\sigma$ sends a finite-order class to a real root of unity. The only possible nonidentity class is that of $\sqrt5$. If this action occurred, every $g$ in its nonidentity coset would have trace zero on $V_pJ$. Indeed $V_pJ$ is the tensor product of the standard two-dimensional $M_2(\mathbb Q_p)$-module and a multiplicity space of dimension two. On the first factor the conjugating matrix has trace zero. On the other hand, the known residual trace on the full space is $2\theta(g)(1+\omega(g))$, also for inert $p$ by restriction of scalars. Thus $\omega=-1$ everywhere on the coset, forcing $\omega$ to be trivial on its index-two kernel. This contradicts $\omega(G_K)=\mathbb F_p^\times$, since $K\cap\mathbb Q(\zeta_p)=\mathbb Q$. [Skolem–Noether theorem](https://stacks.math.columbia.edu/tag/074P)

Thus in the square case all matrix units would be $K$-rational and $J$ would be $K$-isogenous to $E^2$ for some $E/K$. Semisimplification is invariant under isogeny, so the quadratic twist $E^\theta[p]$ has constituents $1,\omega$. A trivial submodule gives a $K$-rational point of order $p$. If the trivial character is the quotient, quotienting the elliptic curve by its stable $\omega$-line gives such a point on the isogenous curve. The quadratic torsion classification excludes every prime $p>13$, and Kamienny–Najman also exclude order 13 over this specific field of discriminant 5. [Kamienny–Najman, Theorems 1 and 3](https://doi.org/10.4064/aa152-3-5)

It follows that $J$ is geometrically simple. Over a finite extension where the endomorphisms are defined and the reduction torus splits, its geometric endomorphism division algebra acts on the two-dimensional rational character group of the torus. The action is faithful since every nonzero endomorphism is an isogeny. Its rational dimension is at most two, and it contains $K$. Therefore $\operatorname{End}^0_K(J)=\operatorname{End}^0_{\bar K}(J)=K$. [Jaswal, supplement, proof of Remark S1.2](https://doi.org/10.5281/zenodo.23149238)

Consequently Darmon's uniform large-image conjecture, applied with both fields equal to $K$, would exclude this branch for all sufficiently large $p$. Its conclusion would make $J[\lambda]$ irreducible. The conjectural constant is unspecified. The prime-divisor argument below uses no large-image conjecture. [PVT, Conjecture 1](https://arxiv.org/html/2512.17845v1#S1.Thmconj1)

## A nonsplit extension must ramify

Twist $J$ by $\theta$ and fix $\lambda\mid p$ with residue field $k$. The $\lambda$-adic representation is irreducible by Faltings's semisimplicity and endomorphism theorems. Its two residual characters $1,\omega$ are distinct. Ribet's lattice lemma lets us choose a stable lattice with a nonsplit reduction in the specified order

$$0\longrightarrow k\longrightarrow V\longrightarrow k(\omega)\longrightarrow0.$$

The nonzero extension class lies in $H^1(K,k(\omega^{-1}))$. The chosen lattice can differ from the natural Tate lattice. [Faltings's theorem](https://doi.org/10.1007/BF01388432) · [Ribet's lattice lemma, Proposition 2.1](https://math.berkeley.edu/~ribet/Articles/invent_34.pdf)

At $v\nmid p$ of good reduction the whole $p$-adic representation is unramified. The sextic is smooth away from $2,3,5$ and the primes dividing $C$, and $\theta$ is unramified outside 3 and 5. At any $v\nmid p$ of norm $q$, wild inertia has trivial image in the additive extension group. Frobenius acts on the tame $p$-quotient by $q$, and on the coefficient $k(\omega^{-1})$ by $q^{-1}$. Nontrivial inertia thus requires $q^2\equiv1\bmod p$. At the places above $2,3,5$ the integers $q^2-1$ are $15,80,24$, respectively. None is divisible by $p$.

For a place $v\mid C$ of residue characteristic greater than five, the fibre at $t=1$ has equation

$$y^2=(x^2-x-1)^2(5x^2-2x+1).$$

It has two ordinary nodes, rational over the residue field, at $x=\varphi,\varphi^\sigma$. Their branch square classes are $3(\varphi+2)$ and $3(\varphi^\sigma+2)$. Their product is $45=(3\sqrt5)^2$. Also $K(\zeta_5)=K(\sqrt{-(\varphi+2)})$ since $(\varphi-1)^2-4=-(\varphi+2)$. Thus $\theta=\eta_3\eta_5$ is exactly the branch character at both nodes. The normalization has genus zero. The two loops in the dual graph give a torus of rank two, split after twisting by $\theta$. A thickness greater than one subdivides a loop and gives the same character. Split multiplicative uniformization supplies a cyclotomic line in the local rank-two Tate representation at each $\lambda$. Its intersection with the chosen lattice is saturated, hence reduces to a $k(\omega)$-line. If $v\nmid p$ and $Nv\not\equiv1\bmod p$, this differs from the global trivial line, so $V$ splits locally. At $v\mid p$ with $p\mid C$ the lines are distinct on inertia already. [Lean branch identities](Signature3511.lean) · [Bosch–Liu, §4, toric uniformization](https://www.math.u-bordeaux.fr/~qliu/articles/rational-neron.pdf)

At $v\mid p$ with $p\nmid C$, the twist has good reduction. A stable lattice in the full Tate space is realized, up to homothety, by a $p$-power isogeny. If $p$ splits, combine the selected lattice with the other coefficient lattice first. The resulting variety has good reduction, and the $\lambda$-part of its $p$-torsion supplies a finite flat model of $V$. The generic trivial subspace has finite flat closure and the quotient is finite flat. Since the absolute ramification index is $1<p-1$, uniqueness of finite flat models identifies the closure with the constant group and the quotient with $\mu_p^{[k:\mathbb F_p]}$. Over the geometric residue field all points of the model come from the constant subgroup. Its map to the étale quotient is an isomorphism on the special fibre, hence an isomorphism of finite étale groups. The connected–étale sequence now splits, as does $V$ locally. [Raynaud, Corollary 3.3.6](https://www.numdam.org/articles/10.24033/bsmf.1779/)

## The unramified alternative

Suppose that no $v\mid C$ away from $30p$ has $Nv\equiv1\bmod p$. Over $L=\mathbb Q(\zeta_{5p})$ the extension class becomes an everywhere unramified additive character. It remains nonzero by inflation–restriction, since $[L:K]=2(p-1)$. By class field theory this gives a quotient of $\mathrm{Cl}(L)/p$ with $\operatorname{Gal}(L/K)$-character $\omega^{-1}$ after extending scalars. The abelian group $\operatorname{Gal}(L/\mathbb Q)$ has order prime to $p$. Its two characters extending $\omega^{-1}$ are $\omega^{-1}\eta^j$, $j=0,1$, where $\eta=(\frac{\cdot}{5})$. At least one would occur in the class group.

Write $n=5p$ and $\sigma_a(\zeta_n)=\zeta_n^a$. Stickelberger's theorem gives the integral class-group annihilator

$$ (2-\sigma_2)\frac1n\sum_{(a,n)=1}a\,\sigma_a^{-1}
   =\sum_{n/2<a<n,\ (a,n)=1}\sigma_a^{-1}, $$

using least positive representatives in both sums. Its value on $\omega^{-1}\eta^j$ modulo $p$ is $\sum_{n/2<a<n,\ (a,n)=1}a\,\eta(a)^j$. Put $p=2m+1$. Multiples of $p$ contribute zero. After omitting multiples of five, the interval comprises $5m+3,5m+4$ and the four nonzero residues in every block $5r+1,\ldots,5r+4$ with $m<r\le2m$. For $j=0$ the sum is $30m^2+30m+7=(15p^2-1)/2$. For $j=1$ each full block has weighted sum zero and the first two terms give 1. Both residues are nonzero. An annihilator with a nonzero eigenvalue excludes that character from the class group. This contradiction proves the required divisor exists. Since $p\ge13$ the place above 11 cannot supply it either. [Stickelberger's theorem](https://doi.org/10.1007/BF01721360) · [Lean half-interval sums](Signature3511.lean)

## The line that remains

The natural residual representation of the Frey surface is unramified outside $15p$ before and after the twist. If it were nonsplit with the trivial character as submodule, the same local argument and annihilator would contradict this unramifiedness. Thus the original twisted $J[\lambda]$ always has a $k(\omega)$-line, including when it is split. At either $v\mid11$, Frobenius has distinct eigenvalues $1$ and $11$ modulo $p$. The global cyclotomic line therefore equals the local toric line there. Moreover $v(t-1)=p\,v_{11}(C)\ge p$. These two conditions single out which line above a parameter near $t=1$ a global proof needs to exclude. [PVT, Theorem 2.1](https://arxiv.org/html/2512.17845v1#S2.Thmprop1) · [Jaswal, supplement, curves parametrizing stable lines](https://doi.org/10.5281/zenodo.23149238)

The integer equation itself has primitive local solutions near $t=1$ at any finite set of primes. For example take $B=1$ and a positive $C$ divisible by those primes and by 330. For each selected prime $q$, Hensel's lemma applied at $A=-1$ solves $A^3=C^p-1$ over $\mathbb Z_q$, since $p\,v_q(C)>2v_q(3)$. The outstanding question is whether a **global** line of the specified character can occur at a positive primitive solution. Neither the forced prime divisor nor the local solutions decide it.
