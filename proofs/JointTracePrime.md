# Comparing the classical and Euler traces at one prime

Let $X+Y=H$ be a positive primitive equality in three reduced powers. If its even term is $B^p$, $p\ge5$ prime, write $E$ for its classical Frey curve and $F=\mathbb Q(E[p])$. At **every** odd $q\ne p$ dividing $B$, $E$ is multiplicative and $v_q(\Delta_{\min})=2p\,v_q(B)$. The Tate parameter has this valuation. Its unit has a $p$th root over the maximal unramified extension, so inertia on $E[p]$ is trivial. Arithmetic Frobenius has trace $\nu_q(q+1)\bmod p$, with $\nu_q=\pm1$ from the unramified splitting twist. This applies in either placement of the even term, including a fourth power or repeated label on the other terms. Thus an unramified $q\equiv1\bmod p$ with trace outside $\{2,-2\}$ cannot divide $B$. In fact it is a good prime of $E$, since any other odd multiplicative prime at which $E[p]$ is unramified has the same two possible traces. A retained witness and a comparison target are unnecessary. [Tate calculation](FreyWitnessFrobenius.md#what-the-equality-supplies-at-two-places) · [Full image for $8\mid XYH$](FreyDivisionFields.md#the-equality-supplies-a-transvection)

## The Euler congruence modulo the square

Now assume the odd terms have distinct prime labels $d,e\ge7$. Write the same equality as $a^d+c^e=B^p$ with signed odd $a,c$ and $B>1$ even. For each fixed pair take $p>P(d,e)>2de$, where the arbitrary-multiplicity threshold for the Euler comparison is ineffective. Put $K=\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$, $g=[K:\mathbb Q]$, $\Sigma=\{v:v\mid 2de\}$ and $U=\mathcal O_{K,\Sigma}^{\times}$. In an ordering supplied by the equality, the original Euler lattice twisted by the sign $\epsilon$ has a cyclotomic residual subline and trivial quotient at every $\lambda\mid p$. Its extension class belongs to $(U/U^p)\otimes_{\mathbb F_p}k_\lambda$. The sign is the character of $\mathbb Q(\zeta_{de})^+/K$. The smaller modularity references may differ across orderings. [Large-exponent input](OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base) · [Geometric lattice and units](EisensteinSupport.md#what-the-original-lattice-still-supplies)

Suppose $q\nmid2dep$, $q\equiv1\bmod p$, and $v\mid q$ has degree one in $K$. Assume that every $u\in U$ reduces to a $p$th power at $v$. Hensel lifting kills its local Kummer class. The two signed diagonal characters are trivial at $v$, so the full residual action on the geometric lattice is the identity at **every** $\lambda\mid p$ for this same $v$. If $q\nmid B$, the weight-one factor has good reduction there, including at an outside cusp. Write $s_v=\epsilon(v)a_v\in\mathcal O_K$ for its signed trace. Each integral signed Frobenius is $S_\lambda=1+pA_\lambda$, since $p$ is unramified in $K$. Its determinant is $q$. Therefore

$$
 1+q-s_v=\det(1-S_\lambda)=p^2\det A_\lambda,\qquad
 s_v\equiv q+1\pmod{p^2\mathcal O_K}.
$$

All conjugates of $s_v$ have absolute value at most $2\sqrt q$. Write $b\in[0,p^2)$ for the residue of $q+1$. If $\operatorname{dist}(q+1,p^2\mathbb Z)>2\sqrt q$, every conjugate of $(s_v-b)/p^2$ is strictly between $-1$ and $0$, contradicting the nonzero integer norm. Hence this distance condition **forces $q\mid B$**. At $q\mid B$ the toric characters give signed trace $q+1$, and the good-reduction bound drops out. The signed Euler trace over $K$ and the classical trace on $E[p]$ over $\mathbb Q$ use their own splitting signs. [Good reduction and signed trace](ExactTracePrimes.md#the-outer-cusps-and-the-smooth-fibre)

Consequently any one prime meeting the unit, classical trace and distance tests above would exclude the putative equality. For $q\equiv1\bmod p$ the largest possible distance is

$$
 D_p=2+\frac{p(p-1)}2,\qquad
 q<D_p^2/4=\frac{(p^2-p+4)^2}{16}.
$$

Indeed write $q=1+hp\bmod p^2$, $0\le h<p$. The distance is $\min(2+hp,p^2-2-hp)$, maximized at $h=(p-1)/2$ for $p\ge5$. In that residue class the displayed strict upper bound on $q$ is also sufficient for the distance test.

## The joint Frobenius class and its size

Let $k=\mathbb Q(\mu_p)$, $k_2=\mathbb Q(\mu_{p^2})$, $T=Kk$, $M=T(\sqrt[p]{U})$ and $L=F M k_2$. All are Galois over $\mathbb Q$. For $M$ this follows from stability of $U$ under $\operatorname{Gal}(K/\mathbb Q)$. Degree one in $K$, $q\equiv1\bmod p$ and the unit test at one $v\mid q$ together mean complete splitting in $M$ for $q\nmid 2dep$. The one-place condition transports to every $v\mid q$ because $U$ is stable. The $S$-unit rank is $s=g-1+|\Sigma|$ by Dirichlet's theorem and finiteness of the ideal class group. It equals $\dim_{\mathbb F_p}U/U^p$ since the totally real field $K$ has only the roots of unity $\pm1$. A $p$th root in $K$ of a $\Sigma$-unit is a $\Sigma$-unit. The norm along $T/K$ of degree $p-1$ gives the injection into $T^\times/T^{\times p}$. Hence $[M:T]=p^s$. [Dirichlet units and cyclotomic fields](https://www.jmilne.org/math/CourseNotes/ANT.pdf) · [Kummer duality, §5](https://www.jmilne.org/math/CourseNotes/FT.pdf)

The conductors of $K$ and $k_2$ are coprime. The group $\operatorname{Gal}(T/K)$ acts on $\operatorname{Gal}(M/T)$ by its cyclotomic scalar since the radicals are of elements of $K$. Its action on the degree-$p$ group of $Tk_2/T$ is trivial since $Tk_2/K$ is abelian. Thus $M\cap Tk_2=T$ and $M\cap k_2=k$. Also **$F\cap M k_2=k$**. The group of $F/k$ is $\mathrm{SL}_2(\mathbb F_p)$ by full image and the Weil pairing. For $t\in\mathbb F_p^\times$ with $t^2\ne1$, conjugation by $\operatorname{diag}(t,t^{-1})$ expresses every upper elementary matrix as a commutator, and likewise for the lower ones. These matrices generate the group, so it is perfect. The intersection over $k$ yields a solvable quotient since $Mk_2/k$ is solvable, hence the quotient is trivial.

Fix $h=(p-1)/2$. We can simultaneously prescribe identity on $M$, $1+hp$ on $\mu_{p^2}$, and any matrix of determinant one and trace outside $\{2,-2\}$ on $E[p]$, for instance a matrix of trace zero. The union of the resulting conjugacy classes has natural density

$$
 \frac{1-2p/(p^2-1)}{g(p-1)p^{s+1}}.
$$

Each of the two excluded traces occurs on $p^2$ elements of $\mathrm{SL}_2(\mathbb F_p)$. Subtracting the corresponding scalar gives zero or a nonzero nilpotent with common image and kernel a line, with $(p+1)(p-1)$ possibilities in the latter case. Chebotarev supplies primes in this union for the single actual Frey field, without a size restriction. [Chebotarev, Chapter VIII](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

The degree $n=[L:\mathbb Q]$ is $g(p-1)p^{s+1}|\mathrm{SL}_2(\mathbb F_p)|$. Let $T_*=\{\ell\nmid2dep:p\nmid v_\ell(XYH)\}$, where $\ell$ runs over rational primes. The absolute discriminant satisfies

$$
 \frac{\log\Delta_L}{n}\ \ge\
 \left(2-\frac1{p-1}\right)\log p+
 \left(1-\frac1p\right)\sum_{\ell\in T_*}\log\ell .
$$

The first term comes from $\Delta_{k_2}=p^{p(2p-3)}$ and the discriminant tower. The second is the exact contribution away from $2dep$. Indeed $Mk_2$ is unramified there, and on $E[p]$ the Tate inertia at a retained prime has tame order $p$. These primes divide the actual outside bases.

Under ERH, Bach–Sorenson's Theorem 5.1 gives the upper expression $(4\log\Delta_L+2.5n+5)^2$ for a prime in a specified class. Even deleting the entire outside-prime contribution leaves that expression larger than $D_p^2/4$. Frei–Sofos–Widmer's Corollary 1.2, using the $\Re(s)>31/32$ zero-free range stated by Cureton–Thorner, gives the weaker scale $(\log\Delta_L)^{32}(\log\log\Delta_L)^{64}$. The actual least prime could still be smaller than either estimate. [Bach–Sorenson, Theorem 5.1](https://doi.org/10.1090/S0025-5718-96-00763-6) · [Frei–Sofos–Widmer, Corollary 1.2](https://arxiv.org/html/2610.18491v2#S1.SS1) · [Cureton–Thorner, v2](https://hexagonmath.org/2610.00200v2)

## How far the least prime can move on controls

**Control theorem.** Fix distinct primes $d,e\ge7$, $p\ge5$ different from both, and any $Y_0\ge2$. There are primitive positive additive triples with both odd terms exact powers of labels $d,e$, full classical image, and no unramified $q\le Y_0$, $q\equiv1\bmod p$, having classical trace outside $\{2,-2\}$. The even term $W$ has a $p$th root locally at every prime up to $Y_0$ and at $2,d,e,p$. An arbitrarily large prime can ramify in the classical field. The same curve also comes from a three-power equality primitive throughout this range, with a common factor elsewhere.

Take $S$ to contain $2,d,e,p$ and all primes up to $Y_0$. At each $r\in S$ choose $r$-adic units $a_r,c_r$ near $(1,-1)\bmod r$ with $a_r^d+c_r^e=r^p$. For $r\ne d$ set $c_r=-1$ and use the simple $d$th root of $1+r^p$ near $1$. For $r=d$ set $a_r=1$ and take the $e$th root of $r^p-1$ near $-1$. Retain these residues modulo $r^{p+3}$. Any integral lift then has $v_r(W)=p$ and $W/r^p\equiv1\bmod r^3$. The latter is a local $p$th power by Hensel even at $r=p$.

Choose two more primes $\ell_0,\ell_1\notin S$. Require $a\equiv\ell_0\bmod\ell_0^2$. At $\ell_1$ use the same simple-root construction with target $\ell_1$ and retain precision $\ell_1^2$, giving $v_{\ell_1}(W)=1$. Choose arbitrarily large positive $a$ meeting its conditions by CRT. Choose $c$ meeting its conditions and $c\equiv1\bmod a$. The moduli for $c$ at $S\cup\{\ell_1\}$ are coprime to $a$. Taking $c>0$ gives $a^d+c^e=W>0$ with pairwise coprime terms. To make the even term a summand, relabel $d>e$ and take a negative $c$ in the same progression with $|c|=O_S(a)$ for fixed auxiliary primes and exponents. For sufficiently large $a$ one has $W>0$ and $|c|^e+W=a^d$.

Every odd $q\ne p$ in $S$ is multiplicative, with minimal discriminant valuation $2p$. Its classical mod-$p$ Frobenius is unramified with trace $\pm(q+1)$. The full-image theorem applies because $8\mid W$. Also $v_{\ell_0}(|a|^d)=d$ gives tame inertia of order $p$ at the freely large $\ell_0$. The joint fields of these controls have the very intersections and positive density computed above, yet their first prime in the prescribed classes exceeds $Y_0$.

In the primitive triple, $\ell_1\parallel W$ prevents a global $p$th root. Set $z=\prod_{r\in S}r$ and $W_0=W/z^p$, a positive integer prime to $S$. Choose $m>0$ with $2de\mid m$ and $m=-1\bmod p$. Multiplication of all terms by $W_0^m$ makes the third a $p$th power and preserves both outside powers. The common multiplier is a square, so scaling the Weierstrass coordinates by $W_0^m$ and $W_0^{3m/2}$ identifies the classical curves over $\mathbb Q$. It also preserves the Euler parameter. These presentations fail global primitivity at $\ell_1$ and remain primitive at every prime in $S$. The Euler parameter has contact one at the middle cusp over $\ell_1$. Over the unramified splitting extension the primitive edge pairing has coefficient $4de$ times that contact, a $p$-adic unit. Thus the geometric residual inertia is nontrivial there, whereas a forward Kummer extension from $U$ is unramified there. This pinpoints the global Euler hypothesis missing from the controls. [Power-rescaling identity](../lean/ThreePowers.lean) · [Primitive edge pairing](EulerPeriodTest.md#reading-the-splitting-condition-on-the-euler-curve)

For a finite replay take $(d,e,p)=(11,7,13)$. The strict ceiling is $1600$. The checker constructs both even-term placements and verifies every contact at all $251$ primes below $1600$, including all $20$ primes congruent to $1\bmod13$. It certifies $1601\parallel a$ and $1607\parallel W$. This checks the CRT construction over its whole numerical window, independently of the Diophantine cutoff. [Exact integer replay](../scripts/verify_joint_trace_control.py)

For a genuine equality, the open step is to force a prime below the displayed ceiling for **its** joint field. The CRT construction rules out a uniform prime bound from the classical field, the two integral outside powers and finitely prescribed local contacts alone. No genuine three-power equality is excluded by this size comparison. A bound valid for each actual equality above the pair cutoff would leave finitely many $p$ for each outside pair, with the bounded exponents, other reduced signatures and the infinitely many pairs still to address.
