# Results and verification

The proof notes below give the hypotheses, deductions and certificates for each route. The README records which question is being pursued. [Current direction](README.md#current-direction) · [Proof pathway](README.md#pathways-to-resolving-the-conjecture)

## An odd prime forced to divide the even base

Fix distinct primes $d,e\ge7$. Suppose $a^d+c^e=B^p$ with $a,c,B$ nonzero pairwise coprime signed integers, $|B|=2^kL^m$, $k,m\ge1$, $L$ odd and squarefree, $\gcd(m,2de)=1$ and $p$ prime. Above a computable $P_0(d,e)$, at least one prime $\ell\mid L$, $\ell\nmid dep$, satisfies
$$p\mid \ell^{f_\ell}-1.$$
Here $f_\ell$ is the least positive $f$ with $\ell^f\equiv\pm1$ modulo both outside primes, with independent signs. It is the residue degree in $K=\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$, of degree $n=(d-1)(e-1)/4$. For arbitrary multiplicities the implication holds if the full plus representation is residually reducible at a coefficient prime above $p$. For the stated common multiplicities, the joint-cover and modular irreducible cases already bound $p$, so the equation alone forces the divisor. [Theorem and local calculation](EisensteinSupport.md) · [Comparison alternatives](MovingSupportRunge.md)

**A family with every small prime present.** Take $p>\max(P_0(d,e),n+1)$ and let $L$ contain every odd prime up to $(p/2)^{1/n}$. Each eligible prime in that range has $\ell^{f_\ell}<p$. Allow any number of additional prime divisors, all congruent to a generator of $\mathbb F_p^\times$. Their orders modulo $p$ exceed $f_\ell$. Every $L$ formed in this way is excluded for every $k$ and for all primitive outside bases. The cutoff depends only on the outside exponents and has not been evaluated. [Construction](EisensteinSupport.md#the-case-containing-all-the-small-primes)

**Why one qualifying prime changes the test.** After the toric quadratic twist, the two residual characters are the trivial and cyclotomic characters. A change of lattice produces a nonsplit extension in the reverse direction. For a set $S$ of places away from $p$ whose residue field sizes are $1\bmod p$, the space of reverse classes unramified outside $S$ and locally zero above $p$ has dimension exactly $|S|$ over $\mathbb F_p$. Each qualifying $\ell$ contributes $n/f_\ell$ places. Thus one divisor $\ell\equiv1\pmod{dep}$ permits $n$ independent classes, even when the support contains every prescribed small prime. This is an existence statement for cohomology classes. Whether the Jacobian of a primitive equality realizes any of them remains open. [Change of lattice](EisensteinSupport.md#the-extension-in-the-opposite-direction) · [Ray class calculation](EisensteinSupport.md#computing-the-space-of-permitted-classes)

On the original geometric lattice, the cyclotomic character occurs as a subline. Its extension class, which can be zero, comes from the units of $K$ with denominators allowed only at the places $\Sigma$ above $2de$, modulo $p$-th powers and after extending coefficients. This space has dimension $n-1+|\Sigma|$ independent of the base. The contact order $p\,v(B)$ controls inertia on this lattice. Changing lattices can introduce ramification. The remaining problem is to extract a restriction from the periods of the actual Jacobian for unrestricted $L$. [Geometric lattice and period valuations](EisensteinSupport.md#what-the-original-lattice-still-supplies)

## Several moving odd prime divisors of the even base

Fix distinct primes $d,e\ge7$ and $H\ge3$. Consider $a^d+c^e=B^p$ with $p$ prime, $a,c$ nonzero signed integers, and $a,c,B$ pairwise coprime. Write $B=2^kL^m$ for $k,m\ge1$ and $L$ odd, positive and squarefree. If $\gcd(m,2de)=1$ and some odd prime $s\le H$ satisfies $s\nmid deL$, then $p\le P(d,e,H)$ for a computable bound. With two distinct odd prime factors of $B$, $H=13$ suffices, including when either factor equals $d$ or $e$. With at most $n$ factors use the $(n+3)$-rd odd prime. If $15\nmid B$, $H=5$ suffices for arbitrarily many factors. [Statement and comparison at primes dividing the base](MovingSupportRunge.md#the-comparisons-including-primes-dividing-the-even-base)

**Why growing support can be controlled on the joint cover.** For $t=-x^u/y^j$ in either orientation, the equality gives $v_q(1-t)=mp$ at every $q\mid L$. Outside an effective finite set $T$ this forces the point to reduce to a cusp of width one. Take three rational functions with poles respectively on three disjoint ramified cusp orbits. All three are integral at every odd prime outside $T$. At least one is also bounded at both the real and dyadic places. Comparing its height with that of $z=1/(1-t)$, whose denominator is exactly $B^p$, gives
$$mp\log L\ \le\ C_0+C_1mp\sum_{\substack{q\mid L\\q\in T}}\log q.$$
The common factor $mp$ gives an effective bound on $L$ in terms of $d,e$ alone. A fixed-support height bound then bounds $p$. When a comparison prime divides $B$, the reference has toric reduction there. When the Dickson polynomial index divides $B$, the extra possible Thue right sides are the positive and negative index itself. These cases allow the base primes to overlap the outside exponents. [Local comparisons](MovingSupportRunge.md#the-comparisons-including-primes-dividing-the-even-base) · [Auxiliary functions and height inequality](MovingSupportRunge.md#which-poles-can-contribute-to-the-height)

**Four arithmetic pole orbits can be exact.** On the selected component for the index-$11$ plus reference modulo $7$ and the opposite index-$7$ minus reference modulo $11$, each cover has one fixed cusp and one arithmetic orbit of moving cusps. Their moving orbit sizes $7^4$ and $11^2$ are coprime. Each of the four widths $1,7,11,77$ gives one orbit on the product. The computation uses two independent residue matrices at $617$. This describes the component selected by coprime contact, and its interior need not contain a primitive solution. [Geometric argument](MovingSupportRunge.md#a-component-with-exactly-four-arithmetic-orbits) · [Residue certificate](verify_runge_cusp_orbits.py)

**Where the missing prime enters.** For the full modular plus system, a place above $s\nmid 2deB$ gives a computable bound on $p$ if the residual representation is reducible. When it is irreducible, level lowering and the trace at 2 bound $p$ independently of $H$. In all one may take $P(d,e,H)\le C(d,e)H^{D(d,e)}$. Consequently a candidate must have every odd prime below $(p/C(d,e))^{1/D(d,e)}$ outside $de$ dividing $L$. A bound independent of the first missing prime is still open when $L$ also contains a divisor satisfying the congruence above. Unequal odd multiplicities change the contact orders and the height terms at exceptional primes. [Good-place estimate](MovingSupportRunge.md#scope) · [Divisor test](#an-odd-prime-forced-to-divide-the-even-base) · [Local hypotheses of the full system](https://arxiv.org/html/2512.17845v1#S2.SS3)

For fixed $d,e,H$ with the same missing-prime hypothesis, only finitely many primitive solutions occur even with arbitrary common odd-part multiplicity $m\ge1$ and middle exponent $n\ge3$. If $mn$ is divisible by $2,d$ or $e$, there are finitely many fixed hyperbolic signatures with fixed coefficients. Otherwise the bound applies after reducing $n$ to a prime divisor. The proof does not effectively list the resulting solutions or decide whether any exist. The cutoffs have not been evaluated. [Finiteness and scope](MovingSupportRunge.md#scope) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

## Joint covers for an even base with one odd prime divisor

Fix distinct primes $d,e\ge7$. Suppose $a^d+c^e=B^p$ with $a,c$ nonzero signed integers, $B=2^k\ell^m$, and $a,c,B$ pairwise coprime. For every $k,m\ge1$, every odd prime $\ell$ and every prime $p$, the condition $\gcd(m,2de)=1$ implies $p\le P(d,e)$ for a computable bound independent of $a,c,k,m,\ell$. In particular $m=1$ allows either parity of $k$ and all congruence classes of the outside primes. No numerical cutoff was computed. [Statement and proof](JointCuspRunge.md)

Above the fixed Thue bounds, one orientation supplies a modular plus reference. An odd-prime comparison, or a congruence at 2 to a modular minus system in the opposite orientation, can establish modularity of the full plus system. In that branch the trace at 2 bounds $p$. In the remaining alternatives the same rational parameter lifts on two fixed covers, one from an invariant line for the first reference and one from an invariant line or pair for a different residual representation. The covers have no common nontrivial geometric Galois quotient. The earlier local obstructions themselves can occur simultaneously to any prescribed precision at $2,d,e,\ell$. [Modular comparisons](JointCuspRunge.md#the-comparisons-supplied-by-the-equality) · [Covers and independence](JointCuspRunge.md#the-covers-in-the-remaining-alternatives)

In the orientation $x^u+y^h=B^p$, set $t=-x^u/y^h$. The pole function $z=1/(1-t)=y^h/B^p$ has denominator exactly $B^p$, and $v_\ell(1-t)=mp$. Outside a fixed finite set of primes, this valuation forces a cusp of width one on each lifted component. The two distinct prime inertia orders $r,s$ also occur as widths. On the joint component the four widths $1,r,s,rs$ give at least four distinct rational Galois orbits of poles. Runge’s theorem bounds $z$ uniformly for the three places $\infty,2,\ell$. Fixed-support height bounds handle the finite exceptional primes. With two distinct moving odd primes the pole count alone is insufficient. Using the contact order at each prime gives the bound above. [Runge argument](JointCuspRunge.md#a-rational-point-on-two-covers) · [Levin, Theorem 2.3](https://www.numdam.org/item/10.5802/jtnb.598.pdf#page=5) · [Extension to several primes](MovingSupportRunge.md#which-poles-can-contribute-to-the-height)

For each fixed $d,e$ there are only finitely many primitive solutions with **arbitrary** $k,m\ge1$ and middle exponent $n\ge3$. If $j\in\{2,d,e\}$ divides $mn$, the right side is $2^i Z^j$ for $0\le i<j$, giving finitely many fixed hyperbolic signatures with fixed coefficients. Otherwise reducing $n$ to a prime divisor preserves the multiplicity hypothesis and the uniform bound leaves finitely many signatures. Darmon–Granville gives finiteness in both cases. The proof leaves the possible small-exponent solutions undetermined and supplies no effective list of exceptional $\ell$. Repeated outside exponents and an outside $3,4,5$ lie outside the theorem. [Finiteness and scope](JointCuspRunge.md#finiteness-and-scope) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

## A bound independent of the moving odd prime

This modular argument supplies a reference system for the joint-cover theorem and also applies to some even bases with several odd prime factors. [Use in the joint-cover proof](JointCuspRunge.md#the-comparisons-supplied-by-the-equality)

Let $a^d+c^e=B^p$ be primitive with nonzero signed outside bases, $B>1$ even and $p$ prime. Take distinct primes $d,e\ge7$ congruent to $3\bmod4$. For $B=2^k\ell$ with $\ell$ any odd prime, a computable $P(d,e)$ bounds $p$ in each row. The cases $\ell=d,e$ follow separately from the fixed-support height bound. [Theorem and hypotheses](MovingPrimePlus.md) · [Fixed-support height bound](ExponentDepths.md#the-equality-supplies-a-point-of-exact-depth)

| Outside exponents | Outside bases | Multiplicity of 2 |
| --- | --- | --- |
| Any such $d,e$ | $e\nmid a$ and $d\nmid c$ | Every $k\ge1$ |
| $d\equiv-1\bmod e$ | All primitive $a,c$ | Every odd $k$ |
| $d\equiv-1\bmod e$ | $e\mid a$ and $d\mid c$ | Every $k\ge1$ |

For fixed $d,e$, only finitely many $\ell$ occur in the covered families, even allowing composite middle exponents $n\ge3$. Even $n$ gives the fixed signature $(d,2,e)$. Odd $n$ reduces to a prime divisor of $n$ while preserving the parities of all base multiplicities. The uniform bound leaves finitely many hyperbolic signatures, to which the Darmon–Granville theorem applies. This also gives finiteness when $B=2^k\ell^m$ in these families. For even $m$ the middle power is a square or twice a square. The proof does not give an effective list of the possible $\ell$ or exclude the small exponents. [Finiteness argument](MovingPrimePlus.md) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

**Where the equality enters.** A rational root of the reference polynomial would solve one of two fixed Thue equations from a Dickson polynomial factorization. Their height bound is independent of the primes of $B$. For larger $p$ the action on the roots supplies an irreducible dihedral representation modulo 2. The odd valuation at 2 in the second row lets either orientation meet Allen’s modularity criterion. When both outside divisibilities hold, the comparison at the other outside prime uses a vanishing Cartier–Manin matrix. After modularity and level lowering, the trace at 2 gives the bound on $p$. [Thue step](MovingPrimePlus.md#an-integer-root-forces-a-fixed-thue-equation) · [Modularity at 2](MovingPrimePlus.md#choosing-a-modular-reference-at-2) · [Comparison at the outside prime](MovingPrimePlus.md#the-comparison-at-the-other-outside-exponent) · [Allen’s main theorem](https://arxiv.org/pdf/1301.1113#page=2)

**Extensions and limits.** For a general even $B$ coprime to $de$, the first row still applies if each odd prime of even multiplicity in $B$ is different from $\pm1$ modulo each of $d,e$. The second row also needs $15\nmid B$. For the third row the only conditions on $B$ are evenness, $\gcd(B,de)=1$ and $15\nmid B$. In the first row the two inequalities $B^{h-1}\not\equiv1\bmod{h^2}$ for $h=d,e$ suffice for all primitive outside bases, after including $d,e$ in the cutoff. For $B=2^k\ell$ and odd $k$ there is also a bound without either condition modulo 4 when $e\ge7$ is prime, $d>\max(e,U(e))$ is prime for an effective $U(e)$, and $e\nmid a$. [Extensions and effective constants](MovingPrimePlus.md#from-modularity-to-an-effective-bound)

On the progression $d\equiv-1\bmod{4e}$ with $e\equiv3\bmod4$, the earlier comparison leaves even $k$ and exactly one of $e\mid a$ and $d\mid c$. In the unique choice $(x,h)=(a,e)$ or $(c,d)$ with $h\nmid x$, it also leaves $x>0$ and $hx\ell\equiv7\bmod8$. Then the reference quadratic field is CM and splits at every place above 2. These conditions are compatible at the specified local places. The joint-cover theorem above now bounds $p$ in the entire two-prime case on this progression. [Original residue condition](MovingPrimePlus.md#from-modularity-to-an-effective-bound) · [Local examples and global argument](JointCuspRunge.md)

## Possible exponents for a given set of base primes

Fix $r,s\ge3$, put $m=\operatorname{lcm}(r,s)$, and let $\ell>m+1$ be prime. If $\pm a^r\pm c^s=(2^k\ell)^p$ with $\gcd(a,c)=1$, $ac\ne0$ and $k,p\ge1$, then $p$ belongs to an effectively computable set of size at most $C_{r,s}\log\ell$. It is the same set for every $k$, every pair of outside bases and all four sign choices. For fixed $r,s$, the fraction of primes in $[(\log\ell)^2,2(\log\ell)^2]$ that survive is $O_{r,s}(\log\log\ell/\log\ell)$. [Statement and proof](ExponentDepths.md)

The equality supplies a point on the Jacobian of the fixed signed curve $\pm x^r\pm y^s=1$. At a place over $\ell$, the point lies in exactly the $p$th layer of the local group filtration. A height bound limits the size of the points that need to be included. Bounds on the rank and on the indices of subgroups then limit how many different layers they can occupy. The height box can include points outside the image of the curve. A bound on the number of layers still allows a point at an individual surviving exponent. [Exact depth at the cusp](ExponentDepths.md#the-equality-supplies-a-point-of-exact-depth) · [Counting and finite procedure](ExponentDepths.md#rank-and-effectivity) · [Bérczes et al., Theorem 2.1(ii)](https://arxiv.org/pdf/2310.09704#page=4)

For $B=2^kL$ with any fixed odd $L$, there are $O_{r,s}(\log(2\operatorname{rad}L))$ candidates uniformly in $k$. If only the squarefree product $R=\operatorname{rad}(B)>1$ is fixed and all prime multiplicities vary, the number of candidate prime exponents is $O_{r,s}(m^{\omega(R)}\log^3(2R))$, where $\omega(R)$ counts its distinct prime factors. Even including composite exponents the count is $R^{o_{r,s}(1)}$ as $R$ grows. This covers every reduced signature with constants depending on the outside pair. The proof gives an algorithm. No numerical candidate set has been evaluated. [Arbitrary prime supports and remaining question](ExponentDepths.md#other-supports-and-the-remaining-question)

## A moving odd prime in the even base

### A splitting condition on the actual outside prime divisors

Let $a^r+c^s=B^p$ be primitive with nonzero signed outside bases, $B=2^k\ell$, $k\ge1$, $\ell$ an odd prime, $r<s$, $r,s,p>3$ distinct primes and $\gcd(rs,acB)=1$. Put $n=rs$ and let $J$ be the Jacobian of $x^r+y^s=1$. Above an effective $P(r,s)$, the equality forces the class group of $L_\ell=\mathbb Q(\zeta_n,2^{1/n},\ell^{1/n},J[\ell])$, with primes over $2rs\ell$ inverted, to have an equivariant quotient of dimension $(r-1)(s-1)$ over $\mathbb F_\ell$. After adjoining $J[\ell^u]$ for a fixed $u=u(r,s)$, such a quotient must persist even after all primes over $ac$ are inverted. In particular, one unramified extension of that enlarged field must have group $(\mathbb Z/\ell)^{(r-1)(s-1)}$ and split every prime over $2rs\ell ac$ completely. The field over which this condition is tested is independent of $k,p,a,c$. [Necessary quotient](JointFactorSelmer.md#the-class-group-and-its-required-quotient) · [Splitting at outside prime divisors](JointFactorSelmer.md#an-exclusion-using-the-primes-of-either-outside-base)

For any prescribed cutoff one can compute a squarefree $M$ whose prime factors exceed that cutoff and such that $M\mid ac$ excludes every $p>P(r,s)$ for all $k\ge1$. For each $r,s$, an infinite progression of $\ell$ allows every prime factor of $M$ to exceed $\ell$. With $k=1$, the stronger condition $M\mid a$ can still admit primitive solutions over each $\mathbb Z_q$ separately and a balanced positive real solution. The proof also constructs balanced coprime integers satisfying a growing congruence inside the earlier height bound. The note gives an algorithm for $M$ without evaluating a numerical instance. [Size and congruence bounds](JointFactorSelmer.md#the-excluded-divisibilities-occur-inside-the-height-bound) · [Local solutions](JointFactorSelmer.md#local-solutions-at-every-place) · [Ahn–Kwon, least-prime bound](https://www.numdam.org/item/AIF_2019__69_3_1411_0/)

The exclusion leaves outside bases with $M\nmid ac$ open. A smaller cyclic-field character test has degree divisible by $\ell-1$ over $\mathbb Q(\zeta_n)$, exactly $\ell-1$ when $\ell\equiv1\pmod n$. Whether the required quotient vanishes for an infinite family of moving $\ell$ and arbitrary outside bases remains open. A necessary quotient also extends to other middle bases if a prime $\ell\mid B$ is sufficiently large, $\gcd(v_\ell(B),rs)=1$, and $p\,v_\ell(B)\log\ell>C'(r,s)\log\operatorname{rad}(B)$. [Character test](JointFactorSelmer.md#testing-a-single-character-over-a-smaller-field) · [General prime support and hypotheses](JointFactorSelmer.md#extension-to-arbitrary-prime-support)

For sufficiently large $\ell\equiv1\bmod rs$ in the two-prime case, class-group reflection gives a local map of rank $g=(r-1)(s-1)/2$ regardless of whether the required character exists. The kernel has dimension equal to the same unknown class-group component. The calculation leaves open whether the equality forces a prime of $ac$ that rules out the character. [Reflection calculation](ExponentDepths.md#what-class-group-reflection-determines)

### Height bounds and the limit of the joint cover

**Effective finiteness when the even base is an outside power.** Write a primitive equality as $a^r+b^p+c^s=0$ with nonzero signed bases, distinct primes $r,s,p>3$, $r<s$ and $\gcd(rs,abc)=1$. Suppose $|b|=2^k\ell^m=B_0^r$ with $\ell$ an odd prime and $k,m\ge1$. A cyclotomic factorization and Levin’s form of Runge’s theorem give an explicit $C(r,s)$ with $\max(|a|,B_0^p)<C(r,s)$. This bounds $p$ and all three bases independently of $\ell,k,m$. For each pair $r,s$ the remaining search is finite. The proof gives a sufficient condition for additional prime factors in terms of the number of places above them. [Bound, constants and extension to more primes](MovingPrimeRunge.md#a-height-bound-independent-of-the-moving-prime) · [Levin, Theorem 4.3](https://www.numdam.org/article/JTNB_2008__20_2_385_0.pdf#page=16) · [Louboutin, inequality (14)](https://publi.math.unideb.hu/paper/1570/download/10_5486_PMD_2011_4882.pdf#page=10)

**When the odd prime occurs once.** If $|b|=2^k\ell^m$ is neither an $r$-th nor an $s$-th power, an equality with $p$ above a computable cutoff forces extensions with groups $(\mathbb Z/s)^{r-1}$ and $(\mathbb Z/r)^{s-1}$ over the same number field. Both extensions and coprime norm products of the required powers can occur while the sum fails. For $m=1$, combining the actual factors at the same point still gives only one closed point above infinity. Intermediate covers and subsequent field extensions also fail the classical Runge criterion in this construction. [Norm examples](MovingPrimeRunge.md#the-obstruction-when-the-radical-field-varies) · [Joint cover calculation](JointFactorSelmer.md#both-sets-of-linear-factors-at-the-same-point)

**Restrictions on the outside bases.** For fixed integer polynomials $P,Q$ coprime over $\mathbb Q[T]$, with at least one nonconstant, and fixed $r,s\ge3$, one can compute a finite list of all integer solutions of $\pm P(t)^r\pm Q(t)^s=b^p$ with $|b|\ge2$ and $p\ge3$. For the positive bases $a=t^s-1$, $c=t^r+1$ with distinct odd primes $5\le r<s$, the sum $a^r+c^s$ equals $t^r G$ with $G>1$ and $G\equiv s\pmod t$. If $t\ge2$ is even, $s\nmid t$ and $t$ has an odd prime divisor, the sum has at least two distinct odd prime divisors. This excludes $a^r+c^s=|b|^p$ for an even base with only one odd prime divisor, including examples where every odd prime in the sum exceeds a prescribed cutoff. [Polynomial families and cofactor proof](MovingPrimeRunge.md#an-independent-restriction-from-the-two-outside-bases)

## A bound for the exponent on the even base

### When neither outside prime divides its own base

Let $a^d+b^p+c^e=0$ be a primitive equality of nonzero signed powers, with $b$ even and $d>e>3$, $p>3$ distinct primes. Each row gives a computable bound independent of the bases. In the first row, $v_e(\delta_e)=1$ is the conductor-three test defined in the proof. [Modularity and local tests](ModularityBridge.md#modularity-at-the-outside-comparison-prime)

| Conditions on the bases | Additional hypothesis | Consequence |
| --- | --- | --- |
| $\gcd(de,abc)=1$ and $3\mid b$ | $e\equiv3\pmod4$, or $d>B_-(e)$, or $v_e(\delta_e)=1$ | The minus representation gives $p\le P_-(d,e)$ using the trace at 3. |
| $d\nmid abc$, $e\mid ab$ and $3\nmid ab$ | $d>B_+(e)$ | The plus representation gives $p\le P_+(d,e)$ using the trace at 2. |

In the first row the proof of modularity also works without $3\mid b$. Any fixed odd prime divisor $\ell$ of $b$ gives a trace bound depending on $d,e,\ell$ when $p\ne\ell$. At 2 the relevant length is $2p\,v_2(b)-8$. For sufficiently large $p$, the minus representation retains nontrivial residual inertia there, so the same trace bound at 2 is unavailable. [Effective constants and trace](ModularityBridge.md#effective-constants-and-the-trace-supplied-by-the-equation) · [Calculation at 2](ModularityBridge.md#why-the-minus-trace-at-3-cannot-simply-be-moved-to-2)

### When the even base is a power of two

If $|b|=2^k$ with $k\ge1$, a separate proof bounds $p$ and both outside bases effectively for every fixed pair of integer exponents $d,e\ge3$. Writing $pk=de\,j+r$ reduces the equality to one of finitely many equations over $\mathbb Z[1/2]$. A height bound for those equations bounds the denominator $2^{ej}$ because $a$ is odd. This includes cubes, fourth powers and repeated exponents. Combined with the minus trace bound, it leaves a precise gap for each pair satisfying the minus modularity criterion with $\gcd(de,abc)=1$. Along any sequence of such equalities with $p\to\infty$, the even base would eventually have an odd prime divisor and its least odd prime divisor would tend to infinity. [Reduction and height proof](ModularityBridge.md#a-pure-power-of-two) · [Bérczes et al., Theorem 2.1(ii)](https://arxiv.org/pdf/2310.09704#page=4)

### When both outside primes divide their own bases

Fix distinct primes $d,e>3$. For a third prime $p$, write a primitive equality as $a^d+b^p+c^e=0$ with nonzero signed bases. Suppose $d\mid a$ and $e\mid c$. If $b$ is even, a computable $P(d,e)$ rules out every $p>P(d,e)$, with no squarefreeness or size restriction on the bases. The two divisibilities supply modularity over $K=\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$. A ray class argument bounds the reducible cases. In the irreducible cases, level lowering gives a Hilbert form whose trace at a place over 2 must be congruent to $\pm(Q+1)$ modulo a prime above $p$, where $Q$ is the residue-field size. Every conjugate of the trace has absolute value at most $2\sqrt Q<Q+1$, so the nonzero difference bounds $p$. [Theorem and explicit bound](HilbertSources.md) · [Modularity theorem](https://arxiv.org/html/2412.08804v2#S5) · [Hilbert Ramanujan bound](https://arxiv.org/abs/math/0511007)

The same trace argument applies at any prime divisor of $b$ other than $p$. For fixed $d,e$, bounding the least prime factor of $|b|>1$ therefore bounds $p$, even when $b$ is odd. The theorem leaves unchecked exponent values for each pair and does not bound the number of pairs. [Trace and prime-divisor bounds](HilbertSources.md#a-computable-bound-for-the-reducible-case)

If the conductor exponents at $d$ and $e$ both equal three, the congruences $p\equiv1\pmod e$ and $p\equiv-1\pmod d$ imply that the residual projective image is $\mathrm{PGL}_2(\mathbb F_p)$. This rules out all Hilbert forms with complex multiplication as sources, regardless of the parity of $b$. The proof gives a more general criterion in terms of the residue degrees. [Projective image criterion](HilbertSources.md#which-cm-and-small-image-sources-are-excluded)

## Conductor tests for varying exponents

**Exclusion of forms coming from the rationals.** Write a primitive equality as $a^d+b^p+c^e=0$ with nonzero signed bases. Suppose $e,d,p>3$ are distinct primes satisfying $e\equiv1\pmod4$, $d\equiv-1\pmod{4e}$ and $p\equiv1\pmod{ed}$, and suppose $e\nmid ab$ and $d\nmid bc$. All three exponents can vary and the bases can have arbitrary other prime factors. At every coefficient prime above $p$, the residual plus representation over $K=\mathbb Q(\zeta_e)^+\mathbb Q(\zeta_d)^+$ is absolutely irreducible. Its projective representation cannot be the restriction of a two-dimensional representation over $\mathbb Q$. This excludes base changes of classical modular forms of every level, even after a character twist. Hilbert modular forms over $K$ remain possible. Modularity is known when $d\mid a$ and $e\mid c$ together hold and remains open here for the other inputs. [Non-descent proof](FreyConductorCoverage.md#a-global-exclusion-of-forms-coming-from-the-rationals) · [Modularity theorem](https://arxiv.org/html/2412.08804v2#S5)

**What the three local tests decide.** Fix one exponent $e$, and write $X,Y$ for the other two signed powers. Swapping them or reversing all signs leaves the conductor test unchanged. For any triple of distinct prime exponents greater than three there are simultaneous local solutions, with every base a unit at all three primes, on which all three conductor exponents are two. These congruences lift to any finite precision. In the conductor-two case with $e\nmid XY$, the residual representation at a place over $e$ is absolutely irreducible exactly when the residue field has size $3\bmod4$. In particular, if all three exponents are $1\bmod4$, every permutation can pass these local tests with split local action. Whether there is an integer equality is a separate global question. [Simultaneous lifts](FreyConductorCoverage.md#exactly-three-tests-across-the-signed-permutations) · [Local irreducibility criterion](FreyConductorCoverage.md#what-conductor-two-still-decides)

**Two boundary specializations.** For $a^q+c^h=C^p$ with distinct primes $q,h,p>3$ and $q>h$, take $t=-a^q/c^h$ and $K=\mathbb Q(\zeta_q)^+\mathbb Q(\zeta_h)^+$. Each of the following tests proves absolute irreducibility at every coefficient prime above $p$ and rules out the indicated specialization with complex multiplication.

| Sufficient test | Prime tested | Boundary candidate excluded |
| --- | --- | --- |
| $h\mid c$ and $(4a^q)^{h-1}\not\equiv1\pmod{h^2}$ | $h$ | $t=0$ |
| $q\mid a$ and $(4c^h)^{q-1}\not\equiv1\pmod{q^2}$ | $q$ | $t=\infty$ |

When both tests hold, the motive is modular up to Tate twist and the exact prime-to-$p$ residual conductor is $\operatorname{rad}(qh\mathcal O_K)^3$. [Tests and exact conductor](AdaptedFrey.md#an-exponent-dependent-field-and-an-irreducibility-test) · [Pacetti–Villagra Torcomian](https://arxiv.org/html/2512.17845v1#S3)

The rational elliptic model with $j=1728a^q/C^p$ has a different conductor. With squarefree left bases, all primes dividing $ac$ outside $6p$ appear to exponent two under every rational twist. An extension of degree at most six removes those factors from the residual conductor, at the cost of ramification in the field. [Rational valuation table](AdaptedFrey.md#all-rational-twists-of-the-adapted-elliptic-curve) · [Discriminant bound](AdaptedFrey.md#the-field-cost-of-elliptic-cancellation)

## Height and radical

**Every primitive counterexample** has $H=C^u\ge2^{80}$. Let $R=\operatorname{rad}(ABC)$ be the product of the distinct primes dividing the bases. Then $R^{105}<H^{71}$, $R>10^7$, and at least one of those primes is at least 59. If the even base is $2^h w$ with $w$ odd and $w\le2^h$, the two odd bases $a,b$ must satisfy $h<400\lceil\log_2 a\rceil\lceil\log_2 b\rceil$. [Height and prime factors](FullConjecture.md) · [Bound from the even base](ThreePowers.md#a-height-restriction-from-the-even-term)

A proof that the remaining candidates satisfy $H\le2^{16}R^{7/6}$ would combine with $R^{105}<H^{71}$ to force $H<2^{80}$, inside the published search. That upper bound is unproved. [Derivation and search range](FullConjecture.md#a-height-estimate-that-would-suffice)

For pairwise coprime squarefree bases with distinct prime exponents greater than three, an additive arithmetic derivative with nonzero Wronskian must have norm at least $H^{218/385}/\log_2 H$. A derivative with zero Wronskian can satisfy the known small-derivative estimate. The open step on this route is an effective upper bound on the least norm with **nonzero** Wronskian, followed by checking the resulting finite range. [Wronskian image, norm and height implication](PowerWronskian.md)

## Base sizes and balanced powers

- **The smallest and largest bases must be separated.** Write $L=\min(A,B,C)>1$ and $N=\max(A,B,C)$. For every primitive equality with reduced exponents, $6500(\log N)^3\log(N/L)\ge\log(L/2)$, with natural logarithms. In one infinite family of squarefree bases, the two size comparisons force $r/u=11/5$ and $s/u=13/7$, putting both summands above $H/2$. [Base separation](ExponentGap.md#a-range-excluded-for-every-reduced-triple) · [Two-summand comparison](ExponentGap.md#both-summands-must-use-the-same-right-exponent)
- **At most four balanced exponent triples pass a congruence for each fixed choice of bases.** Fix pairwise coprime $A,B,C>1$, let $e$ be the exponent on the largest base $N$, and suppose the exponents on the other two bases are coprime. The test requires both summands to lie in $[H/3,2H/3]$ and $A^r+B^s\equiv H\pmod{N^{\lceil e/2\rceil}}$. The bound holds throughout the necessary range $H=C^u\ge2^{80}$ and $3\le r,s,u<6500(\log N)^3$. [Four-candidate proof](BalancedCharacters.md#at-most-four-candidates-with-unrestricted-prime-factors)
- **If one summand is a square, the base of the other must have a prime factor greater than 11** in any primitive Beal equality with bases greater than one. Of Bennett and Siksek’s 1,240 classified triples, 12 have $y^n-x^2>1$ itself a power of exponent at least three. In every one, $x^2$ has a prime of multiplicity exactly two. [Proof and classification](ExponentGap.md#using-the-primes-of-the-other-summands) · [Integer verifier](verify_exponent_gap.py)

**How do the congruences intersect?** Three base congruences exclude an infinite squarefree family by forcing a common odd prime divisor of $r,s,u$. Each pair admits distinct odd prime exponents. A second family escapes the three-base character test. Fix its right base $C=2q$ and intervals of fixed relative width for the two prime bases on the left. As $u$ grows, the proportion of eligible largest primes that work modulo themselves for even one allowed companion tends to zero. Individual exceptions remain possible. The $abc$ conjecture would imply that only finitely many balanced triples pass the congruence modulo $N^{\lceil e/2\rceil}$ with distinct odd prime exponents outside permutations of $(3,5,7)$. [Three-base exclusion](BalancedCharacters.md#an-exclusion-using-all-three-bases) · [Intersection and conditional bound](CubicSupport.md#intersection-with-the-earlier-tests)

## Cubic descent

- **A rank-zero elliptic curve can exclude a single candidate.** Write $A^r B^s C^u=nt^3$ with $n$ cube-free. Equality forces $n$ to be a sum of two rational cubes. For $n>2$, the curve $y^2=x^3-432n^2$ must therefore have positive rank over $\mathbb Q$. One application rules out integer cubes among the sums and differences of $17^s$ and $521^u$ for all positive $s,u$ with $3\nmid su$. [Cube-sum proof](CubicSupport.md) · [Certified exclusion](CubicSupport.md#a-checkable-exclusion-independent-of-the-prime-support)
- **Two squarefree bases force a primitive elliptic-curve point.** If two bases exceed one, are squarefree and have exponents prime to three, the equality supplies a point on $y^2=x^3+16n^2$ that is indivisible modulo torsion. This holds for all relative sizes of the summands. At rank one, at most one unordered triple of power values in this scope can occur for each $n$. [Primitivity proof](PrimitiveCubicPoint.md) · [Rank-one consequence](PrimitiveCubicPoint.md#a-second-additive-triple-on-a-rank-one-curve)

**What remains after the rank test?** Fix two coprime squarefree bases and the three exponent residues modulo 3, with nonzero residue on the varying base. Among squarefree third bases coprime to $3$ and the fixed bases, of the parity making exactly one base even, the excluded set has lower relative density at least $1/6$. This counts bases before the balance and largest-base tests. Balanced examples with arbitrarily large distinct prime exponents can have a rational point in the required class and satisfy any prescribed fixed modulus. Equality requires a point on the diagonal cubic with coordinates proportional to $(A^{\lfloor r/3\rfloor}, B^{\lfloor s/3\rfloor}, C^{\lfloor u/3\rfloor})$. [Density theorem](CubicSupport.md#how-often-the-rank-test-excludes-a-whole-residue-pattern) · [Examples and remaining gap](CubicSupport.md#what-survives-the-global-descent)

**Which base primes can rule out a primitive point?** For every pair of coprime squarefree $B,C>1$, one can compute a modulus $M$ such that $M\mid D$ rules out any one of $D^3,B^s,C^u$ being the sum of the other two, for all $s,u\ge4$ prime to three. The modulus depends on $B,C$. When all three bases are squarefree and all three exponents are prime to three, every rational nontorsion point already passes the splitting tests at the odd primes dividing the bases. A test at two excludes a rank-two example. Ruling out a primitive point that passes at two remains open as the bases vary. [Splitting proof, progression and limits](PrimitiveCubicPoint.md#a-quadratic-character-that-must-split-at-the-base-primes)

## Prime factors and ideal classes

- **A common divisor of the left exponents forces distinct primes into $C$.** Suppose $A,B>1$ are coprime and $D$ is any odd divisor of both $r$ and $s$. Then $C$ must have at least as many distinct prime factors as $D$ has positive divisors. For $D=h^k$ with $h$ an odd prime, Lean proves the bound $k+1$, including when $h\mid C$. Residues at the primes dividing $C$ can force such a common divisor. When $A$ itself is an $h$th power, this also gives exclusions with three distinct prime exponents in a family where $C$ is a product of two primes. [Prime-count proof](OddOrderDescent.md) · [Three distinct exponents](OddOrderDescent.md#an-exclusion-that-reaches-three-distinct-reduced-exponents) · [Lean theorems](Beal.lean)
- **The right exponent can be recovered from an ideal class.** For a primitive equality with $A,B>1$ squarefree and $r,s,C$ odd, the ideal class selected by the equality has order exactly $2u$ in the class group of $\mathbb Q(\sqrt{-AB})$. In particular $2u$ must divide the class number. [Ideal class and exact order](QuadraticPowerDescent.md#odd-right-base-and-two-squarefree-left-bases)
- **A composite middle base can be excluded for every exponent.** For example $3^r+30149^s=(3506c^2)^u$ has no primitive solution when $c\equiv2\bmod3$ and $c\equiv\pm29\bmod73$. For every fixed modulus $m$, there are candidates with varying base primes that pass both ideal-class tests separately, satisfy the equation modulo $m$, and satisfy $B^s\mid C^u-A^r$. A shared sign excludes one of the two resulting families. [Joint sign and all-exponent exclusion](JointOrientations.md#an-exclusion-for-every-exponent-while-both-ideal-tests-pass) · [Four other families](GeneratorPrimeDivisors.md)
- A single Frey curve constrains the prime multiplicities in several families. For prime $p\ge7$, a primitive equality $(3a^p)^r+(5b^p)^s=C^p$ requires both $-3r$ and $-s$ to be nonzero squares modulo $p$. [Joint multiplicities and a locally soluble septic](JointMultiplicities.md)

**What happens after the sign test?** Fix the bases and the parities of $r,u$. If either exponent is odd, at most two simultaneous choices of square roots occur at the odd primes dividing $B$. In an infinite family that passes the joint sign, $C=2qc^2$ has just three distinct prime divisors. The residues at $q,c$ force $h^3$ to divide both left exponents for an odd prime $h$. Four distinct primes would then have to divide $C$. This excludes those bases for every $r,s,u\ge3$. [Joint root choices](JointOrientations.md#what-survives-in-general) · [Exclusion after the sign test](OddOrderDescent.md#what-the-previous-surviving-sign-permits)

**Where does the prime count stop?** Even after absorbing any perfect powers in the left bases into $r,s$, the resulting exponents can be coprime. For every $C>1$, every depth $v\ge1$ and every pair of coprime reduced exponents $r,s$, there are coprime squarefree $A,B$ with $C^v\mid A^r+B^s$. The case where $v=u$ and both summands are smaller than $C^u$ remains open in general. A right exponent of 4 leaves the prime count unchanged. In the right-fourth-power family previously investigated, the joint sign already follows from the earlier tests. [Coprime exponents and the size gap](OddOrderDescent.md#where-the-test-stops) · [Right fourth powers](JointOrientations.md#why-the-right-fourth-power-gives-no-additional-exclusion-here)

## Fixed-exponent families

The results here concern $A^3+B^5=C^p$. The rational-cover transfer that cancels the three inertia groups using the source exponents can only permute $3,5,p$ for $p\ge11$. Already $(3,4,11)$ lies outside its reach. The common Frey curve can also retain arbitrarily large residual conductor primes in the local equation at that signature. [Cover obstruction](FullConjecture.md#how-far-the-existing-covers-reach) · [Common-curve calculation](FullConjecture.md#a-height-estimate-that-would-suffice)

### Varying the right exponent

- **For every prime $p\ge11$, a primitive solution with $15\mid A$ requires $30\mid A$, $p\nmid C$ and a quintic base $B$ with no prime factor $7$ or $13\bmod15$.** The permitted positive $B$ have density zero. Also $p\mid B$ requires $p\equiv-1\bmod15$. The allowed residues of $B\bmod9$ are $\pm1,\pm2$, restricted to $\pm1$ for $p\equiv\pm2\bmod5$. [Prime-divisor proof](Level135.md#prime-divisors-of-the-quintic-base) · [Genus-eleven target at exponent 11](Level135.md#an-explicit-global-cover-at-exponent-11)
- For every prime $p\ge13$, a positive coprime solution of $A^3+B^5=C^p$ with $3\mid BC$ and $5\mid AC$ would require **$65708269123530=2\cdot3\cdot5\cdot11\cdot19\cdot29\cdot31\cdot41\cdot59\cdot61\cdot79\mid C$** and **$A\bmod220\in\{1,89,131,219\}$**. Some prime divisor $\ell\ge2p-1$ of $C$ satisfies $\ell\equiv\pm1\bmod p$. It is distinct from the eleven listed primes except possibly when $(p,\ell)=(13,79)$ or $(29,59)$. [Parity](UniformParity.md) · [Joint order tests](EvenRightBase.md#the-forced-prime-79) · [Cubic base](EvenRightBase.md#toric-splitting-at-a-common-parameter) · [Further prime divisor](EvenRightBase.md#the-unramified-alternative)
- In this same family a computable test **forces $p\mid C$ for a set of primes of natural density $5/8$**. It uses the reductions of two fixed genus-two Jacobians and leaves the case $p\mid C$ open. [Trace test and density proof](VaryingPrime.md)
- **For each fixed prime $p\ge13$, only finitely many global parameters can support both prescribed cyclotomic lines.** For a given first-cover point on the primitive branch, a cyclotomic $p$-torsion test on an explicit genus-two Jacobian decides whether it lifts to the second. Every finite list of local tests still admits infinitely many parameters. [Global lifting test](CompanionPrym.md) · [Finiteness](EvenRightBase.md#finitely-many-global-parameters-for-each-exponent) · [Local construction](EvenRightBase.md#common-parameters-at-finitely-many-places)

For pairwise coprime exponents $r,s,u$, every $t\ne0,1$ in any field occurs as $-b^s/a^r$ for nonzero $a,b,c$ satisfying $a^r+b^s=c^u$. Thus testing the power equation at an auxiliary prime discards no noncuspidal parameter, even when $15p\mid\ell-1$ for $(3,5,p)$ with $p\ge7$ prime. The stable line in the Frey representation supplies an additional restriction in this family. [Lean proof](Beal.lean) · [Pacetti and Villagra Torcomian, Remark 7.15](https://arxiv.org/html/2512.17845v1#S7.Thmprop15)

### Exponent 11

**There are no positive coprime solutions to $A^3+B^5=C^{11}$ with $3\mid BC$ and $5\mid AC$.** The proof uses a genus-two curve, 2-descent and Chabauty over $\mathbb Q(\sqrt5)$. [Genus-two proof](CuspExclusion.md)

The local sieve forces a stable line, the explicit cover represents it, and descent and Chabauty exclude its finite parameters. [Local sieve](Signature3511.md) · [Isogeny cover](IsogenyCover.md) · [Degree-11 fields](DegreeEleven.md) · [Bounded quintic points](CuspClasses.md#small-points-and-their-images)

### Exponent 19

- **There are no positive coprime solutions to $A^3+B^5=C^{19}$ with $3\mid BC$ and $5\mid AC$.** A solution would give a nonzero strict ideal character. These characters inject into the two-torsion of a torus class group whose ordinary class number is one. The proof uses Wang’s 2026 automorphy preprint and a certified bound for an Artin $L$-value. [Class-number proof and certificates](TorusClass19.md) · [Dyadic exclusion](JointPoints19.md#a-dyadic-tangent-test-on-the-pointed-prym)
- Independently, at $p=19$ a solution would force Mordell–Weil rank at least three on the genus-four Jacobian. A rank upper bound of two would exclude the branch. In that 2-descent, Selmer dimension three requires both $q=0$ and a nonzero Cassels–Tate row. [Rank obstruction](CuspLog19.md) · [Full Selmer dimension](MiddleReciprocity19.md#the-remaining-pairing-can-be-evaluated-at-2)

For the class-number proof, start with the dyadic test and the strict class character. The independent rank calculation follows the genus-four curve through the middle Selmer group and its pairing. [Strict classes](StrictClasses19.md) · [Genus-four curve](Level19.md) · [Descent](Descent19.md) · [Norm conics for the pairing](NormConic19.md)

At exponent 19, the coefficient-recovery script regenerates the cover from the original archive. Its verifier can check the stored coefficients directly. [Coefficient recovery](recover_cover19.py) · [Cover verifier](verify_cover19.py)

### Exponent 31

At $p=31$, a primitive solution with $3\mid BC$ and $5\mid AC$ would give a fourth independent divisor class. The rank-three descent requires strict dimension one and odd localization rank eight. An independent test leaves just 15 possible full $31$-division fields for the normalized plus Frey Jacobian. The cubic base modulo 683 selects one or seven of these fields. Every field passes the comparisons at 31 and 683 for some base. [Rank criterion](CuspLog31.md) · [Ordinary class and dyadic relation test](Dyadic31.md#ordinary-classes-and-nine-dyadic-relations) · [Division-field and base tests](VaryingPrime.md#a-condition-on-the-actual-cubic-base-at-31-and-683) · [Global curve](Level31.md) · [Descent field](Descent31.md)

## Bounded verification

- Lean proves the conjecture for $A,B,C\leq 6$ with unbounded exponents. It also proves that if an odd prime $q$ divides both left exponents and $A,B$ are coprime, then $C$ has two distinct prime factors, one congruent to $1\bmod 2q$. [General theorems](Beal.lean)
- An exact search of bases 1 through 256 and exponents 3 through 1024 found 2,535 distinct equalities between power values and zero primitive solutions. The search counts each equality once across different representations of the same power. [Search program](Search.lean) · [Search result](search.log)

## Reproduce

### Lean and PARI/GP

The repository pins Lean 4.36.0 and mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. With Elan installed, run from the repository root.

```sh
lake exe cache get
lake build
```

The default build checks nine Lean modules, including the joint exponent comparison, the prime count for a common prime power, the height cutoffs, the full-modulus criteria and finite certificates for the locally soluble septic. For the four-candidate result, Lean checks the algebraic lemmas and numerical inequalities. The counting argument is given in the written proof. Some exponent-19 matrix proofs also take generated inputs from their own drivers. [Exponent comparisons and character lemmas](ThreePowers.lean) · [Counting argument](BalancedCharacters.md#at-most-four-candidates-with-unrestricted-prime-factors) · [Prime-count theorems](Beal.lean) · [Example driver and kernel checks](MiddleReciprocity19.md)

Run `gp -fq verify_adapted_frey.gp` with PARI/GP. It checks 1,152 minimal-discriminant and conductor pairs, 1,240 translated polynomial constants and their lift-digit counts, 72,390 all-unit lifts, 640 Legendre twists at 2, 928 Frobenius-stable eigenvalue pairs and 150 finite-field factorizations for the projective image criterion. Lean checks the supporting algebra, including the tame-character inequality and the gap in the Hecke trace bound. The global non-descent theorem and the bound on the even-base exponent are written proofs. [PARI certificate](verify_adapted_frey.gp) · [Lean identities](ThreePowers.lean) · [Frey construction](AdaptedFrey.md) · [Non-descent](FreyConductorCoverage.md) · [Exponent bound](HilbertSources.md)

For the bounds without the two own-base divisibilities, `lake env lean ThreePowers.lean` checks `frey_biquadratic_sign_vector` and `frey_dyadic_power_normalization` and prints their axiom dependencies. The modularity lifting, dyadic monodromy calculation and application of the superelliptic height theorem are written arguments. [Lean lemmas](ThreePowers.lean) · [Proof and sources](ModularityBridge.md)

The same command checks `runge_rank_place_bound`, `balanced_power_cofactor` and `power_parameter_and_extra_prime`. These verify the place-count inequality, the cofactor identity and its prime-divisor consequence. The height bound, construction of the two field extensions and effective finiteness for polynomial families are written proofs. [Lean declarations](ThreePowers.lean) · [Number-field and height arguments](MovingPrimeRunge.md)

For the common splitting condition, `lake env lean ThreePowers.lean` checks `differences_span_zero_sum`, `infinity_parameter_scaling`, `strict_localization_from_division` and `division_from_torsion_lift`. The class-group quotient, the construction of $M$ and the local solvability results are written proofs. [Lean declarations](ThreePowers.lean) · [Arithmetic and geometric arguments](JointFactorSelmer.md)

For the exponent count, the same command checks `cusp_chart_inverse`, `cusp_factor_order_difference`, `character_kills_fixed_class`, `depth_layer_map_iff` and `occupied_depth_bound`. It prints only standard Lean axioms for each declaration. The full project build passed. The identification of the exact depth, the height and rank bounds, and class-group reflection are written arguments. [Lean declarations](ThreePowers.lean) · [Proof and sources](ExponentDepths.md)

For the uniform exponent bound, `lake env lean ThreePowers.lean` checks `plus_rotation_discriminant`, `dickson_eval_sum`, `dickson_thue_square`, `thue_cofactor_unit`, `thue_odd_valuation`, `thue_fixed_trace`, `dickson_affine_orbit_average`, `plus_cartier_exponents` and `plus_dyadic_orientation`. The nine declarations report only standard Lean axioms. The full project build passed. The Thue height estimate, the modularity and irreducibility arguments, level lowering and the finiteness deduction are written proofs. [Lean declarations](ThreePowers.lean) · [Proof and sources](MovingPrimePlus.md)

For the joint-cover theorem, `lake env lean ThreePowers.lean` checks `joint_cusp_unramified`, `joint_cusp_subdirect`, `joint_cusp_periods`, `joint_cusp_width_count` and `joint_cusp_denominator`. The focused file check passed with the pinned Lean and mathlib versions and only standard Lean axioms for these declarations. The existence of the lifts, the monodromy and modularity arguments, and the applications of Runge and Darmon–Granville are written proofs. [Lean declarations](ThreePowers.lean) · [Proof and sources](JointCuspRunge.md)

For several moving odd primes, the same command checks `runge_pair_cycle`, `runge_coprime_orbit_size`, `runge_two_places`, `runge_support_height` and `runge_thue_valuation`. The focused check passed with only standard Lean axioms for all five. The auxiliary functions, height comparison, cusp residue fields and modularity deductions are written proofs. [Lean declarations](ThreePowers.lean) · [Proof and sources](MovingSupportRunge.md)

For the forced divisor, `lake env lean ThreePowers.lean` checks `plus_cusp_edge_character`, `eisenstein_unit_root`, `eisenstein_tame_norm`, `eisenstein_toric_norm`, `eisenstein_bernoulli_squares` and `eisenstein_split_places`. All six passed the focused check with the pinned toolchain and only standard Lean axioms. They cover the sign and eigenvalue calculations, two local ramification consequences, a Bernoulli identity and the scalar count at split places. The geometric realization, class field calculation and deduction for the Diophantine equation are written proofs. [Lean declarations](ThreePowers.lean) · [Proof and sources](EisensteinSupport.md)

Run `gp -q -f verify_cubic_support.gp` with PARI/GP to check the balanced example from the cubic descent and certify an odd multiple of each of the five class numbers. Lean checks the point and cube-sum identities. The density bound uses published Selmer averages in the written proof. [Lean identities](ThreePowers.lean) · [Density argument and sources](CubicSupport.md#how-often-the-rank-test-excludes-a-whole-residue-pattern)

Run `gp -q -f verify_primitive_cubic_point.gp` to reproduce the class groups, prime-ideal classes, ranks and congruences in the two higher-rank examples. Lean checks six algebraic and numerical lemmas used in the written primitivity and splitting proofs. [Lemmas](ThreePowers.lean) · [Proofs](PrimitiveCubicPoint.md)

### Integer certificates

Run `python3 -I -B verify_eisenstein_bernoulli.py` for the outside pair $7,11$. It checks the Bernoulli congruence on all 15 characters separately at $p=31,61,151$, using each character’s primitive conductor. The three residues of $\zeta_K(-1)$ are $5,25,114$, respectively. [Arithmetic check](verify_eisenstein_bernoulli.py) · [General calculation](EisensteinSupport.md#computing-the-space-of-permitted-classes)

Run `python3 -I -B verify_runge_cusp_orbits.py` to reproduce the Kummer residue matrices at $617$. The determinants are $2\bmod7$ and $8\bmod11$, so the matrices have ranks four and two, respectively. [Certificate](verify_runge_cusp_orbits.py) · [Use in the orbit count](MovingSupportRunge.md#a-component-with-exactly-four-arithmetic-orbits)

Run `python3 -B verify_exponent_gap.py` to check the squarefree size example and the square-summand exclusion. It downloads the authors’ table and verifies its SHA-256 digest, or accepts a local copy as its argument.

Run `python3 -B verify_balanced_characters.py` to check the squarefree balanced example and its three congruences using integer arithmetic.

### Fixed-exponent calculations

Run the Python certificates with assertions enabled. The first command recomputes the local trace tables offline. The second also compares the Hecke coefficients against the public LMFDB SQL mirror and requires `psql` and network access.

```sh
python3 -B verify_signature3511.py
python3 -B verify_signature3511.py --lmfdb
```

The following commands check the birational map, identification with the Frey cover, cusp restrictions, rank bound and the two logarithm matrices. The FLINT scripts declare their dependencies for `uv`. The descent and the independent Coleman integration were run with SageMath 10.10. Lean checks the finite permutation, trace, residue and matrix calculations. The global arithmetic geometry is given as a written proof.

```sh
uv run --python 3.12 verify_hyperelliptic.py
sage -python verify_belyi_ramification.py
uv run --python 3.12 verify_monodromy.py
python3 -B verify_cusp_classes.py
sage -python rank_certificate.py
uv run --python 3.12 chabauty_certificate.py
sage -python verify_coleman.py
```

### Bounded search

To repeat the bounded search with the same Lean environment, run

```sh
lake env lean -j1 --run Search.lean 256 3 1024
```
