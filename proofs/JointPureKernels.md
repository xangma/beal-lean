# Simultaneous local powers in the two pure fields

For a primitive equality of nonzero signed integers
$$a^d+c^e=B^p,$$
let $d,e$ be distinct odd primes and $(p,de)=1$. In the ordering $(R,S)=(d,e)$ or $(e,d)$ put $E_R=\mathbb Q(\alpha_R)$, $\alpha_R^R=B$. Write $V_S(E_R)$ for the classes in $E_R^\times/E_R^{\times S}$ whose finite valuations are multiples of $S$. Write $K_{R,S}(B)$ for the subspace locally an $S$-th power at every place above $B$. If $|B|=2^kL$ with $k\ge1$ and $L$ odd and squarefree, $d,e\ge7$, and $p$ is a prime above an effective cutoff depending on $d,e$, the equality forces $de\mid B$ and supplies a nonzero class in **each** kernel. [Integral factors and nontriviality](MiddleRayRanks.md)

Both kernels can survive on the same squarefree $B$ with $dep\mid B$, including a forced trace prime and a dominant prime passing the period comparison. For every outside pair and every prescribed finite set of middle primes there are also infinitely many simultaneous survivors with bounded odd multiplicities. The actual two binomials give a further exclusion at primes of the **outside** bases, even when both kernels survive.

## What localization at the middle primes adds

If $q\mid B$, $q\ne S$ and $R\nmid v_q(B)$, **every** class of $V_S(E_R)$ is an $S$-th power at the unique place above $q$. The valuation of $\alpha_R$ gives total ramification of degree $R$. The rational norm of a virtual unit is an $S$-th power by its valuations and odd $S$. Multiply locally by an $S$-th power to obtain a unit $u$. Its norm is still an $S$-th power in $\mathbb Q_q$. The residue of its norm is $\bar u^R$ since the residue field is $\mathbb F_q$ and all $R$ conjugates have the same residue, also in wild characteristic. Bézout now makes $\bar u$ an $S$-th power, and Hensel lifts it.

Consequently for $|B|=2^kL^m$ with $L$ odd squarefree, $de\mid L$ and $(m,de)=1$, no odd prime beyond $S$ changes the previous localization kernel. This includes $p\mid L$. At 2 the same conclusion holds if $R\nmid k$. If $R\mid k$, divide the radicand by $2^k$. Its unit binomial reduces to the separable $X^R-1$ over $\mathbb F_2$. The unramified factors have degrees $1$ and $o_R=\operatorname{ord}_R(2)$, the latter repeated $(R-1)/o_R$ times. Thus only when $o_S\mid o_R$ can there be additional rows, at most one per degree-$o_R$ factor. Both orderings can have additional rows only if $de\mid k$ and $o_d=o_e$. With uneven odd multiplicities the same total-ramification argument applies prime by prime.

## Simultaneous survivors for varying exponents

Fix $R>S\ge 3$ distinct odd primes, a dyadic valuation $k\ge1$, and any finite set $Q$ of primes containing $2,R,S$. It can include $p$, all primes forced by the trace comparison for that $p$, and any prescribed primes splitting in the period field. Set
$$
 n=RS,\qquad V=RS,\qquad D=2^k\prod_{q\in Q\setminus\{2,S\}}q,
 \qquad t=1+DV^n T,\qquad B=(t^S-1)/V^n
$$
for positive $T$ prime to $\prod_{q\in Q}q$. Then $B=DT\Phi_S(t)$, $v_2(B)=k$ and every odd $q\in Q$ divides $B$ exactly once. Indeed $\Phi_S(t)\equiv S\bmod(t-1)$ and $v_S(\Phi_S(t))=1$ by the binomial theorem. The classes are represented by
$$
 \eta=1+V^S\alpha_R,\qquad \xi=t-V^R\alpha_S,
 \qquad N\eta=t^S,\quad N\xi=1. \tag{1}
$$
The second factor is an integral unit. Every $q\mid t$ is prime to $VRB$, so the polynomial for $\alpha_R$ is separable there. Only the degree-one prime with residue root $-V^{-S}$ can divide $\eta$. Its valuation is $S v_q(t)$ by the norm. Thus $\eta$ is a virtual $S$-unit.

Both classes split at all places over $B$. At residue characteristic different from the target exponent, $\eta$ reduces to 1 and $\xi$ to $t$ with $t^S=1$ in the residue field. This makes the latter an $R$-th power. At $S$ the first factor differs from 1 by an element of normalized $S$-adic valuation greater than $S/(S-1)$. At $R$ the second factor differs from 1 by an element of valuation greater than $R/(R-1)$. The local logarithm and exponential give the indicated powers.

For a positive proportion of $T$, all odd multiplicities of $B$ are at most $S-2$. Outside $Q$ the two factors $T$ and $\Phi_S(1+DV^nT)$ have no common prime and have simple roots modulo $q$, at most $S$ in total. For $T\le X$, a prime with $q^{S-1}$ dividing either factor satisfies $q\ll X$. The number of $T$ affected by $q>Y$ is therefore at most
$$
 S X\sum_{q>Y} q^{1-S}+O_{Q,R,S,k}(X/\log X).
$$
The finite sieve has positive limiting product since each simple root mod $q$ lifts uniquely and the local proportions are summable. This proves the assertion. Under $abc$, apply the squarefree-values theorem to the integral polynomial $T\Phi_S(1+DV^nT)/S$ on the progression $T\equiv1\bmod\prod_{q\in Q}q$. It has simple roots in characteristic zero, is a unit at the fixed primes, and has no fixed square divisor elsewhere by simple-root lifting. This gives infinitely many choices with every odd multiplicity one. For arbitrary prescribed $Q,R,S$ with $S\ge7$, the square-divisor tail of the degree-$(S-1)$ factor remains the unproved step in this construction. For $S=7$ the factor has degree six. A proposed degree-$2q$ theorem was withdrawn over the large-prime estimate. [Poonen, Theorem 3.2](https://math.mit.edu/~poonen/papers/sqfree.pdf#page=3) · [Withdrawal of the degree-$2q$ result](https://arxiv.org/abs/2608.10335)

For all sufficiently large values in the bounded-multiplicity family both classes are nonzero. Put $Z=B/(2^kRS)$. At each $q\mid Z$, inertia in the normal closure of either pure field over its cyclotomic constants permutes its radical conjugates transitively, since $q\nmid RS$ and $0<v_q(B)<S$. If $\eta=\theta^S$ in $E_R$, the integral conjugates $\theta_i$ are units with the same residue there. The difference-of-powers cofactor is a unit. For $i\ne j$ this gives $v_q(\theta_i-\theta_j)=v_q(B)/R$ with $v_q(q)=1$. All archimedean magnitudes of this difference are at most $2(1+V^S B^{1/R})^{1/S}$. The product formula would give
$$ Z^{1/R}\le 2(1+V^S B^{1/R})^{1/S}.$$
For an $R$-th root of $\xi$ the same argument gives $Z^{1/S}\le 2(t+V^R B^{1/S})^{1/R}$. Both right sides are $O_{R,S}(B^{1/(RS)})$, proving nontriviality. Negating $B$ gives the same fields since the degrees are odd.

With unrestricted multiplicities one can also satisfy any prescribed numerical share of the weight at period-split primes. Put one or several such primes in $Q$ and multiply $B$ by $n$-th powers supported on them. Both fields, the set of middle primes and both local kernels are identical. The exponents of the chosen primes stay $1\bmod n$ and their logarithmic weights can grow in any prescribed positive proportions. This realizes the support and numerical weight conditions with uneven multiplicities. The common-multiplicity modular theorem and a specialized global representation require additional hypotheses. [Forced primes and toric weight](ToricIsogenyHeight.md) · [Period-split primes](EulerPeriodTest.md#where-the-unit-comparison-stops)

### An unconditional squarefree certificate

In (1) take $S=7$, $R=19$, $p=113$, $k=1$, $Q=\{2,7,19,113,379\}$ and $T=3427=23\cdot149$. Then
$$
 B=39040322314\,\ell,\qquad \ell=\Phi_7(t)/7.
$$
The 1,753-digit $\ell$ is prime by ECPP. The cofactor is $2\cdot7\cdot19\cdot23\cdot113\cdot149\cdot379$. In the degree-19 field, reducing at $\alpha_{19}=9\bmod29$ gives $\eta=22$ and $22^4=23\ne1\bmod29$. In degree 7, reducing at $\alpha_7=178\bmod191$ gives $\xi=75$ and $75^{10}=150\ne1\bmod191$. Both nonpowers therefore have independent, small residue certificates.

The complete list from the earlier trace test (4) for this triple is $\{379\}$. Here $\ell\equiv1\bmod 7\cdot19\cdot113$, $113\parallel\ell-1$, and $(B/\ell)^{113}<B$. The remaining primes outside $2dep$ are nonresonant. Since $113\equiv1\bmod7$ and $113\equiv-1\bmod19$, the earlier period polynomial agrees with its Frobenius translate on every primitive mode at $\ell$. Thus the dominant prime survives that comparison as well. These are exact tests at $113$ irrespective of the value of the earlier asymptotic cutoff. Replacing $B$ by $2^{133j}B$, $j\ge0$, preserves squarefreeness of the odd part and both kernels, with the same odd support. The weight assertion is for the displayed $B$. [Reproducible certificate](../scripts/verify_joint_pure_kernels.gp) · [Period comparison (3)](EulerPeriodTest.md#infinitely-many-primes-removed)

## A restriction on both outside bases

Write $x^R+y^S=B^p$ in either ordering and suppose $de\mid B$ and $E_R$ has degree $R$. Let $[\eta_R]=[\alpha_R^p-x]$ and choose $0\le h_R<S$ with
$$R h_R\equiv p(R-1)\pmod S,\qquad \delta_R=R B^{h_R}\eta_R.$$
**Every prime of the actual norm ideal $I_y$ splits after adjoining the $S$-th root of $\delta_R$ over $E_R(\mu_S)$.** More precisely, $\delta_R$ is already an $S$-th power over $E_{R,\mathfrak r}=\mathbb Q_r$ at the specified degree-one prime $\mathfrak r\mid r$ for every $r\mid y$. The twist needs only $B$, the candidate class and $p\bmod S$. No splitting of the rational prime in a larger auxiliary field is assumed.

Indeed $r\nmid deBx$. Only the embedding with $\alpha_R^p\equiv x\bmod\mathfrak r$ carries the valuation of the norm $y^S$. The common residue root of $z^R=B$ and $z^p=x$ is unique by Bézout and belongs to $\mathbb F_r$. There the cofactor is a unit with residue
$$
 H_r=\frac{y^S}{\alpha_R^p-x}
    =\sum_{i=0}^{R-1}(\alpha_R^p)^i x^{R-1-i}
    \equiv R x^{R-1}\pmod{\mathfrak r}.
$$
In the residue group modulo $S$-th powers one has $[x]^{R}=[B]^p$, hence $[x]^{R-1}=[B]^{h_R}$. The unit $H_r/(R B^{h_R})$ is therefore an $S$-th power by Hensel. Multiplying by $\alpha_R^p-x$ and using the norm proves the assertion, also for any representative of its class. If $[R],[B]$ are independent in $\mathbb Q^\times/\mathbb Q^{\times S}$, then $N\delta_R=(R B^{h_R})^R N\eta_R$ is a rational nonpower. Thus the extension cut out by $\delta_R$ really has degree $S$, including after the prime-to-$S$ extension by $\mu_S$. This argument uses each actual $I_y$, with all its multiplicities.

Suppose $de\mid B$ and $v_d(B),v_e(B)$ are prime to $d,e$ respectively. More generally it suffices that, for each ordering $(R,S)$, $[R],[B]$ are independent in $\mathbb Q^\times/\mathbb Q^{\times S}$ and $de\mid B$. This includes a base with any additional prime of multiplicity coprime to $de$. For every integer $m\ge1$ there is a **computable positive-density set of primes $r\equiv1\bmod m$ dividing neither $a$ nor $c$ in any primitive equality**, for every positive $p$ coprime to $de$. Both outside divisibilities admit primitive solutions over $\mathbb Z_r$ at these same primes. In particular taking $m=dep$ for a specified $p$ gives excluded divisors that pass the earlier signed Frobenius order comparison at the outside cusps. No modularity or lower bound on $p$ is used here. [Earlier outside-prime comparison (1)](OutsidePowerPrimes.md#every-prime-of-each-outside-base)

Let $F=\mathbb Q(\mu_{\operatorname{lcm}(de,m)})$, $U=F(B^{1/(de)})$. For each ordering, in $U^\times/U^{\times S}$ let $W_S$ be spanned by all conjugates of the virtual $S$-units of $E_R$. The spaces are finite and computable by the ordinary unit and class groups. Let $M/U$ adjoin the indicated roots of representatives of both spaces. This extension is Galois over $\mathbb Q$.

The natural map $\mathbb Q^\times/\mathbb Q^{\times S}\to F^\times/F^{\times S}$ is injective. Indeed a nonpower has irreducible pure polynomial of odd prime degree. If it has a root in $F$, its real root also belongs to $F$ since $\mu_S\subset F$. The field of that root lies in $\mathbb R$ and has nonreal conjugates, contrary to every subfield of the abelian $F$ being normal. Thus $[R],[B]$ stay independent in $F$. Adjoining $B^{1/S}$ kills only the line $[B]$ by Kummer theory, and the further degree-$R$ extension preserves $[R]$ by its prime-to-$S$ degree. Over $F(B^{1/S})$ the cyclic group of order $R$ permutes the radical conjugates. Its norm operator kills $W_S$ since every virtual unit has rational norm an $S$-th power. It acts on the nonzero invariant $[R]$ by multiplication by $R$. Hence $[R]\notin W_S$. The same proof works in the opposite ordering.

Over $U$, the $d$- and $e$-Kummer extensions have coprime degrees. There is therefore an automorphism trivial on $M$ acting nontrivially on both $d^{1/e}$ and $e^{1/d}$. The unramified primes splitting in $M$ with $d$ a non-$e$-th power and $e$ a non-$d$-th power modulo $r$ form a union of Frobenius classes containing this one. Chebotarev gives positive density, also after omitting primes dividing $deB$. These splitting and residue tests are effective for fixed $B,d,e,m$. [Kummer theory, Milne §5](https://www.jmilne.org/math/CourseNotes/FT.pdf#page=75) · [Chebotarev, Milne, Theorem 3.23](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=173)

At such an $r$ both $B$ and every conjugate of $\eta_R$ are local $S$-th powers. Thus $\delta_R$ has the same class as the nonpower $R$ at every prime above $r$. The specified-ideal condition rules out $r\mid y$ in both orderings. Yet in the original local equation any $y\in r\mathbb Z_r$ allows a unit $x$ by Hensel since $B$ is already an $R$-th power there. The symmetric assertion holds for $x\in r\mathbb Z_r$. This establishes an exclusion beyond the two ranks, valid also on the certified base. The excluded primes are computable without first finding any global point. Both coordinates could still be supported on their complement.

## What is left when the outside divisors are free

There is a uniform limitation even for the two *specified* classes and their norm equations. Put
$$
 D_0=e^{d-1}d^{e-1},\qquad g=(d-1)(e-1)/2,\qquad g'=1+D_0(g-1),
 \qquad H=(2g'+D_0(d+e+1)+1)^2 .
$$
Assume $de\mid B$, both pure fields have their indicated degrees, $p>2\max(d,e)$ and $(p,de)=1$. If every prime up to $H$ divides $B$, **the pairs of virtual-unit classes that lift primitively at every place are exactly** $K_{d,e}(B)\times K_{e,d}(B)$. At each finite place both outside coordinates can even be chosen integral units. A primitive local lift here requires integral $x,y$ with at least one unit. Write $N\eta=h^e$, $N\xi=j^d$ for the chosen representatives. Over $x^d+y^e=B^p$ the equations are
$$
 u^e=(\alpha_d^p-x)/\eta,\quad N u=y/h,\qquad
 v^d=(\alpha_e^p-y)/\xi,\quad N v=x/j. \tag{2}
$$
Here $u,v$ lie in the respective pure fields tensored with the local field. An actual equality gives the rational lift for its own pair of classes. For sufficiently large $p$ in the earlier squarefree-odd-part regime, the hypothesis on the small primes is itself necessary. For each $q\le H$ outside $2de$, take $p>q^{f_q}+1+2\sqrt{q^{f_q}}$ and $p>H$. Then (4) forces $q\mid B$. The maximum of these finitely many thresholds depends only on $d,e$. [Trace test (4)](ToricIsogenyHeight.md)

Necessity at $q\mid B$ follows from primitivity, which makes $x,y$ units. The identity $(-x)^d=y^e(1-B^p/y^e)$ makes $-x$ a rational local $e$-th power by Hensel and Bézout, also at $e$ by the depth of $B^p$. The factor $1-\alpha_d^p/x$ is likewise an $e$-th power, using $p v_e(B)/d>e/(e-1)$ at $e$. Equation (2) therefore makes $\eta$ an $e$-th power at every place over $q$. The other block is identical with $d,e$ interchanged.

For $q\nmid deB$, the two radical algebras are unramified. Scale local representatives by powers to be units, adjusting $h,j$ by the norms of the scaling factors. On the open set $xy\ne0$ over $\mathbb Z_q$, adjoining the indicated roots in the two étale algebras gives a finite étale cover. The norm conditions pick open and closed components, since the ratios of the two sides in each norm condition take values in the respective groups of roots of unity.

Over $\overline{\mathbb F}_q$ each block has just its product relation. For example the $d$ linear functions $\alpha_{d,i}^p-x$ have distinct simple zeros on the $x$-line and are independent modulo $e$-th powers there. Adjoining $y$ kills precisely their product line by cyclic Kummer theory. The norm condition fixes its root, leaving degree $e^{d-1}$. The other block has degree $d^{e-1}$, coprime to the first. Thus the norm-selected cover is geometrically connected of degree $D_0$. On the compactified base each first-block function has one zero of order $e$ and one pole of order $e$ at the unique infinity. The second block gives the same assertion with $d$. These divisor orders are multiples of the respective root degrees, which are prime to $q$. The tame Kummer ramification formula makes the joint cover unramified, of genus $g'$ by Riemann–Hurwitz. At most $D_0(d+e+1)$ geometric points lie over zero coordinates and infinity. For $q>H$, the Weil lower bound $q+1-2g'\sqrt q$ exceeds that number. The resulting affine point with both coordinates nonzero lifts by smoothness. This works at nonsplit as well as split primes and at $q=p$ when $p\nmid B$. [Related geometric factor calculation](JointFactorSelmer.md#both-sets-of-linear-factors-at-the-same-point) · [Hasse–Weil bound, Corollary 3.6](https://www.ctnt-summer.math.uconn.edu/wp-content/uploads/sites/1632/2020/06/Notes__Curves_over_Finite_Fields_Final.pdf#page=8)

At $q\mid B$ take $x=-1$ and $y=(1+B^p)^{1/e}$ near 1. Hensel, or the logarithm at $q=e$, gives the root. The two binomials $\alpha_d^p+1$ and $\alpha_e^p-y$ are locally powers since they reduce to 1 and $-1$ respectively. At the target residue characteristics their distances have normalized valuation greater than $e/(e-1)$ or $d/(d-1)$, respectively. The two class representatives are powers by assumption. Any norm discrepancy of an $e$-th root belongs to $\mu_e(\mathbb Q_q)$ and can be removed by a scalar in that group, since the norm of the scalar is its $d$-th power. The other block works symmetrically. At the real place choose both signed terms equal to $B^p/2$. Odd powers admit roots in the real and complex factors and the norm constraints hold.

For any fixed outside pair the construction (1) can include every prime up to $H$ in $Q$, giving unconditional simultaneous nonzero examples with locally soluble norm equations and bounded odd multiplicities. The outside-divisor exclusion detects a zero coordinate at an actual divisor. The local points with both coordinates units can avoid that condition at every place separately.

For fixed $B,d,e$ the remaining rational-point test uses finitely many twists even as $p$ varies. Write $p=p_0+de b$ with $1\le p_0<de$ and $b\ge0$. In (2) replace $(x,y,u,v)$ by $(X,Y,U,V)=(x/B^{eb},y/B^{db},u/B^b,v/B^b)$. The resulting equations have exponent $p_0$ and the same two classes. A global point gives back an admissible primitive equality precisely when $X,Y$ are nonzero $\mathbb Z[1/B]$-integers and, for one such $b$ with admissible $p$,
$$
 v_q(X)=-eb\,v_q(B),\qquad v_q(Y)=-db\,v_q(B)\qquad(q\mid B).
$$
Indeed scaling gives two integers prime to $B$ and the equality gives coprimality away from $B$. In the large-$p$ regime both classes must be nonzero. Faltings gives finiteness for each fixed twist since its genus exceeds one. Ruling out points with the displayed valuations uniformly as $B,d,e$ vary, or forcing an actual outside divisor into the forbidden set, is the remaining global implication. [Faltings, finiteness for curves](https://doi.org/10.1007/BF01388432)

Summing the denominator depths over the primes of $B$ gives a bound on rational divisibility of the solution point and a necessary class-group quotient at each large base prime. [Global divisibility and its scope](CofactorReciprocity.md)

The local argument allows arbitrary signs and multiplicities with the small-prime hypothesis as stated. The outside-divisor theorem also allows $p\nmid B$ and a middle fourth power. The construction requires distinct odd outside primes and a middle exponent coprime to both. The squarefree large-$p$ implication cited at the start uses the earlier $d,e\ge7$ hypotheses.

Lean checks the diagonal cofactor, removal of the outside coordinate from its power class and the residue-power consequence. PARI/GP generates and verifies the squarefree certificate from the displayed parameters. Total ramification, the sieve, the class-field argument and local solubility of the curve are written proofs. [Lean source](../lean/ThreePowers.lean) · [PARI checker](../scripts/verify_joint_pure_kernels.gp)
