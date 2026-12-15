# Inertia on the conjugate binomial factor ratios

[Open question](../research/results/binomial.md#unramified-combinations-of-binomial-factor-ratios) · [Rank and kernel theorem](../research/results/binomial.md#global-rank-and-inertia-of-the-binomial-ratio-span) · [Root alternative](../proofs/BinomialFactorOrders.md)

## Exact test at every height

Take a primitive sum of three nonunit powers $N=U^a,V^k,Z^m$, with independently reduced labels (four or odd primes) and $m>k$ prime. We allow any $a$, including $a\ge m$. This includes a least counterexample with $U$ chosen to minimize the largest base prime. Neither minimality is needed. Write
$$
 V^k-D=\delta Z^m,\qquad D=\varepsilon N.
$$
For largest term $N,V^k,Z^m$ the signs $(\varepsilon,\delta)$ are $(+,-),(+,+),(-,+)$ respectively. Take $\alpha^k=D$ and a primitive $k$th root $\zeta$, with $\alpha$ real for odd $k$ and with $\zeta=i,\arg\alpha=0$ or $\pi/4$ according to the sign of $D$ for $k=4$. Put
$$
 K=\mathbb Q(\zeta,\alpha),\quad M=K(\mu_m),\quad
 F_i=V-\zeta^i\alpha,\quad R=F_0/F_1,\quad \prod_{i\bmod k}F_i=\delta Z^m.
$$

Assume **$R\notin K^{\times m}$**. Let $W$ be the $\mathbb F_m$-span of the classes of its conjugates in $M^\times/M^{\times m}$. Let $W^\circ$ be the kernel of all inertia restrictions, i.e. the classes giving everywhere unramified extensions of $M$ by adjoining an $m$th root.

**Theorem.** $W$ is the span of the individual $F_i$. Its rank and unramified subspace have the following exact descriptions. All places over $kmUV$ split for every class in $W^\circ$.

* For odd $k$ and irrational $\alpha$, $\dim W=k-1$. Either $W^\circ=0$ or $W^\circ=W$. The latter holds exactly when $k\nmid Z$ and the [test at the characteristic](#the-characteristic) passes on every factor. In particular if $m\nmid UV$ and $k>2\lfloor m/k\rfloor+1$, the kernel is zero, even when $m\mid Z$.
* For $k=4$ the possible contributions are a plane and a line. Each survives precisely when its [global and two local tests](#the-quartic-case) pass. If $2\mid Z$ both occur globally and neither survives.
* For odd $k$ and integral $\alpha$ the exact dimensions are $\deg P_G$ and $\deg P_G-\deg\operatorname{lcm}(P_k,P_m)$, for the [squarefree polynomials below](#the-rational-root-case). Here $k\mid Z$ kills just the trivial character at $k$.
* In every case, if $\gcd(k,Z)=1$ and either $a v_m(U)>k$ or $m^2\mid V$, **all** of $W\ne0$ survives. For odd $k$, if $0<a v_m(U)\le k$ or $v_m(V)=1$, **none** survives.

Thus a positive $r=\dim W^\circ$ gives, by [Kummer duality](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=235) and the [Hilbert class field](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=168), a quotient
$$
 \mathrm{Cl}\big(\mathcal O_M[1/(kmUV)]\big)\twoheadrightarrow
 \operatorname{Hom}(W^\circ,\mu_m)\simeq(\mathbb Z/m)^r.
$$
Indeed $M$ is totally imaginary and the Artin map kills the prime classes at the splitting places. Elsewhere unramifiedness suffices. The dual carries the cyclotomic action on its values. This concerns exactly the field $M$ and span $W$.

## From edges to factors

The [affine action and integral valuations](../proofs/BinomialFactorOrders.md#ideal-and-element-tests) apply here. The Galois group of $K$ acts by $i\mapsto ui+t\bmod k$. For odd $k$ either all translations occur or $D$ is a rational $k$th power, by taking the norm from $\mathbb Q(\zeta)$ of a putative root. In the latter case our chosen $\alpha$ is integral rational. For $k=4$ the [fourth power and second square result](../proofs/FourthPowerAndSquare.md) precludes square $N$ because the third label is $m\ge5$. A proper translation subgroup would give $\alpha^2\in\mathbb Q(i)$, forcing $N$ square. Thus the full affine group occurs for $k=4$ too. In all cases the action on $\zeta$ gives all multipliers.

The degree $[M:K]$ divides $m-1$, so the norm and Bézout give injectivity on global classes. The conjugates of the edge $(0,1)$ connect all indices, by the cycle of translations or the star from $0$ in the rational-root case. Therefore $W$ contains every difference $[F_i]-[F_j]$. Since $\sum [F_j]=0$ by the signed product and $m$ is odd, summing these differences recovers $k[F_i]$, and $m\nmid k$. In particular
$$
 P=\mathbb F_m^k/\langle(1,\ldots,1)\rangle \longrightarrow W,\qquad
 e_i\longmapsto[F_i]
$$
is onto. The Galois action on these classes factors through $\mathrm{Gal}(K/\mathbb Q)$ of order dividing $k\varphi(k)$, prime to $m$. The global kernel and the inverse image of $W^\circ$ are stable subspaces, since we test **all** places. The decompositions below have pairwise nonisomorphic simple constituents, each once. By semisimplicity a stable kernel is the sum of just those constituents it contains. One generator per constituent therefore suffices. There is no extra cancellation between different constituents.

For a representative $c=\prod F_i^{n_i}$ of such a generator, call its component **active** if $c\notin K^{\times m}$. This is an exact element test, equivalently absence of a linear factor of $T^m-c$ over $K$. One can instead use integral ideal valuations modulo $m$, then the class of the divided ideal, then the ordinary unit modulo $m$th powers as in the [predecessor](../proofs/BinomialFactorOrders.md#ideal-and-element-tests). In particular a vanishing local obstruction cannot certify activity.

## Away from the characteristic

Normalize each local valuation by $v(\ell)=1$ at its rational prime $\ell$. Away from $km$, every $F_i$ has integral ideal depth divisible by $m$. At $\ell\mid Z$ there is exactly one nonunit by separable reduction and the signed product, and elsewhere all are units. Adjoining an $m$th root of a unit gives at most an unramified extension by separability. At $\ell\mid U$ or $\ell\mid V$, the ratios reduce to $1$ or to roots of unity of order dividing $k$, hence split by Hensel. At $\ell\mid k$ with $\ell\nmid Z$ all ratios reduce to $1$ and split too.

For $\ell\mid\gcd(k,Z)$ put $D'=m v_\ell(Z)$. The [factor valuation calculation](../proofs/BinomialFactorOrders.md#ideal-and-element-tests) gives the following patterns.

* For prime $k=\ell$ there is one high index with depth $D'-1$, the others of depth $1/(k-1)$. With full translations high index zero occurs. The integral valuation of $R$ there is $e(D'-k/(k-1))$, with $e$ the ramification index in $K$ and $e/(k-1)\mid k$, so it is nonzero modulo $m$. With rational $\alpha$ the high index is always zero. The completion is $\mathbb Q_k(\zeta)$ with residue field $\mathbb F_k$, where every local unit lifts to an $m$th power since $m>k$.
* For $k=4$, choose a place with high index zero. The depths in cyclic order are $(D'-2,1/2,1,1/2)$. For the two constituents below the depths are $D'-3$ and $D'-2$. Multiplication by the ramification index dividing eight keeps both nonzero modulo $m$, even at $m=5$.

These obstructions persist over $M$ since the new ramification index is prime to $m$. An indivisible valuation forces ramification. The separate character argument below identifies the whole kernel in each case.

## The characteristic

Here we use the [strict-ordering argument](../proofs/RadicalInertia.md#when-both-outside-degrees-are-prime-to-the-largest-exponent) on one field and keep the individual components. The earlier hypothesis that both outside labels are below $m$ is unnecessary. We check the local exception separately.

For a completion $J$ of $K$ above $m$ lacking $\mu_m$, a class from $J$ unramified over $J(\mu_m)$ must already be an $m$th power in $J$. Indeed the Kummer character of such a class is invariant under $\mathrm{Gal}(J(\mu_m)/J)$ for the natural action on characters with values in $\mu_m$. On unramified characters this action is cyclotomic, since conjugation acts trivially on the residue Frobenius quotient. The invariant subspace is zero. Descend the resulting local power by the prime-to-$m$ norm. We will also use that any $1+x$ with $v(x)>m/(m-1)$ is an $m$th power. Taking $1+x/m$ as a first root improves the error strictly by the binomial expansion, and iteration converges by discreteness and completeness.

### Unramified coefficient field at m

If $m\nmid U$, all $J$ are unramified by separable reduction of $T^k-D$, and lack $\mu_m$. For arithmetic Frobenius $\phi$ at a place $w\mid m$ define
$$
 \Lambda_w(F_i)=\frac{u_i^m/\phi(u_i)-1}{m}\bmod m,\qquad
 u_i=m^{-v_w(F_i)}F_i.
$$
The depth removed is a multiple of $m$ by the product. On units this logarithmic digit is additive under multiplication, and for a Teichmüller unit times $1+mc$ it equals $-\bar\phi(\bar c)$. Thus its vanishing is equivalent to being a local $m$th power, by the preceding lifting inequality. Write $\Lambda_i$ for the column over **all** places above $m$, in $\mathcal O_K/m$. This map is Galois equivariant. A vector of exponents passes at $m$ exactly when its linear combination of columns vanishes. If $m\mid Z$, at each place the one nonunit column entry is minus the sum of the others by the product. Only unit computations modulo $m^2$ are required.

Two specializations are useful.

* If $m\mid V$, then $D$ is a local $m$th power by proximity to $-\delta Z^m$, so $\alpha$ is one by $\gcd(k,m)=1$. Thus $m^2\mid V$ suffices for all factors to split. When $v_m(V)=1$, the ratio $(F_i/F_j)\zeta^{j-i}$ for $i\ne j$ differs from one at depth one. Its class ramifies, since an $m$th power reducing to one has depth at least two in $J$.
* If $m\nmid UV$, all columns vanish exactly when the monic polynomial with roots the $m$th powers of the roots of $f(T)=(T+V)^k-D$ equals $f$ modulo $m^2$. Indeed the roots $-F_i$ are distinct modulo $m$, so matching modulo $m^2$ must follow Frobenius, and the nonunit case follows by the product. In particular simultaneous vanishing requires $k\le 2\lfloor m/k\rfloor+1$ by the [finite logarithm argument](../proofs/PowerRadicals.md#an-integral-polynomial-test). Explicitly, put $m=hk+t$ with $1\le t<k$, $w=D/V^k\bmod m$. The rootwise Frobenius congruences give $\sum_{j=1}^{m-1}z^j/j=c_0+c_1z^m$ on $z^k=w$ with common constants, since $\phi(\beta)/\beta^m$ is the same root near one of $D^{1-m}$ for every $\beta^k=D$. Reducing by $z^k-w$, the coefficients at $1\le i<t$ and $t<i<k$ force zeros at $i$ of $\sum_{j=0}^{h}w^j/(T+jk)$ and $\sum_{j=0}^{h-1}w^j/(T+jk)$ respectively. The numerators have nonzero value at zero after clearing denominators. Hence $t-1\le h$ and $k-t-1\le h-1$. This uses one ordering, permits $m\mid Z$, and places no restriction on $a$.

### When m divides U

Write $d=a v_m(U)\ge3$. Now $V$ is a local $m$th power since $V^k$ differs from $\delta Z^m$ at depth $d$ and $m\nmid k$. If $d>k$, then $d/k>m/(m-1)$ except possibly at $k=4,m=d=5$. There $a=5$ by reduction of the labels, and
$$
 (\varepsilon U)^5+(\delta Z)^5=(V^2)^2
$$
is a nontrivial primitive signed solution excluded by [Darmon–Merel, Main Theorem, part 2](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2). Thus $d>k$ makes $1-\zeta^i\alpha/V$ and all factors local powers.

If $d\le k$, each $F_i/F_j$ with $i\ne j$ differs from one at depth $d/k\le1$. For $k<m-1$ the absolute ramification index in $J$ is at most $k$ since adjoining $\zeta$ is unramified. Thus $J$ lacks $\mu_m$. A putative local root $1+x$ has $v(x)\ge1/k$, and its $m$th power has depth at least $\min(m/k,1+1/k)>1$, impossible. For $k=4,m=5$ the completion of $M$ has ramification index four. In $\mathbb Q_5(\mu_5)$ the fourth roots of unity are already present and the integral valuation of $D$ is divisible by four, leaving only a unit fourth root to adjoin, an unramified operation. Even in any unramified extension of this completion, a putative root has $v(x)\ge1/4$ and hence fifth power depth at least $5/4$. This proves ramification without assuming splitting. The quartic line below can nevertheless split because its two leading terms cancel.

## Full translations at odd prime degree

Over an algebraic closure of $\mathbb F_m$, translation has $k$ distinct character lines on the permutation module. We removed the constant line, and the multipliers permute the other $k-1$ lines transitively. Thus $P$ is absolutely simple. The missing root makes $P\to W$ nonzero, so it is an isomorphism. Any ramification on one factor kills the entire inertia kernel. This gives the first assertion by the local tests, including the obstruction at $k\mid Z$.

## The quartic case

Translation has two orbits of nonconstant characters under inversion, namely indices $\{1,3\}$ and $\{2\}$ modulo four. This gives an absolutely simple plane of opposite differences and a line of alternating sums. Representatives are
$$
 \gamma=F_0/F_2,\qquad \eta=F_0F_2/(F_1F_3)=(V^2-\alpha^2)/(V^2+\alpha^2).
$$
The global tests may be made in $\mathbb Q(\alpha)$ and $\mathbb Q(\alpha^2)$ respectively by prime-to-$m$ descent. If $b_\gamma,b_\eta$ denote activity indicators, $\dim W=2b_\gamma+b_\eta$. At least one indicator is one. When $2\mid Z$, the two valuations computed above prove both are one and $W^\circ=0$.

For odd $Z$, retain in $W^\circ$ exactly the active components that pass their column in the table.

| Situation | Plane | Line |
| --- | --- | --- |
| $m\mid U,\ d>4$, or $m^2\mid V$ | passes | passes |
| $0<d=a v_m(U)\le4$, or $v_m(V)=1$ | fails | passes |
| $m\nmid UV$ | $\Lambda_0-\Lambda_2=0$ | $\Lambda_0-\Lambda_1+\Lambda_2-\Lambda_3=0$ |

Indeed, at $m\mid U$ the depth of $\eta-1$ is $d/2\ge3/2$, and at $m\mid V$ that of $\eta+1$ is $2v_m(V)\ge2$. Both suffice by lifting.

If $m\mid Z$ the last row simplifies further. Reindex at each place by starting with its unique high index $h$. Then $\zeta^h\alpha\equiv V\bmod m^2$, and the other factors are congruent to $V(1-\zeta^i)$ for offsets $i=1,2,3$. Let $A=\Lambda_w(V)$ and $B=\Lambda_w(2)$ in $\mathbb F_m$, independent of $w$. Since $(1\pm i)^2=\pm2i$ for the imaginary unit, the four entries starting at $h$ are
$$
 (-3A-2B,\ A+B/2,\ A+B,\ A+B/2).
$$
The first follows from the signed product. The plane passes exactly for $4A+3B=0$ and the line for $4A+2B=0$. Indeed one tests both opposite differences on the plane, and changing the initial index preserves the line.

## The rational root case

Here $k$ is an odd prime, $\alpha\in\mathbb Z$ can have either sign and $K=\mathbb Q(\zeta)$. Choose a generator $g$ modulo $k$. With $T=X^{k-1}-1$, identify $P$ with the regular module $\mathbb F_m[X]/T$ via $X^j\mapsto e_{g^j}$. The missing basis vector satisfies $e_0=-\sum_{i\ne0}e_i$. Multiplication by $X$ acts as $\zeta\mapsto\zeta^g$. The polynomial $T$ is squarefree.

**Global rank.** For each monic irreducible $h\mid T$ use the coefficient vector of $T/h=\sum c_jX^j$ and form $C_h=\prod_jF_{g^j}^{c_j}$ with any integral lifts. Set
$$
 P_G=\prod_{h:\ C_h\notin K^{\times m}}h.
$$
Indeed $T/h$ generates the simple constituent belonging to $h$ by the Chinese remainder theorem. Thus $W$ has precisely these constituents and dimension $\deg P_G>0$. In particular $X-1$ occurs exactly when $k\mid Z$. Its product is $\delta Z^m/F_0$ with $F_0=V-\alpha$ rational. Outside $k$ its valuations are multiples of $m$, and at $k\mid Z$ its denominator factor $F_0$ has depth $m v_k(Z)-1$. Thus if $k\mid Z$ this product represents the rational class of $k$ itself. Its digit at $m$ vanishes exactly for $k^{m-1}\equiv1\bmod m^2$.

**Local losses.** Record a simple constituent in $P_\ell$ if its image ramifies somewhere above $\ell$. We get $P_k=X-1$ if $k\mid Z$ and $1$ otherwise. Indeed the other vectors have coefficient sum zero modulo $m$, so the equal depths on $i\ne0$ cancel modulo $m$ at $k$. The residue unit test above gives splitting.

To compute $P_m$, expand the column of $F_1$ as
$$
 \Lambda_1=\sum_{j=0}^{k-2} b_j\zeta^{g^j}\quad\text{in }\mathcal O_K/m,
 \qquad B(X)=\sum_j b_jX^j.
$$
This is a basis since $1,\zeta,\ldots,\zeta^{k-2}$ is one locally at $m\ne k$ by separability, and multiplication by $\zeta$ shifts it to the desired powers. The conjugate columns are cyclic shifts. The image of a vector $x(X)$ therefore has coordinates $xB\bmod T$. This vanishes precisely for $T/\gcd(T,B)\mid x$. Hence
$$
 P_m=T/\gcd(T,B),\qquad
 W^\circ=\bigoplus_{h\mid P_G/\operatorname{lcm}(P_k,P_m)} W_h,
$$
where the sum runs over monic irreducibles and $W_h$ denotes the simple piece of dimension $\deg h$. Both losses divide $P_G$, since a ramified class cannot vanish globally. This includes the case $m\mid Z$ with the high entry supplied by the product. For example when $m\mid V-\alpha$, the factors at $i,-i\ne0$ have equal digits since $V\equiv\alpha\bmod m^2$ and $(1-\zeta^i)/(1-\zeta^{-i})=-\zeta^i$. This kills the local image of the part on which inversion acts by $-1$. Its global activity still requires proof.

If $m\mid\alpha V$, then $P_m=1$ for $m^2\mid\alpha V$ and $P_m=T$ for $v_m(\alpha V)=1$. In the latter case remove the local $m$th-power prefactors $V$ or $-\zeta^i\alpha$ as above. The digits for $i\ne0$ are a fixed nonzero scalar times the Frobenius images of $\zeta^i$ or $\zeta^{-i}$, respectively. They form a basis. In particular this shallow case itself forces $k\mid Z$ and $k^{m-1}\not\equiv1\bmod m^2$ by the trivial constituent calculation. For $m\mid U$, $a v_m(U)=k v_m(\alpha)$ here.

## Scope and replay

Every local loss uses the actual signed product. The proof gives an exact inertia kernel without assuming a small class number or an independently chosen prime. Passing the local tests on a chosen generator means passing them at all conjugate places. The classification imposes no extra hypothesis on $m$ relative to $a$. In the full translation case with $\gcd(k,Z)>1$, for example, **no combination works**, regardless of unit calculations. This is a conditional obstruction. No primitive three-power equality in a zero-kernel configuration has been exhibited, and we have not proved that the equality avoids all such configurations. In the reducible modules local survival also needs global activity. Even a positive kernel gives no bound on the required class groups, no forced order prime on $U$, and no exclusion of Beal counterexamples on its own.

[Lean checks](../lean/BinomialRatioInertia.lean) cover recovery from differences, cyclic annihilation, the quartic projections, depths and digits, and the strict lifting threshold for $k<m-1$. The [earlier numerator lemma](../lean/ThreePowers.lean) checks the partial-fraction zero count. The Galois, valuation, Kummer and class field arguments are written proofs. Replay from this checkout with Mathlib available.

```sh
lake env lean lean/BinomialRatioInertia.lean
{ printf 'import Mathlib.Tactic\nnamespace Beal\nopen Polynomial\n'; sed -n '/^theorem radical_partial_fraction_bound /,/^$/p' ThreePowers.lean; printf '#print axioms radical_partial_fraction_bound\nend Beal\n'; } | lake env lean --stdin
```
