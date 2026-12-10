# The even right-hand base in the $(3,5,p)$ family

Under the hypotheses of the [uniform parity argument](UniformParity.md), let $p\ge13$, $K=\mathbb Q(\sqrt5)$, $t=-B^5/A^3$ and $J=\operatorname{Jac}(C_t)$. For each coefficient prime $\lambda\mid p$, we already have

$$330\mid C,\qquad J[\lambda]^{\rm ss}=\theta\oplus\theta\omega,$$

where $\theta$ cuts out $\mathbb Q(\zeta_{15})^+/K$ and $\omega$ is the mod-$p$ cyclotomic character. The two Frey representations together force **$65708269123530=2\cdot3\cdot5\cdot11\cdot19\cdot29\cdot31\cdot41\cdot59\cdot61\cdot79\mid C$** and **$A\bmod220\in\{1,89,131,219\}$**. Some prime $\ell\mid C$ has $Nv\equiv1\bmod p$ for a place $v\mid\ell$ of $K$. Hence $\ell\equiv\pm1\bmod p$ and $\ell\ge2p-1$. It is distinct from these eleven primes except when $(p,\ell)=(13,79)$ or $(29,59)$. [Joint order test at 79](#the-forced-prime-79) · [Restriction on the cubic base](#toric-splitting-at-a-common-parameter) · [Prime divisor](#the-unramified-alternative)

The companion minus motive is modular on this branch. **Any such solution forces both Frey representations to be reducible at every $\lambda\mid p$.** After their respective quadratic twists, both have semisimplification $\mathbf1\oplus\omega$. For the minus representation the decisive comparison is at 11. Lean checks the final congruence for every prime $p\ge13$. [Modularity](#modularity-of-the-minus-motive) · [Proof of reducibility](#the-minus-representation-at-the-varying-prime) · [Lean checks](../lean/Signature3511.lean)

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

It has two ordinary nodes, rational over the residue field, at $x=\varphi,\varphi^\sigma$. Their branch square classes are $3(\varphi+2)$ and $3(\varphi^\sigma+2)$. Their product is $45=(3\sqrt5)^2$. Also $K(\zeta_5)=K(\sqrt{-(\varphi+2)})$ since $(\varphi-1)^2-4=-(\varphi+2)$. Thus $\theta=\eta_3\eta_5$ is exactly the branch character at both nodes. The normalization has genus zero. The two loops in the dual graph give a torus of rank two, split after twisting by $\theta$. A thickness greater than one subdivides a loop and gives the same character. Split multiplicative uniformization supplies a cyclotomic line in the local rank-two Tate representation at each $\lambda$. Its intersection with the chosen lattice is saturated, hence reduces to a $k(\omega)$-line. If $v\nmid p$ and $Nv\not\equiv1\bmod p$, this differs from the global trivial line, so $V$ splits locally. At $v\mid p$ with $p\mid C$ the lines are distinct on inertia already. [Lean branch identities](../lean/Signature3511.lean) · [Bosch–Liu, §4, toric uniformization](https://www.math.u-bordeaux.fr/~qliu/articles/rational-neron.pdf)

At $v\mid p$ with $p\nmid C$, the twist has good reduction. A stable lattice in the full Tate space is realized, up to homothety, by a $p$-power isogeny. If $p$ splits, combine the selected lattice with the other coefficient lattice first. The resulting variety has good reduction, and the $\lambda$-part of its $p$-torsion supplies a finite flat model of $V$. The generic trivial subspace has finite flat closure and the quotient is finite flat. Since the absolute ramification index is $1<p-1$, uniqueness of finite flat models identifies the closure with the constant group and the quotient with $\mu_p^{[k:\mathbb F_p]}$. Over the geometric residue field all points of the model come from the constant subgroup. Its map to the étale quotient is an isomorphism on the special fibre, hence an isomorphism of finite étale groups. The connected–étale sequence now splits, as does $V$ locally. [Raynaud, Corollary 3.3.6](https://www.numdam.org/articles/10.24033/bsmf.1779/)

## The unramified alternative

Suppose that no $v\mid C$ away from $30p$ has $Nv\equiv1\bmod p$. Over $L=\mathbb Q(\zeta_{5p})$ the extension class becomes an everywhere unramified additive character. It remains nonzero by inflation–restriction, since $[L:K]=2(p-1)$. By class field theory this gives a quotient of $\mathrm{Cl}(L)/p$ with $\operatorname{Gal}(L/K)$-character $\omega^{-1}$ after extending scalars. The abelian group $\operatorname{Gal}(L/\mathbb Q)$ has order prime to $p$. Its two characters extending $\omega^{-1}$ are $\omega^{-1}\eta^j$, $j=0,1$, where $\eta=(\frac{\cdot}{5})$. At least one would occur in the class group.

Write $n=5p$ and $\sigma_a(\zeta_n)=\zeta_n^a$. Stickelberger's theorem gives the integral class-group annihilator

$$ (2-\sigma_2)\frac1n\sum_{(a,n)=1}a\,\sigma_a^{-1}
   =\sum_{n/2<a<n,\ (a,n)=1}\sigma_a^{-1}, $$

using least positive representatives in both sums. Its value on $\omega^{-1}\eta^j$ modulo $p$ is $\sum_{n/2<a<n,\ (a,n)=1}a\,\eta(a)^j$. Put $p=2m+1$. Multiples of $p$ contribute zero. After omitting multiples of five, the interval comprises $5m+3,5m+4$ and the four nonzero residues in every block $5r+1,\ldots,5r+4$ with $m<r\le2m$. For $j=0$ the sum is $30m^2+30m+7=(15p^2-1)/2$. For $j=1$ each full block has weighted sum zero and the first two terms give 1. Both residues are nonzero. An annihilator with a nonzero eigenvalue excludes that character from the class group. This contradiction proves the required divisor exists. Since $p\ge13$ the place above 11 cannot supply it either. [Stickelberger's theorem](https://doi.org/10.1007/BF01721360) · [Lean half-interval sums](../lean/Signature3511.lean)

## The line that remains

The natural residual representation of the Frey surface is unramified outside $15p$ before and after the twist. If it were nonsplit with the trivial character as submodule, the same local argument and annihilator would contradict this unramifiedness. Thus the original twisted $J[\lambda]$ always has a $k(\omega)$-line, including when it is split. At either $v\mid11$, Frobenius has distinct eigenvalues $1$ and $11$ modulo $p$. The global cyclotomic line therefore equals the local toric line there. Moreover $v(t-1)=p\,v_{11}(C)\ge p$. These two conditions single out which line above a parameter near $t=1$ a global proof needs to exclude. [PVT, Theorem 2.1](https://arxiv.org/html/2512.17845v1#S2.Thmprop1) · [Jaswal, supplement, curves parametrizing stable lines](https://doi.org/10.5281/zenodo.23149238)

The integer equation itself has primitive local solutions near $t=1$ at any finite set of primes. For example take $B=1$ and a positive $C$ divisible by those primes and by 330. For each selected prime $q$, Hensel's lemma applied at $A=-1$ solves $A^3=C^p-1$ over $\mathbb Z_q$, since $p\,v_q(C)>2v_q(3)$. The outstanding question is whether a **global** line of the specified character can occur at a positive primitive solution. Neither the forced prime divisor nor the local solutions decide it.

## The Kummer classes invisible at 11

The cyclotomic line in the twisted natural torsion is **unique**. Write its extension $0\to k(\omega)\to J^\theta[\lambda]\to k\to0$ as a Kummer class. The classes unramified away from $15p$ and finite flat above $p$ form

$$k[\varphi]\ \oplus\ k[3]\ \oplus\ k[\sqrt5].$$

Indeed, Kummer theory requires valuations divisible by $p$ away from $3,\sqrt5,p$. At $p$, the finite flat models of the two characters are unique since $K_v/\mathbb Q_p$ is unramified. The fibre over a quotient generator is a flat Kummer torsor, giving a unit class, and every unit gives a finite flat extension. The field has class number one, unit group $\langle-1,\varphi\rangle$, and principal primes $(3),(\sqrt5)$. Tensoring with $k$ gives the displayed space. [PVT, Theorem 2.1](https://arxiv.org/html/2512.17845v1#S2.Thmprop1) · [Raynaud, Corollary 3.3.6](https://www.numdam.org/articles/10.24033/bsmf.1779/) · [Flat Kummer sequence](https://stacks.math.columbia.edu/tag/03PK)

To see which inertia coordinates survive, let $d=t-1$ and $n=v_3(d)=p\,v_3(C)$. At 3 the sextic is $q^2h+d(10x^3+2+d)$ with $q=x^2-x-1$ and $h=5x^2-2x+1$. At each root $r$ of $q$ one has $h(r)=3(r+2)$ of valuation one. The coefficients of $x-r$ in $q,h$ are units, as is $10r^3+2=4(5r+3)$. The Newton polygon at $r$ has negative-slope vertices $(0,n),(2,1),(3,0)$. Two roots form a pair of depth $(n-1)/2$ and the third root is at distance of valuation 1 from each. The quadratic on the first segment is separable in residue characteristic 3. Over $K_{(3)}(\sqrt3)$ the roots split after unramified extension, and the two clusters of three have integral depth 2 and even cluster valuation 6. The semistable dual graph has one loop for each pair, connected by a bridge. Each loop has length twice the relative depth of that pair, or $2(n-3)$. [Dokchitser–Dokchitser–Maistret–Morgan, semistability criterion and Theorem 9.3](https://doi.org/10.1007/s00208-021-02319-y)

At 5 put $m=v_5(d)=p\,v_5(C)$, with $v_5(5)=1$. In the monic Frey model the five unit roots form a cluster of depth $1/2$ with two pairs of depth $(2m-3)/4$. Over $K_{(\sqrt5)}(\sqrt{\sqrt5})$ the absolute ramification index is four. Each quadratic pair splits after unramified extension there. The cluster of five has integral depth 2 and even cluster valuation 10. The two disjoint loops each have length $2(2m-5)$. [Jaswal, Lemma 2.19](https://doi.org/10.5281/zenodo.23149238) · [Cluster and graph lengths](https://doi.org/10.1007/s00208-021-02319-y)

In the loop bases the monodromy pairings are diagonal. Their entries reduce modulo $p$ to $-6$ at 3 and $-10$ at 5. Thus some tame inertia element acts by $1+N$ with $N^2=0$ and $\mathbb F_p$-rank two on the full $p$-torsion. Its square retains this rank and kills any quadratic twist. Since $N$ commutes with real multiplication, each coefficient factor has rank one for $N$, also when $p$ is inert by restriction of scalars. Inertia is nontrivial in the natural extension at both primes, so the extension is nonsplit and the cyclotomic submodule is its unique stable line. [SGA 7 I, exposé IX, §12](https://grothendiecksga.com/read/sga7/en/9-12.html)

At 3 and $\sqrt5$, localization in valuation coordinates takes $(a,b,c)$ to $(b,c)$, because all local units are $p$th powers. The Frey extension must therefore satisfy $bc\ne0$. At either prime above 11 every generator is a unit and raising to $p$ is bijective on $\mathbb Z_{11}^\times$. **Every class in this three-dimensional space restricts to zero at both places.** The abstract class $[3\sqrt5]$ meets all these tests for every prime $p\ge13$. To decide whether a Frey surface realizes such a class one needs an additional global condition. [The degree-20 test for $p=19$](Level19.md)

## The companion at 5

The minus Frey motive gives a second modular-method test on this branch. PVT compare it modulo $\sqrt5$, up to a common character twist over $K$, with the rational elliptic curve

$$E_t:\quad y^2+xy=x^3-t/432,\qquad j_t=\frac{432}{t(1-t)}.$$

**Only finitely many parameters $t=-B^5/A^3$ with $A,B>0$ coprime give $E_t$ a rational 5-isogeny.** This finiteness holds before imposing the right-hand power. [PVT, Remark 2.5](https://arxiv.org/html/2512.17845v1#S2.Thmprop5)

A rational 5-isogeny gives $s\in\mathbb Q^\times$ with $j_t=D^3/s$, where $D=s^2+10s+5$. This is the $X_0(5)$ parametrization in Chen's coordinate $125/s$. Put $R=s^2+4s-1$ and $H=s^2+22s+125$. The identity $D^3-1728s=R^2H$ gives a rational point on the quartic

$$X:\quad Y^2=DH,\qquad Y=\frac{(1-2t)D^2}{R},\qquad t=\frac{1-RY/D^2}{2}.$$

Neither $R$ nor $D$ vanishes at a rational $s$. The discriminants of $D,H$ are $80,-16$, and their difference is $H-D=12(s+10)$ with $D(-10)=5$. Hence the smooth projective quartic has genus one. Take $O=(0,-25)$ as origin. Here $t=0$, $s$ is a local parameter since $Y\ne0$, and $t(1-t)=432s/D^3$ shows that $t$ has a simple zero. [Chen, §3](https://doi.org/10.1112/S1461157000000929) · [Lean identities](../lean/Signature3511.lean)

Choose an integral Weierstrass equation for $(X,O)$ and write $x(P)=a/b^2$ in lowest terms with $b>0$. Outside a fixed finite set $S$ of primes, every $\ell\mid b$ satisfies $v_\ell(b)=v_\ell(t(P))$. Indeed $P$ then reduces to $O$ and $v_\ell(-x/y)=v_\ell(b)$. At $O$ the function $t/(-x/y)$ is a regular unit. After removing finitely many primes it stays a unit on a neighborhood of the origin section in the smooth model. The positive valuations of $t(P)=-B^5/A^3$ are multiples of five. Thus $b=d n^5$, with the exponents of $d$ supported on $S$ and between zero and four. For each of these finitely many $d$, the integral change of model $x'=d^2x,\ y'=d^3y$ gives $x'(P)=a/(n^5)^2$ in lowest terms. The denominator theorem of Everest, Reynolds and Stevens gives only finitely many such points on each model. This proves the assertion. [Everest–Reynolds–Stevens, Theorem 1.1](https://doi.org/10.1112/blms/bdm061)

For a solution in our branch, $v_2(1-t)=p\,v_2(C)>0$. Every exceptional $t$ thus gives finitely many possible prime exponents, each dividing this explicit valuation. The proof gives no numerical cutoff. [Lean valuation identity](../lean/Signature3511.lean)

For all other parameters in this branch, $E_t[5]$ is absolutely irreducible even over $\mathbb Q(\zeta_5)$. Indeed $v_5(j_t)=-p\,v_5(C)<0$. Tate uniformization gives diagonal characters $\psi,\psi\bar\chi_5$ at 5 with $\psi$ quadratic or trivial. An element $g$ of inertia over $\mathbb Q_5$ with $\bar\chi_5(g)=2$ has distinct eigenvalues in $\mathbb F_5$ and nonzero trace. A globally invariant geometric line would therefore be defined over $\mathbb F_5$ and give a rational 5-isogeny. If $G_{\mathbb Q(\zeta_5)}$ fixed exactly one line it would be globally invariant. If it fixed exactly two, the cyclic quotient of order four would exchange them via its generator $g$, forcing trace zero. If it fixed three or more, its projective image would be trivial, making the global projective image cyclic and again giving an invariant geometric line. This proves absolute irreducibility for all sufficiently large $p$ in the branch. [Tate uniformization and Galois action, §9](https://samirsiksek.github.io/siksek.github.io/modcurves2.pdf)

## Modularity of the minus motive

**The minus motive is modular for every putative solution on this branch, including the finite 5-isogeny exceptions.** For the absolutely irreducible case this is the lifting criterion in PVT Remark 2.5. To handle a rational 5-isogeny we first establish ordinarity at the unique place of $K$ above 5. [PVT, Remark 2.5 and §3.1](https://arxiv.org/html/2512.17845v1#S2.Thmprop5)

Put $u=1/t$ and $m=v_5(u-1)=p\,v_5(C)\ge13$, normalized by $v_5(5)=1$. The hypergeometric parameters $(1/6,-1/6;1/5,-1/5)$ give the Euler cover of degree $30$ with exponents $(-1,-11,11,-6)$. The weight-two realization of the minus motive comes, up to finite twist, from a factor of its Jacobian. Over a finite extension absorb the constant $t^5$ to obtain

$$ y^{30}=x^{-1}\left(\frac{x-u}{x-1}\right)^{11}. $$

The degree here is the least common denominator of the four parameters in the general Euler construction. [Golfieri Madriaga–Pacetti, §2.1, equations (7)–(8)](https://arxiv.org/abs/2412.08804) · [PVT, Euler realization and weight normalization](https://arxiv.org/html/2512.17845v1#S2.SS2)

On the analytic domain $v_5(x-1)<5$ the ratio $T=(x-u)/(x-1)$ satisfies $v_5(T-1)>m-5$. It has an analytic thirtieth root there by the logarithm and exponential, which suffice when $v_5(T-1)>1+1/4$. The outer cover is consequently the restriction of $z^{30}=x^{-1}$. On $v_5(x-1)>3$ the unit $x^{-1}$ has a thirtieth root. The inner cover normalizes to $z^{30}=T$ because $\gcd(11,30)=1$. On the first rational curve the omitted disk is $v_5(x-1)\ge5$ in the base, and on the second it is $v_5(T-1)\ge m-3$. Each disk lifts to thirty disjoint disks after adjoining $\mu_{30}$, by the same root series. Thus each domain is a projective line with thirty disks removed. Their intersection is thirty annuli over $3<v_5(x-1)<5$. The two domains are connected and contractible in the Berkovich topology. Their union has first Betti number $30-1=29$. Riemann–Hurwitz also gives genus 29, since all four branch points have index 30. The semistable genus formula therefore gives genus zero for every component and potentially totally toric reduction of the Jacobian. [Baker–Payne–Rabinoff, genus formula (4.18.1)](https://arxiv.org/pdf/1404.0279#page=15)

Let $V$ be the weight-two $5$-adic Tate representation of the minus factor. Over a finite Galois splitting extension, toric uniformization gives a cyclotomic subspace and a trivial quotient. Both have dimension one over the coefficient field in this factor, by its weights $0,1$. The cyclotomic subspace is intrinsic since the cyclotomic character has infinite image. It descends to the local decomposition group and the quotient has finite image. Globally $V$ is semisimple by Faltings and has nontrivial unipotent inertia at $11\mid C$ by PVT Theorem 2.3. Thus it is absolutely irreducible in characteristic zero. Its determinant is cyclotomic times a finite character in the weight-two normalization. [Toric uniformization](https://www.math.u-bordeaux.fr/~qliu/articles/rational-neron.pdf) · [PVT, Theorem 2.3](https://arxiv.org/html/2512.17845v1#S2.Thmprop3) · [Billerey–Chen–Dieulefait–Freitas, Theorem 2.8](https://arxiv.org/pdf/2205.15861#page=10)

If $E_t$ has a rational 5-isogeny, its residual characters $\alpha,\beta$ are defined on $G_{\mathbb Q}$. On $G_K$ the semisimplification of $V$ has these characters up to a common twist. The field cut out by their ratio over $K$ is the compositum of $K$ with the abelian field of $\alpha/\beta$ over $\mathbb Q$. The ratio takes value $-1$ at each complex conjugation. Its restriction to inertia at the place above 5 is $\bar\chi_5^{\pm1}$, nontrivial because $K_v=\mathbb Q_5(\sqrt5)$ is the quadratic subfield of $\mathbb Q_5(\zeta_5)$. Label the characters to match the ordinary quotient there. Dividing that quotient by the Teichmüller lift of its reduction gives a pro-5 character of finite order on inertia. These are the hypotheses of Skinner–Wiles Theorem A over the real abelian field $K$. Hence $V$ is Hilbert modular. [PVT, Proposition 3.2 and Remark 3.3](https://arxiv.org/html/2512.17845v1#S3) · [Skinner–Wiles, §4.5](https://doi.org/10.1007/BF02698855) · [Anni–Siksek, Theorem 2.3](https://msp.org/ant/2016/10-6/ant-v10-n6-p01-s.pdf#page=6)

## The companion level at 2

The same two analytic domains at 2 give potentially totally toric reduction. Here $v_2(u-1)\ge13$, and the root-series threshold is $v_2(30)+1/(2-1)=2<3$. The torus character lattice of the real-multiplication surface has rational dimension two and hence dimension one over $K$. Its finite inertia action commutes with $K$ and lies in $\{\pm1\}$. The toric Weil–Deligne decomposition gives, for each coefficient prime away from 2, a special representation with rank-one monodromy and this same finite scalar on inertia. Reduction modulo $\sqrt5$ detects the scalar. [Toric Weil–Deligne decomposition, Fact 2.6](https://research-information.bris.ac.uk/ws/files/198735914/explicit_root_numbers.pdf)

The comparison of the untwisted minus motive with $E_t[5]$ holds over $\mathbb Q(\zeta_{30})$, which is unramified at 2, so it holds on dyadic inertia. Since $v_2(j_t)=4-v_2(1-t)<0$, the finite scalar for $E_t$ is its Tate splitting character. Its squareclass is $-c_6(E_t)=1-2t\equiv-1\bmod8$. PVT define the specialized minus motive by twisting by $\sqrt A$, so its finite scalar on inertia is the character of $\sqrt{-A}$. As $K$ is unramified at 2 and $A$ is odd, this character is unramified for $A\equiv3\bmod4$ and has conductor exponent two for $A\equiv1\bmod4$. A special representation has exponent one in the unramified case and twice the character exponent in the ramified case. The respective characteristic-zero exponents are therefore **1 and 4**. PVT Proposition 3.15 lists 5 in its even-middle-base row. The stated substitution there gives $t\equiv1\bmod4$, for which its cited theorem gives 4 before the specialization twist. [PVT, (12), Proposition 3.2 and Proposition 3.15](https://arxiv.org/html/2512.17845v1#S3.SS4) · [Golfieri Madriaga–Pacetti, Theorem 7.2](https://arxiv.org/abs/2412.08804)

Twist by the character of $\sqrt{-1}$ when $A\equiv1\bmod4$. This preserves every odd-prime conductor and gives unipotent inertia at 2. The residual conductor exponent at 2 is then 0 or 1 for every $p\ge13$, according as monodromy vanishes or survives modulo the coefficient prime.

## The minus representation at the varying prime

Fix $\lambda\mid p$ and use the weight-two normalization of $\mathfrak h^-$. The two analytic domains used at 5 give potentially totally toric reduction at 3 as well. Indeed $v_3(u-1)=p\,v_3(C)\ge13$ and the thirtieth-root threshold is $v_3(30)+1/(3-1)=3/2<3$. The same two rational domains intersect in thirty annuli. At each of $2,3,5$ the finite action of inertia on the torus is a sign, since its rational character group has dimension one over $K$. At either odd residue characteristic there is just one nontrivial quadratic character of inertia. The quadratic extensions $K(\sqrt{-3})/K$ and $K(\zeta_5)/K$ ramify only at $(3)$ and $(\sqrt5)$, respectively, among finite places. Include each character if its local sign is nontrivial, and combine with the dyadic twist above. The resulting quadratic character $\Omega$ gives unipotent inertia at all three places and works for every $\lambda$. [Euler realization](https://arxiv.org/html/2512.17845v1#S2.SS2) · [Toric Weil–Deligne decomposition, Fact 2.6](https://research-information.bris.ac.uk/ws/files/198735914/explicit_root_numbers.pdf)

Write $V=\bar\rho^-_\lambda\otimes\Omega$. The polarized real-multiplication factor has cyclotomic determinant, as does its quadratic twist. The residual representation is finite flat above $p$ and unramified outside $30p$. At the three unipotent places wild inertia acts trivially and inertia fixes at least one dimension. Thus its prime-to-$p$ Artin conductor divides $\mathfrak N=(2)(3)(\sqrt5)$ of norm $180$. [PVT, §2.2 and Theorem 2.3](https://arxiv.org/html/2512.17845v1#S2.Thmprop3) · [Billerey–Chen–Dieulefait–Freitas, Theorem 2.8](https://arxiv.org/pdf/2205.15861#page=10)

Suppose $V$ were irreducible. Complex conjugation has distinct eigenvalues $1,-1$ in the residue field, so any geometric invariant line would already be defined there. The Taylor–Wiles restriction to $G_{K(\zeta_p)}$ is also absolutely irreducible. Indeed $K(\zeta_p)/K$ is cyclic and its unique quadratic subextension is ramified above $p$. If the restriction had an invariant line, its conjugates would give either a single global line, two lines stabilized individually over that quadratic subextension, or a scalar restriction and cyclic projective image. The two-line case is excluded by BCDF Lemma 6.9. Its hypotheses hold since $p$ is unramified in $K$ and the surface has good reduction above $p$ when $p\nmid C$, and multiplicative reduction when $p\mid C$. The twist is unramified there. [BCDF, Lemma 6.9](https://arxiv.org/pdf/2205.15861#page=37) · [PVT, Theorem 2.3](https://arxiv.org/html/2512.17845v1#S2.Thmprop3)

Apply level and weight lowering to the modular, totally odd $V$. It gives a parallel-weight-two Hilbert newform of level dividing $\mathfrak N$. Its nebentypus reduces to $1$ by the determinant. The narrow class number of $K$ is one and the residue-field unit groups at the three level primes have orders $3,8,4$. Thus the narrow ray class group at this squarefree modulus has order prime to $p$, and the nebentypus is trivial. [Baldi–Grossi, Theorem 3.4](https://doi.org/10.4153/S0008439520000569)

The eight divisor norms are $1,4,5,9,20,36,45,180$. Exactly three newform orbits occur, all rational. The table gives the Hecke eigenvalue at either of the two primes $v\mid11$. The published catalogue covers $K$ through level norm $4999$. [Catalogue completeness](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/Completeness) · [Bounds by field](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/browse/2/) · [Reproducible catalogue check](../scripts/verify_signature3511.py)

| Level norm | $a_v$ | Newform |
| ---: | ---: | --- |
| 36 | 2 | [36.1-a](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/2.2.5.1/holomorphic/2.2.5.1-36.1-a) |
| 45 | $-4$ | [45.1-a](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/2.2.5.1/holomorphic/2.2.5.1-45.1-a) |
| 180 | 0 | [180.1-a](https://www.lmfdb.org/ModularForm/GL2/TotallyReal/2.2.5.1/holomorphic/2.2.5.1-180.1-a) |

But $11\mid C$ gives multiplicative reduction at $v$ and $\Omega$ is unramified there. The two local diagonal characters take Frobenius values $s,11s$ with $s=\pm1$, by toric uniformization and the determinant. The unramified residual trace is therefore $\pm12$. The absolute differences from the table are $8,10,12,14,16$, whose prime factors are all at most 7. This contradicts the required congruence for every prime $p\ge13$. Twisting preserves invariant lines, so $\bar\rho^-_\lambda$ is reducible for every $\lambda\mid p$. [PVT, Theorem 2.3](https://arxiv.org/html/2512.17845v1#S2.Thmprop3) · [Lean trace exclusion](../lean/Signature3511.lean)

### The two characters

Let $\psi$ be a constituent of $V$. It is unramified away from $p$. At $p$ its two tame inertia weights are $a,b\in\{0,1\}$ by finite flatness and Raynaud's theorem. For split $p$ these are the cyclotomic exponents at the two places. For inert $p$ the inertia character is $\omega_2^{a+pb}$ for a fundamental character of level two. Put $\varphi=(1+\sqrt5)/2$ and $\epsilon=\varphi^2$. This unit is totally positive and its conjugate is $\epsilon^{-1}$. Global reciprocity on $\epsilon$ gives $\bar\epsilon^{a-b}=1$ in both cases. At the inert prime this uses $\bar\epsilon^p=\bar\epsilon^{-1}$. Since $\epsilon-1=\varphi$ is a unit, $\bar\epsilon\ne1$, so $a=b$. Now $\psi\omega^{-a}$ is unramified at every finite prime, hence trivial by narrow class number one. The determinant gives the other character. [Raynaud, Théorème 3.4.3 and Corollaire 3.4.4](https://www.numdam.org/articles/10.24033/bsmf.1779/) · [Jaswal, Proposition 6.4, Step 1](https://doi.org/10.5281/zenodo.23149238)

For the natural Tate lattice one can see unramifiedness at $v\mid C$, $v\nmid30p$, directly on the Euler curve. Over an unramified splitting extension the thirty roots of unity have distinct reductions. In the two rational charts the annulus $0<v(x-1)<v(u-1)$ lifts to thirty annuli of that same length. Thus every edge between the two components has length $v(u-1)=p\,v(C)$. The integral monodromy pairing is a multiple of $p$, so inertia acts trivially on the Jacobian's $p$-torsion. Pullback from the involution quotient is injective on $p$-torsion since its degree divides four, and the new part inherits this unramifiedness. [PVT, Euler quotient and Theorem 2.3](https://arxiv.org/html/2512.17845v1#S2.SS2) · [SGA 7 I, exposé IX, §12](https://grothendiecksga.com/read/sga7/en/9-12.html)

If $V$ had no $\omega$-line, it would be a nonsplit extension of $k(\omega)$ by $k$, where $k=\mathcal O_K/\lambda$. Its inverse-cyclotomic extension class is unramified away from $30p$. At the remaining non-$p$ places the tame inertia test above requires $p\mid (Nv)^2-1$, impossible for $Nv=4,9,5$. At $v\mid p$ the finite flat model splits locally by the connected–étale argument above for a constant submodule and multiplicative quotient. The class would therefore give an unramified $\omega^{-1}$-quotient over $\mathbb Q(\zeta_{5p})$, excluded by the Stickelberger calculation. Hence $V$ contains an $\omega$-line. [Local extension argument](#a-nonsplit-extension-must-ramify) · [Class-group exclusion](#the-unramified-alternative)

At either $v\mid11$ the trace of $V$ is now $12$ modulo $p$, forcing the toric sign $s=+1$ since $p\nmid24$. The eigenvalues $1,11$ are distinct, so the global $\omega$-line is the local toric line there. Thus both twisted Frey representations have a cyclotomic submodule and a trivial quotient. Their extension classes can differ. To exclude a solution by this route one must rule out a single primitive parameter $t=-B^5/A^3$ supporting both prescribed lines.

## Testing both lines at 31 and 61

Take $q=31$ or $61$ and suppose $q\nmid A^3+B^5$. The integral sextic then gives $J$ good reduction. Both primes split completely in $F=\mathbb Q(\zeta_{30})$, so $\theta$ is trivial at either place of $K$ above $q$. Quotient $J^\theta$ by the sum of its cyclotomic lines over all $\lambda\mid p$. The image of $J^\theta[p]$ on the quotient surface is the constant group $(\mathbb Z/p)^2$, including when $p$ is inert and the coefficient residue field has degree two. Good reduction is preserved by isogeny. This subgroup injects under reduction, also when $p=q$ since $K_v=\mathbb Q_p$ has ramification index $1<p-1$. Isogenous reductions have equal point counts, so $p^2\mid\#J(\mathbb F_q)$. [Integral model](Signature3511.md#further-forced-prime-divisors) · [Raynaud, Corollaire 3.3.6](https://www.numdam.org/articles/10.24033/bsmf.1779/)

Write $N_i$ for the count on $y^2=x^6+10Bx^3+12Ax+5B^2$ over $\mathbb F_{q^i}$. The genus-two Frobenius polynomial gives $\#J=(N_1^2+N_2)/2-q$. Scaling $(A,B)$ by $(h^5,h^3)$ preserves these counts. The $930$ and $3660$ pairs with $A^3+B^5\ne0$ give $37$ and $67$ orbits, including both axes. The table gives every case passing the square-divisor test. All have $AB\ne0\bmod q$ and $p\ne q$. [Lean point counts](../lean/SplitPrimeSieve.lean) · [Independent enumeration](../scripts/verify_signature3511.py)

| $q$ | $t\bmod q$ | $p$ | $\#J(\mathbb F_q)$ | $\operatorname{Tr}_{F/\mathbb Q}(\tau\bar\tau)$ | $8(q+1)^2-\operatorname{Tr}_{F/\mathbb Q}(\tau\bar\tau)\bmod p$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 31 | 15 | 41 | 1681 | 72 | 2 |
| 61 | 33 | 17 | 4624 | 32 | 1 |
| 61 | 28 | 59 | 3481 | 168 | 22 |
| 61 | 27 | 37 | 5476 | 128 | 25 |

For the minus representation put $u=1/t$, $T=(x-u)/(x-1)$ and take a character $\chi$ of order 30 on $\mathbb F_q^\times$. The trace on a primitive eigenspace of $Y^{30}=T^{11}/x$ is

$$\tau=-\sum_{x\in\mathbb F_q\setminus\{0,1,u\}}\chi(T^{11}/x).$$

This follows by projecting the point-count formula onto $\chi$. The four branch points are totally ramified and contribute zero on this eigenspace. Its Frobenius eigenvalues $\alpha,\beta$ have complex absolute value $\sqrt q$, so $\tau\bar\tau=q(\alpha+\beta)^2/(\alpha\beta)$. Scalar twists leave the trace-squared-over-determinant ratio invariant. The normalized minus representation has determinant $q$ and residual trace $q+1$ at every $\lambda\mid p$. Consequently $\tau\bar\tau\equiv(q+1)^2$ at every coefficient prime of $F$ above $p$. Since $p$ is unramified, its field trace must be $8(q+1)^2\bmod p$. Lean sums the eight conjugate characters using the Ramanujan sum for 30. Python multiplies the character sum by its conjugate in $\mathbb Z[\zeta_{15}]$. Every residue in the last column is nonzero. [Euler construction, §2.1](https://arxiv.org/abs/2412.08804)

Thus the two prescribed global lines force **$t\equiv1$ at both 31 and 61** for coprime $A,B$, even before imposing a global right-hand power. For a solution both primes divide $C$. The further prime divisor with $Nv\equiv1\bmod p$ is distinct from both since they split in $K$ and $p\nmid30\cdot60$. More generally, if $q>5$ splits in $K$ and $q\nmid C$, the same rational subgroup and the Weil bound give $p^2\le\#J^\theta(\mathbb F_q)\le(1+\sqrt q)^4$. Hence every such split prime with $(1+\sqrt q)^2<p$ must divide $C$. [The further divisor](#the-unramified-alternative)

## Testing the companion Jacobian at 19, 29, 41 and 59

For $q=19,29,41,59$, choose a place of $K$ above $q$. All four primes split. A prescribed cyclotomic line at every coefficient prime makes $p^2$ divide the order of the normalized Jacobian at good reduction, by the same quotient and torsion-injection argument used above. This includes $p=q$. The plus twist has $\theta(q)=-1,+1,-1,+1$ respectively. We enumerate the scaling orbits of all $A,B\bmod q$ with $A^3+B^5\ne0$, including both axes. At 19 and 41 the first Jacobian has no admissible square divisor. At 29 and 59 its five surviving cases have $AB\ne0$. The explicit companion is smooth at all five. At each $t$ we compute both quadratic-twist orders, covering every possible $D_A$ and either place above $q$. [Order and injection argument](#testing-both-lines-at-31-and-61) · [Companion curve and twist](CompanionPrym.md#deriving-the-companion-jacobian)

| $q$ | $t\bmod q$ | $p$ | First Jacobian order | Two possible companion orders |
| ---: | ---: | ---: | ---: | --- |
| 29 | 19 | 31 | 961 | 801, 981 |
| 29 | 9 | 31 | 961 | 821, 941 |
| 59 | 19 | 61 | 3721 | 3595, 3595 |
| 59 | 17 | 29 | 3364 | 3580, 3580 |
| 59 | 16 | 17 | 2601 | 3131, 4091 |

In every row both companion orders fail divisibility by $p^2$. Thus **every primitive common lift on this branch has $t\equiv1\bmod q$ at all four primes**. This conclusion uses the prescribed global lines before requiring an integral $p$th root. For a solution, $19\cdot29\cdot41\cdot59\mid C$. Together with the previous six primes this gives the ten-prime divisor above. The four new primes split in $K$ and among $18,28,40,58$ only $58$ has a prime divisor at least 13, namely 29. This gives $C\ge831750242070(2p-1)$ for $p\ne29$. [Lean kernel order calculations](../lean/SplitPrimeSieve.lean) · [Independent point counts](../scripts/verify_signature3511.py)

## The forced prime 79

**Every primitive common lift in this branch has $t\equiv1\bmod79$, for every prime exponent $p\ge13$.** Hence $79\mid C$ in any solution. Together with the preceding ten primes this gives $65708269123530\mid C$. Since 79 splits in $K$ and $79-1=2\cdot3\cdot13$, it can supply the further divisor of residue norm $1\bmod p$ only when $p=13$. At $p=19$ the primes 23 and 71 are also forced. The further divisor is distinct from all thirteen and at least 37. Thus $107301603478724490\mid C$ and $C\ge3970159328712806130$ at this exponent. [Inert prime 23](JointPoints19.md#the-remaining-2-kummer-class-at-23) · [Split prime 71](JointPoints19.md#selecting-the-global-lift-at-71)

Suppose $79\nmid A^3+B^5$. The normalized first Jacobian has good reduction. As in the order test at 31, its order over $\mathbb F_{79}$ must be divisible by $p^2$, including when $p=79$. Its twist is nonsquare, since $79=1\bmod3$ and $79=-1\bmod5$. There are 6162 good residue pairs in 81 scaling orbits, including both axes. For the 77 ordinary orbits use $(A,B)=(s^3,s^2)$ with $s=-t$. The remaining orbits come from the three cube classes on $A=0$ and the single fifth-power class on $B=0$. Point counts over $\mathbb F_{79}$ and $\mathbb F_{79^2}$ give exactly the following first-Jacobian orders admitting such a prime square. At each surviving $t$ both possible quadratic twists of the companion are smooth.

| $t\bmod79$ | $p$ | First order | Two companion orders |
| ---: | ---: | ---: | ---: |
| 75 | 23 | 4761 | 6039, 6679 |
| 41 | 17 | 7225 | 4895, 8095 |
| 34 | 19 | 5776 | 4624, 8464 |
| 32 | 73 | 5329 | 4351, 8831 |
| 31 | 17 | 4624 | 5696, 6976 |
| 30 | 71 | 5041 | 6079, 6719 |
| 26 | 89 | 7921 | 5839, 6479 |

In every row $p^2$ divides neither companion order. This rules out all 81 orbits and proves the claim before imposing a global $p$th power. At exponent 19 the first cover by itself leaves one ordinary residue, $t=34$. [Lean kernel enumeration](../lean/SplitPrimeSieve.lean) · [Independent finite-field counts](../scripts/verify_signature3511.py) · [Effect on the joint cover at 19](JointPoints19.md#the-forced-residue-disk-at-79)

## Finitely many global parameters for each exponent

**For each fixed prime $p\ge13$ there are only finitely many $t\in K\setminus\{0,1\}$ for which the twisted plus representation has a trivial quotient at even one $\lambda\mid p$.** This bounds the set of common parameters before imposing any power conditions on $t$ or $1-t$.

Fix $\lambda$ and put $k=\mathcal O_K/\lambda$. A trivial quotient gives a nonzero $G_K$-invariant $k$-linear functional on $J^\theta[\lambda]$. Over the punctured parameter line the nonzero functionals form a finite étale cover. Its geometric components correspond to the monodromy orbits on the nonzero vectors of the dual. The constant twist leaves geometric monodromy unchanged. Around $0$ and $\infty$ the eigenvalues are primitive fifth and third roots, respectively, also after reduction modulo $\lambda$. The monodromy at 1 is unipotent. The three generators have product one. A common invariant line is impossible, since the eigenvalues of orders 5 and 3 on it would have product one. The unipotent generator is nonidentity for the same reason, hence has order $p$ and a unique fixed direction $L$. [Pacetti–Villagra Torcomian, §2.1, equation (4)](https://arxiv.org/html/2512.17845v1#S2.SS1)

Take a covector orbit of size $d$ and let $f$ of its vectors lie on $L$. Some conjugate of $L$ differs from $L$. Its translates under the unipotent generator give $p$ distinct directions besides $L$ itself. Every conjugate direction contains $f$ vectors from the orbit, and they are disjoint off zero. Thus $(p+1)f\le d$. At $0$ and $\infty$ every cycle has length 5 and 3 respectively. At 1 there are $f$ fixed sheets and $(d-f)/p$ other cycles. The genus $g$ of the smooth completion therefore satisfies

$$2g-2=d-\frac d5-\frac d3-f-\frac{d-f}{p}
  \ \ge\ d\left(\frac7{15}-\frac2{p+1}\right)>0.$$

All components have genus at least two. Over a finite extension defining them, Faltings's theorem makes their rational points finite. This includes all the original $K$-points, and there are at most two $\lambda$ to consider. Determining these points and bounding $p$ uniformly remain open here. [Lean genus inequality](../lean/IsogenyCover.lean) · [Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*](https://geodesic.mathdoc.fr/item/IM_1983__73_143051/)

## Toric splitting at a common parameter

Write $\eta_d$ for the character of $K(\sqrt d)/K$, allowing the trivial character. For odd $A$ prime to 15 put $D_A=(-1)^{(A-1)/2}A$. At every $v\mid C$, the sign on the torus after the prescribed twist is **trivial for the plus representation and $\eta_{D_A}|_{G_{K_v}}$ for the minus representation**. The same formulas apply whenever $t=-B^5/A^3$ is this close to 1 at the place in question and at $2,3,5$. We give the depth and the descent explicitly.

Normalize $v_\ell(\ell)=1$ and assume $m=v_\ell(1-u)\ge13$. For the Euler covers write $y=t^{5/n}Y$, choosing the root near 1. The two base involutions $\gamma(x)=u/x$ and $\delta(x)=T$ lift as follows.

| $n$ | $Y^n$ | $\gamma(Y)$ | $\delta(Y)$ |
| ---: | --- | --- | --- |
| 15 | $x^2T^8$ | $u^{2/3}/Y$ | $Y^4/T^2$ |
| 30 | $T^{11}/x$ | $u^{1/3}/Y$ | $T^4/Y^{11}$ |

The identities $T(T(x))=x$ and $T(u/x)=u/T(x)$ verify that the lifts are commuting involutions. In the original coordinates $\gamma(y)=1/y$ and the two formulas for $\delta(y)$ are $t^{-1}y^4/T^2$ and $t^2T^4/y^{11}$. They are defined over $\mathbb Q(t)$. Their conjugations of the deck group generate $H=\operatorname{Gal}(F/K)$, acting freely on each orbit of four primitive characters. Projection of the invariant direct sum onto one character gives its rank-two Euler realization over $F$. [Pacetti–Villagra Torcomian, §2.2](https://arxiv.org/html/2512.17845v1#S2.SS2) · [General Euler equation (8)](https://arxiv.org/abs/2412.08804)

Use the outer domain $v_\ell(x-1)<m/2+1$ and the inner domain $v_\ell(x-1)>m/2-1$. On the outer domain one can extract an $n$th root of $T$ and on the inner domain one can extract an $n$th root of $x$, since the respective differences from 1 have valuation $>m/2-1>v_\ell(n)+1/(\ell-1)$. Over a splitting field each domain is a rational curve with $n$ disks removed. On their overlap $Y$ is close to a unique label $\zeta\in\mu_n$, giving $n$ annuli. The two vertices and $n$ edges have first Betti number $n-1$, the full genus by Riemann–Hurwitz. Their integral cycles give the torus character lattice up to duality. Orient the edges from outer to inner. Local Galois acts on their labels by its usual action on $\mu_n$. The involution $\gamma$ preserves orientation and sends $\zeta$ to $\zeta^{-1}$. The involution $\delta$ reverses orientation and raises $\zeta$ to $e=4$ or $-11$, respectively. [Two-domain calculation](#modularity-of-the-minus-motive) · [Semistable genus formula (4.18.1)](https://arxiv.org/pdf/1404.0279#page=15)

On the primitive part $\mathbb Q(\zeta_n)$ the quotient torus is therefore the simultaneous eigenspace $\sigma_{-1}=+1,\ \sigma_e=-1$, where $\sigma_j(\zeta_n)=\zeta_n^j$. Its $K$-dimension is one. Its local sign comes by restriction from a single character of $H$, independent of the place and specialization. Over $F(t)$ passage from the Euler factor to the weight-two hypergeometric system contributes at most the constant quadratic character of $-1$ after the Tate normalization. Indeed the parameter sums are zero, and $d-b=2/15,-1/30$ in the two cases. Two descents of the same absolutely irreducible generic system differ by a character of $H$ by Schur's lemma. Thus the two underlying families have global toric signs $\kappa_+,\kappa_-$ near 1, ramified at most over $2,3,5$. [Golfieri Madriaga–Pacetti, Definition 2.4, Lemma 2.5 and Remark 3](https://arxiv.org/html/2412.08804v2#S2.SS1.SSS1)

At each finite $v\nmid30$ we may specialize at $t=1-\ell^{13}$, where $\ell$ is its residue characteristic. The two nodes of the plus curve have branch character $\theta$. Hence $\kappa_+=\theta$ by Chebotarev. The minus specialization contributes $\eta_A$, so its sign after the prescribed twist is $\kappa_-\eta_A\Omega$. Its quotient by $\eta_{D_A}$ is unramified away from $2,3,5$ because $A/D_A=\pm1$. At those three primes $\Omega$ cancels toric inertia and $D_A\equiv1\bmod4$ is prime to 15, so the quotient is unramified there too. Narrow class number one gives $\kappa_-\eta_A\Omega=\eta_{D_A}$. For a solution the required depth is $v_\ell(1-u)=p\,v_\ell(C)$ at every $\ell\mid C$. [Branches of the two nodes](#a-nonsplit-extension-must-ramify)

For $v\mid C$ with $v\nmid p$, write $s=\eta_{D_A}(\mathrm{Frob}_v)$. The two local diagonal characters give $s(1+Nv)\equiv1+Nv\bmod p$. Thus $s=+1$ whenever $p\nmid Nv+1$. At 5 and 11 this forces $D_A$ to be a square in both residue fields. Since $-1$ is a square modulo 5, $A\equiv\pm1\bmod5$. Modulo 11 the equation gives $A^3=-B^5=\pm1$ and cubing is bijective, so $A=\pm1\bmod11$. As $-1$ is a nonsquare modulo 11, the sign of $A\bmod11$ must match $(-1)^{(A-1)/2}$. This yields **$A\bmod220\in\{1,89,131,219\}$**. [Lean residue calculation](../lean/Signature3511.lean)

## Common parameters at finitely many places

**For every fixed prime $p\ge13$ and every finite set $S$ of rational primes, there are positive coprime $A,B>1$ with one parameter $t=-B^5/A^3$ satisfying the power equation locally and carrying both prescribed local cyclotomic lines at all places over $S$.** Choose $M>0$ divisible by $9$, $65708269123530$, $p$ and every prime of $S$. Set

$$ A=M^p/3-1,\qquad B=1+A M^{2p}. $$

Then $\gcd(A,B)=1$ and $D_A=-A$. Expanding $A^3+1$ and factoring $B^5-1$ gives

$$ A^3+B^5=M^p U,\qquad U\in\mathbb Z,\qquad U\equiv1\bmod M^{p-1}. $$

At every $\ell\mid M$, Hensel's lemma makes $U$ a $p$th power in $\mathbb Q_\ell$, including at $\ell=p$ since $p-1>2v_\ell(p)$. Thus there is a local $C_\ell=M U^{1/p}$ with $v_\ell(C_\ell)=v_\ell(M)$. Also $v_\ell(1-u)=p\,v_\ell(M)$ and $-A=1-M^p/3$ is a local square, including at 2. The preceding torus calculation makes both local signs trivial. The cyclotomic Tate subspace of each split torus meets the natural lattice in a saturated line and gives the prescribed residual character, also above $p$. [Lean integer identity and coprimality](../lean/Signature3511.lean) · [Toric uniformization, §4](https://www.math.u-bordeaux.fr/~qliu/articles/rational-neron.pdf)

As $M$ runs through multiples of the chosen primes, $|t|>A^2M^{10p}$ grows without bound. One may also include a prime $r\equiv1\bmod 5p$ in $M$ to realize the required divisibility at a further split place. Thus infinitely many distinct negative rational parameters pass the specified local tests at every place in $S$. At a supplied global point of the first cover, the companion Jacobian now decides whether the second prescribed line exists over the same rational $t$. Enumerating the common points and imposing a single integral right-hand power remain open. [Global finiteness for fixed $p$](#finitely-many-global-parameters-for-each-exponent) · [Global lifting test](CompanionPrym.md)
