# When the middle base kills the required class-group quotient

Fix distinct primes $d,e\ge7$, put $n=de$, and consider a primitive equality of nonzero signed integers $a^d+c^e=B^p$. Write $b_r=v_r(|B|)$ and $K=\mathbb Q(\mu_n)$. Let $J$ be the Jacobian of $u^d+v^e=1$, and $A$ that of $u^d+v^e=B^p$. Put $w^n=B$ and $T_h=K(w,J[q^h])$ for a prime $q\mid B$. For $(p,n)=1$ the identification with $J$ over $K(w)$ gives the twisted Galois action on $A[q^h]$.

**Exclusion.** For every outside pair $d,e$ there are effectively constructed infinite families of even bases $B$ with the following properties.

- No positive primitive $a,c$ satisfy the equation for **any** integer $p\ge1$ coprime to $de$. For signed $a,c$ the same bases exclude every prime $p>P(d,e)$, with a computable cutoff independent of the bases.
- For an arbitrarily large target prime $p_0$, the bases can have $dep_0\mid B$. They can also have $de\mid B$ and $p_0\nmid B$. In both constructions the two nonzero classes in the earlier pure fields admit simultaneous primitive points on their norm covers over every completion at that target. The bases can contain all primes forced by the earlier trace test and carry any prescribed fraction less than one of their log weight at a prime passing the period comparison.
- At every such target prime there is a companion base on which the required quotients exist at every eligible depth at the chosen $q$. Multiplying by an $n$-th power leaves the torsion fields and Galois actions unchanged but destroys the first quotient after localization. The same two norm covers even have a global integral point at $p_0$, with a common prime factor in its two outside coordinates.

The certificate uses prime divisors of $B$. It applies before either outside base is known. Some of its prime multiplicities are multiples of $de$. For a squarefree odd part of $B$ the effect of localization is different at **every** torsion level, as shown below.

## How much signed cancellation the class test permits

There are an effective finite set $S(d,e)$ and effective $C,P$ depending only on $d,e$ with the following property. Suppose $B$ is even and some $s\mid B$ lies outside $S(d,e)$ with $(b_s,2de)=1$. For a prime $p>P$ put $H=\max(|a|^d,|c|^e)$. Then
$$
                  \log^+(H/|B|^p)\le C(1+p\log |B|).                  \tag{1}
$$
There is no restriction on the other multiplicities. Changing all three signs if necessary makes $B>0$. In the dyadic choice of orientation $x^u+y^j=B^p$, the quadratic character for the smaller plus reference ramifies at $2$. For odd $v_2(B)$ this follows from the valuation. For even $v_2(B)$ one of $aB_{\rm odd},cB_{\rm odd}$ is $3\bmod4$, where $B_{\rm odd}=B/2^{v_2(B)}$. [Dyadic orientation and Dickson model](MovingPrimePlus.md#choosing-a-modular-reference-at-2)

If the monic Dickson polynomial for that orientation has a rational root $z$, then $z$ is an integer and
$$
       (z-2y)H_j(z,y)^2=-4B^p,\qquad
       H_j(X,Y)=\prod_{i=1}^{g}(X-\beta_iY),\qquad g=(j-1)/2.
$$
Here the $\beta_i$ are the distinct conjugates of $\zeta_j+\zeta_j^{-1}$. The two nonzero integral factors $|z-2y|$ and $|H_j(z,y)|^2$ are each at most $D=4|B|^p$. Put $\epsilon=\tfrac12\min_i(2-\beta_i)=2\sin^2(\pi/j)\ge8/j^2$. If $|z-2y|\ge\epsilon|y|$, then $\epsilon|y|\le D$. Otherwise every $|z-\beta_i y|\ge\epsilon|y|$, giving $(\epsilon|y|)^{2g}\le D$. Since $D\ge1$, both cases give the explicit bound $|y|\le j^2|B|^p/2$. The equality then bounds $\log|x|$ by $O_{d,e}(1+p\log|B|)$ as well. This estimate uses only the separation of the linear factor from the roots of the integral cofactor. [Dickson factorization](MovingPrimePlus.md#an-integer-root-forces-a-fixed-thue-equation)

If there is no rational root, the affine action on the roots contains a $j$-cycle, since otherwise averaging an orbit gives a fixed index. Together with dyadic ramification this supplies the modular smaller plus reference. The established comparisons then give full plus modularity in the chosen orientation or two lifts to one of the fixed joint covers. The good and semistable tests in characteristics $d,e$ use primitivity and whether a base vanishes there. They allow arbitrary valuations. In the modular case an absolutely irreducible residual system is excluded for $p>P(d,e)$ by weight and level lowering and the trace at $2$. The reducible case gives (1) by the stronger toric isogeny height inequality, which in this case already allows arbitrary even bases. [Reference comparisons](JointCuspRunge.md#the-comparisons-supplied-by-the-equality) · [Comparison primes dividing the base](MovingSupportRunge.md) · [Level lowering and the dyadic trace](ModularityBridge.md) · [Reducible height inequality](ToricIsogenyHeight.md)

For a joint lift set $z_0=y^j/B^p$. Enlarge $S(d,e)$ by the bad primes of the fixed cusp charts. Over $s$ the contact is $p b_s$, prime to both possible cusp widths in each factor. Both projections therefore have a fixed cusp on the actual component. The product-orbit argument supplies pole orders $1,u,v,uv$ for $z_0$, with $v=j$ or $2$. Choose two nonconstant rational functions with poles on disjoint rational pole orbits. Both are integral over $\mathbb Q[z_0]$. At the real point one function $f$ has effectively bounded absolute value because the two pole divisors are disjoint. At every finite $r$ its monic equation gives $\log^+|f|_r\le c_r+D\log^+|z_0|_r$ with $c_r=0$ off a fixed finite set. The sum of the finite denominator contributions for $z_0$ is precisely $p\log |B|$ by primitivity. Hence $h(f)\ll 1+p\log |B|$ and $h(z_0)\ll 1+h(f)$, effectively on the finitely many components. The latter inequality follows by specializing a polynomial relation with relatively prime coefficient polynomials in $f$ and bounding the nonzero rational root. Since $x^u/B^p=1-z_0$, this proves (1). Only the one prime $s$ needs to have coprime contact. [Joint widths](JointCuspRunge.md#a-rational-point-on-two-covers) · [Auxiliary functions and height comparison](MovingSupportRunge.md#which-poles-can-contribute-to-the-height)

Enlarge $S$ to contain the finite set for the fixed Abel–Jacobi charts. Put $B_*=\prod_{r\mid B,\ r\notin S,\ n\nmid b_r}r^{b_r}$. If $\log B_*\ge\eta\log|B|$ for a fixed $\eta>0$, (1) gives the global divisibility criterion (4) of the previous note. Taking $q\mid B$, $q\ne s$ above a computable $Q(d,e,\eta)$, the criterion forces
$$
  \operatorname{Cl}\bigl(\mathcal O_{T_h}[1/|2deBac|]\bigr)
           \twoheadrightarrow A[q^h],\qquad 1\le h\le\lfloor(pb_q-1)/n\rfloor. \tag{2}
$$
If $a,c>0$ and $B>1$, then $H\le B^p$ outright. The global height and Kummer proofs of (2) now work for **every** integer $p\ge1$ coprime to $n$. Their other use of $p$ is that twist inertia at $s$ is a primitive rotation. The bound on $q$ can serve both cases. For the positive case the sole role of $s$ is to supply this rotation, so $s\nmid nq$ with $(b_s,n)=1$ suffices, even with odd $B$. [Global height criterion and all local splitting conditions](CofactorReciprocity.md#the-whole-class-group-quotient-at-every-large-base-prime)

There is also a range of unequal multiplicities where the equality itself forces the reducible alternative. Let $G_0$ be the product of the full powers in $|B|$ at $r\notin S$ with $(b_r,2n)=1$ and put $E_0=|B|/G_0$. There is an effective $\delta(d,e)>0$ such that $\log E_0\le\delta\log|B|$ forces full plus residual reducibility in an orientation for every sufficiently large prime $p$. In the joint-cover case use the functions with poles of width $u$ or $v$. At every $r\mid G_0$ the width-one reduction makes both integral. The preceding height proof now gives $p\log |B|\le h(z_0)\ll_{d,e}1+p\log E_0$.

In the rational-root case, no $r\mid G_0$ divides $H_j(z,y)$. Otherwise the odd valuation $pb_r$ also puts $r$ in $z-2y$, forcing $r\mid H_j(2y,y)=j y^g$, contrary to primitivity and $r\notin S$. Thus $2\log|H_j(z,y)|\le\log4+p\log E_0$. Conversely Fel'dman's effective irrationality bound gives $|H_j(z,y)|\gg_j\max(|z|,|y|)^{\epsilon_j}$ for some effective $\epsilon_j>0$. For $|z|>3|y|$ each factor is at least $|z|/3$. In the other range use disjoint fixed neighborhoods of the $\beta_i$ and $|\beta_i-z/y|\gg_j |y|^{-g+\epsilon_j}$ on the closest factor, the others being bounded away from zero after dividing by $|y|$. Off all the neighborhoods their product is bounded away from zero. Reducing $z/y$ only strengthens this estimate. It follows that $\log |z-2y|\ll_j1+\log|H_j(z,y)|$. The Dickson identity gives $p\log|B|\ll_{d,e}1+p\log E_0$ in this case too. Choosing $\delta$ smaller than the reciprocal of twice both comparison constants excludes both alternatives for large $p$. In particular the toric inequality then forces primes $r\mid G_0$ with $p\mid r^{f_r}-1$ to carry at least $(1-\delta-O_{d,e}(1/p))\log|B|$, where $f_r$ is the residue degree in $\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$. This explains why the period-split divisor in the construction below matters even with unequal multiplicities. [Fel'dman, effective improvement on Liouville](https://doi.org/10.1070/IM1971v005n05ABEH001130) · [Toric height inequality](ToricIsogenyHeight.md)

## A finite certificate using only divisors of the middle base

Fix $q>n$, a positive integer $B_0$ and $s\mid B_0$ prime to $nq$ with $(v_s(B_0),n)=1$. Set $T=K(B_0^{1/n},J[q])$. Allow any finite Galois extensions $U,M$ of $\mathbb Q$ with $q\nmid[U:\mathbb Q]$ and $M$ unramified at $s$. Either can be trivial. Compute
$$
  L=TUM,\qquad X=|\operatorname{disc} L|^{12577q^{\varphi(n)}},\qquad
  \Pi=\prod_{\substack{r\le X\\r\ {\rm splits\ completely\ in}\ L}}r.       \tag{3}
$$
For **every** $B=B_0 D^n$ with $D$ a nonzero integer and $\Pi\mid B$, and every $(p,n)=1$, there is no Galois-equivariant surjection from $\operatorname{Cl}(\mathcal O_T[1/|2deB|])$ to $A[q]$. This stronger failure before inverting $ac$ settles (2) whenever $h=1$ is eligible. Formula (3) is a finite field-splitting test. It requires neither an outside divisor nor the class group of $T$.

Indeed $T=T_1$ for all these $B$. A surjection would give an everywhere unramified extension $E/T$ with group $V=A[q]$, Galois over $\mathbb Q$, in which all primes over $B$ split. The primitive rotation at $s$ has distinct primitive $n$-th roots as eigenvalues on $V$. Absolute Galois over $\mathbb Q$ permutes its eigenlines transitively by cyclotomic conjugation of the rotation, so $V$ is irreducible. In particular inertia at $s$ acts nontrivially on $V$.

The intersection $E\cap L$ is consequently $T$ or $E$. If $E\subset L$, then $E\cap TU=T$ by coprime degrees, and $\operatorname{Gal}(ETU/TU)=V$. On the other hand inertia at $s$ centralizes $\operatorname{Gal}(L/TU)$, since restriction embeds this group into $\operatorname{Gal}(M/\mathbb Q)$ and the inertia acts trivially there. This contradicts its action on the quotient $V$. Thus $E\cap L=T$. Some element of $\operatorname{Gal}(EL/L)$ has nonzero restriction to $E$, as do its conjugates. The base change $EL/L$ is unramified of degree $q^{\varphi(n)}$. Its absolute discriminant is $|\operatorname{disc} L|^{q^{\varphi(n)}}$. The unconditional least-prime theorem over $\mathbb Q$ gives an unramified rational prime $r\le X$ in that conjugacy class. It splits completely in $L$ and has nonzero Frobenius in $E/T$. But $r\mid\Pi\mid B$, where splitting in $E/T$ was required. This proves the claim, including $q=p$. [Artin reciprocity](https://www.jmilne.org/math/CourseNotes/CFT.pdf) · [Ahn–Kwon, least prime in a Chebotarev class](https://www.numdam.org/item/AIF_2019__69_3_1411_0/)

For an *actual equality* satisfying (2) at $h=1$, take $E$ to be the division field of $Z=[(a,c)-\infty]$ over $T$ and take $U=M=\mathbb Q$. The argument gives a prime $r\nmid 2deBac$ splitting completely in $T$, below the bound in (3), at which $\bar Z\notin qA(\mathbb F_r)$. Frobenius at $r$ acts on the finite étale division fibre by a nonzero translation. This prime depends on the equality, but its upper bound is independent of $a,c$ and of all rational $n$-th-power factors of $B$.

There is a version of that bound using only the prime factorization of $B$. Set $R_n=\prod_{r\mid B,\ n\nmid b_r}r$ and $N=\varphi(n)nq^{\varphi(n)}$. The rank-one action of $\mathcal O_K$ gives $[T:\mathbb Q]\le N$. The good $q$-torsion and cyclic radical descriptions show that $T$ ramifies only at primes dividing $2nqR_n$. For a degree-$N$ bound, each discriminant exponent is at most $N(1+\lceil\log_2 N\rceil)$. Locally this follows from the Eisenstein derivative over the maximal unramified subextension, whose different exponent is at most $e-1+e v_r(e)$ at ramification index $e$. Hence one may take
$$
  r\le \bigl(\operatorname{rad}(2nq)R_n\bigr)^{
             12577q^{\varphi(n)}N(1+\lceil\log_2 N\rceil)} .
$$
All additional prime factors of $B$ of multiplicity divisible by $n$ can vary without changing the right side. The bound makes no prediction about which smaller primes actually divide a general base.

### Bases that pass both earlier norm-cover tests

Use $\eta=1/2$ for the log share. Take a target prime $p_0$ sufficiently large in $d,e$, and any dyadic valuation $k\ge1$. For $dep_0\mid B$ take $q=p_0$. For $p_0\nmid B$ take any sufficiently large prime $q>p_0$. Choosing $p_0\equiv1\bmod n$ also avoids the earlier good-fibre test specific to $p_0^{f_{p_0}}\equiv-1\bmod n$. Put
$$
  M=K(\mu_{p_0},\sqrt[p_0]{\mathcal O_K[1/(2n)]^\times}).
$$
Choose a prime $s\notin S\cup\{q\}$ splitting completely in $M$ with $p_0\parallel s-1$. There are infinitely many and hence $s$ may exceed any prescribed bound. In particular $M$ is unramified at $s$. The constants in the primitive period formula are $p_0$-th powers there. The numerical toric weight test permits such a divisor to carry almost all the log weight. [Period-split primes](EulerPeriodTest.md#where-the-unit-comparison-stops) · [Good-fibre criterion](OutsidePowerPrimes.md)

Write $R=\max(d,e)$, $j=\min(d,e)$. Prescribe a set $\mathcal Q$ containing $2,d,e,s,q$, every prime up to the earlier local lifting constant $H(d,e)$, and all primes forced by the trace test at $p_0$. The latter set is finite since its criterion implies $r^{f_r}<p_0^2/16$. Assign the seed the full valuation that the target middle power will have at $q$. Put $D_0=q^{(n+1)p_0-1}2^{k p_0}\prod_{v\in\mathcal Q\setminus\{2,j\}}v$, choose positive $z$ prime to $\prod_{v\in\mathcal Q}v$, and set
$$
        t=1+D_0 n^n z,\qquad b=(t^j-1)/n^n=D_0 z\Phi_j(t).
$$
Then $v_q(b)=(n+1)p_0$, $v_2(b)=k p_0$, and each other prescribed odd prime divides $b$ exactly once. The same sieve gives a positive proportion of $z$ with multiplicities at most $j-2$ outside $\mathcal Q$. For $p_0\nmid B$ take $p_0>H(d,e)$ and omit $p_0$. Now $D_0$ is a $p_0$-unit and the degree-$j$ polynomial $D_0 z\Phi_j(1+D_0n^n z)$ has at most $j<p_0$ roots modulo $p_0$. Restrict to any residue avoiding these roots. CRT and the same large-prime tail bound preserve positive density. [Seed and sieve](JointPureKernels.md#simultaneous-survivors-for-varying-exponents) · [Forced primes](ToricIsogenyHeight.md#forced-primes-up-to-the-square-of-the-exponent)

In the pure fields with $\alpha_i^i=b$ the representatives are $\eta_R=1+n^j\alpha_R$ and $\eta_j=t-n^R\alpha_j$, of norms $t^j,1$. The local power proofs are unchanged at $q$ since $q\nmid n$ and both reduce to powers there. At the other places the original proof applies. For nontriviality, omit the fixed factor $q^{(n+1)p_0}$ from the numerator $b/(2^{k p_0} Rj)$ in the product-formula proof. The remaining good multiplicities are less than $j$ and the numerator still grows proportionally to $b$ for fixed $\mathcal Q,q,k,p_0$. The two lower bounds still outgrow the upper bounds $O_{d,e}(b^{1/n})$. Both classes are therefore nonzero for sufficiently large seeds.

Choose the odd representative $1\le\nu<2n$ of $p_0^{-1}\bmod n$. Write $b=(2^k q^{n+1})^{p_0}b^{\prime}$ and take $B_0=2^k q^{n+1}(b^{\prime})^{\nu}$. Since $B_0/b^\nu$ is a rational $n$-th power and $(\nu,n)=1$, both pure fields and $K(b^{1/n})$ are unchanged by this choice, by Bézout. The prime supports of $b$ and $B_0$ also coincide. This arranges the desired Galois action at $p_0$ while retaining the prescribed dyadic valuation.

Take $U$ to be the common normal closure of the two pure fields with the $e$-th and $d$-th roots of the respective representatives, including $\mu_n$. Its degree has only prime factors from $de(d-1)(e-1)$ by Kummer theory over the normal pure fields with roots of unity. Hence $q>n$ ensures $q\nmid[U:\mathbb Q]$. Form $\Pi$ by (3) and let $\Pi'$ be the product of its primes absent from $B_0$. Consider
$$
                     B=B_0\,(\Pi' s^{2u})^n .                            \tag{4}
$$
Here $\Pi\mid B$, $b_s=\nu+2nu$ is prime to $2n$, and $b_q=n+1$. In particular $pb_q>n$ even at $p=1$. The pure fields are unchanged by rational scaling. At the new primes over $\Pi'$ both representatives become local powers since these primes split completely in $U$. Their global nontriviality and their norm conditions persist. Every prime up to $H(d,e)$ divides $B$, so the same two nonzero classes give *simultaneous* primitive lifts over every completion at $p_0$. In the second construction $p_0\nmid \Pi$ because $\mu_{p_0}\subset M$ ramifies there. These facts account for both placements of $p_0$ without assumptions on divisors of $ac$. [Two norm covers at all places](JointPureKernels.md#what-is-left-when-the-outside-divisors-are-free)

Take $u$ large enough that $b_s\log s\ge\tfrac12\log B$. The exponent $u$ can also satisfy $2nu\equiv1-\nu\bmod p_0$, giving $b_s\equiv1\bmod p_0$ in the depth of toric inertia. The share of $\log B$ at $s$ tends to one, and the share at the forced nonresonant primes tends to zero. Thus the weight obstruction can be passed as well as both local kernel tests. Equations (2) and (3) now contradict each other for the exponent ranges stated at the start. The target $p_0$ specifies which preceding tests the bases pass. The exclusion applies simultaneously to all the indicated $p$ on each resulting base.

The test also allows arbitrarily many additional prime factors in $D$ as long as the displayed share and the prime $s$ are retained. For instance, insert a new moving prime $v$ splitting in $UM$ inside the parentheses in (4). Take $u$ to be the least nonnegative integer in that residue class giving $s$ a fixed log share $\theta\in[1/2,1)$. Directly $\log B=(n/(1-\theta))\log v+O(1)$ for the fixed seed and $\theta$, so the new exclusions already occur with $\log B=O(\log\operatorname{rad} B)$. This stays within the numerical polynomial-in-the-radical upper bound for denominator depths. Membership in the earlier filtered Mordell–Weil set was not computed. Products of new split primes work as well. Several primes chosen in place of $s$ may share the growing weight, with exponents $\nu\bmod 2n$. By prescribing a new $s$ prime to any previously constructed seeds one obtains infinitely many different classes in $\mathbb Q^\times/\mathbb Q^{\times n}$. No general equality has been shown to force $\Pi\mid B$. [Earlier depth bound](ExponentDepths.md)

### An ordinary class-group quotient that actually disappears

In either construction put $B_1=n^n b=t^j-1$. Use the primitive identity $(-1)^R+t^j=B_1$ at exponent **one**. For this point $\log^+(t^j/B_1)\le\log 2$. All factors in $B_1$ at the fixed primes in $S$ have bounded multiplicities as the seed parameter $z$ varies, and all remaining prime multiplicities in $B_1$ are nonzero modulo $n$. Hence $\log B_{1,*}/\log B_1\to1$. For large seeds the global criterion (4) of the previous note holds with, for instance, $\epsilon=1/4$. Choose $q$ above its effective bound as well. At this seed $s\parallel B_1$ supplies the primitive inertia, and $v_q(B_1)=(n+1)p_0$. The Kummer proof of (2) at exponent one now supplies
$$
  \operatorname{Cl}(\mathcal O_{T_h}[1/|2nB_0t|])\twoheadrightarrow
  \operatorname{Jac}(u^R+v^j=B_1)[q^h],
  \qquad 1\le h\le\lfloor((n+1)p_0-1)/n\rfloor .
$$
Here $K(B_1^{1/n},J[q^h])=T_h$ for every $h$. All primes over the original seed and both auxiliary outside coordinates split in these unramified extensions.

For $B=B_0D^n$ as in (4), put $m=(b^{\prime})^{(\nu p_0-1)/n}D^{p_0}/n$. For $p_0>2n+1$ this is integral since $n\mid b^{\prime}$. Since $B^{p_0}=B_1 m^n$, the rational change $(x,y)\mapsto(m^j x,m^R y)$ identifies both Jacobians over $\mathbb Q$, including the Galois action on $q$-torsion. Take first $D=s^{2u}$. The support of this companion base is the support of $B_0$, and its $q$-valuation is $n+1$. Its localized groups therefore have the required equivariant quotient at **every eligible $h$ at this $q$** for $p_0$. Passing to (4) preserves the entire torsion tower and the rational isomorphism class. By (3) the first quotient is absent after localization on this base. At least one detecting prime in $\Pi'$ lies outside $2nB_0t$.

The same change gives the integral point $(x,y)=(-m^j,t m^R)$ on the equation at $p_0$. For $i=R,j$ take the real $i$-th root of $B$. Direct substitution gives
$$
 (B^{1/R})^{p_0}-x=\eta_R m^j,\qquad
 (B^{1/j})^{p_0}-y=\eta_j(-m)^R .
$$
The scalar roots have norms $m^R=y/t$ and $(-m)^j=x$. This proves that the stated nonzero pair has a global point on its joint norm cover as well as primitive points everywhere locally. Both integral coordinates of the displayed global point are divisible by $s$. The contradiction from (2) excludes *every* primitive global choice, including choices of different ideal classes.

## What the same localization does for squarefree support

For $q$ sufficiently large in $d,e$, suppose every $r\mid B$ outside $2de$ has $n\nmid b_r$, including $r=q$. For any $h\ge1$ and $(p,n)=1$, **every** Galois-equivariant map $\operatorname{Cl}(T_h)\to A[q^h]$ factors through $\operatorname{Cl}(\mathcal O_{T_h}[1/|2deB|])$. Thus the ordinary and localized groups admit exactly the same such surjections. This applies to squarefree odd parts and many unequal multiplicities.

Indeed a prime ideal class is fixed by its decomposition subgroup, so its image belongs to $A(\mathbb Q_r)[q^h]$. At $r\mid B$ outside $2deq$, twist inertia acts on the good torsion by a rotation of order $t=n/\gcd(n,b_r)>1$. Its fixed points are killed by $\Phi_t(1)\in\{1,d,e\}$. At $r=q$ the same reduction argument after trivializing the twist puts every rational $q$-power torsion point in the formal kernel. The good model has local ramification index at most $n<q-1$, so that kernel is torsion-free. At $2,d,e$ potential good reduction over a bounded local degree gives a uniform bound for prime-to-$r$ rational torsion. Each of these localized prime classes therefore has image zero. At a good base prime with $n\mid b_r$ the inertia rotation is trivial, which is exactly where (3) can detect a class. [Good reduction, formal depth and the fixed bad primes](CofactorReciprocity.md#adding-the-common-denominator-depths-before-bounding-global-division)

There is a remaining numerical criterion on the ordinary group. With $s\ne q$ as above, set $F=K(J[q^h])$, $F_d=F(B^{1/d})$ and $F_e=F(B^{1/e})$. The extension $T_h/F$ is cyclic of order $n$, since $F$ is unramified at $s$ and twist inertia has order $n$. Denote an ordinary class number by $h_{\rm cl}$. A necessary condition for (2) is
$$
  v_q\!\left(\frac{h_{\rm cl}(T_h)h_{\rm cl}(F)}
                    {h_{\rm cl}(F_d)h_{\rm cl}(F_e)}\right)
            \ge h\varphi(n).                                            \tag{5}
$$
On $q$-primary class groups, averaging over either prime-order subgroup gives its invariants, identified by norm and extension with the corresponding subfield class group since $q\nmid n$. The two commuting averages have common image the $F$-invariants. Decomposing by the two idempotents shows that the simultaneous kernel has order the $q$-part of the ratio in (5). Both averages vanish on $A[q^h]$ because the rotations have only primitive characters. Thus that kernel must cover a group of order $q^{h\varphi(n)}$. The order alone need not furnish the required Galois action.

The certified squarefree base with $(d,e,p)=(7,19,113)$ has $b_q=1$ at every prime divisor. Directly, $\lfloor(113-1)/(7\cdot19)\rfloor=0$. It has no eligible $h$ in (2), irrespective of the asymptotic cutoffs. [Base factorization and primality certificate](JointPureKernels.md#an-unconditional-squarefree-certificate)

For unrestricted squarefree support no bound here forces (5) to fail. The still unknown prime ideals above $ac$ can cut the quotient further. The large signed cutoff and the finite splitting test are effective but unevaluated. The positive result includes a fourth power on the right. Repeated exponents shared with $de$, a fourth power in an outside position, and general bases lacking the certificate remain outside the exclusion.

On a squarefree odd part with $dep\mid B$ and $p>de$, outside primes can realize both ray conditions while preserving every first-level quotient at all $q\mid B$ above $de$. [Outside ray classes and the first torsion level](OutsideRayCompatibility.md)

On `len`, Lean 4.36.0 from `/opt/lean` checked the localization kernel lemma, the two Dickson factor bounds, and the three identities for the scaled seed. The focused check and the full pinned `lake build` passed with only standard axioms in the new declarations. The class-field, Kummer, modular and height arguments are written proofs. The existence and removal of the quotients follow from the constructions above without evaluating a large torsion-field class number. [Lean declarations](../lean/ThreePowers.lean)
