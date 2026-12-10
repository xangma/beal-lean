# Effective height at a fixed cube-free product

Let $X+Y=H$ be primitive and positive, with three nonunit powers of independently reduced exponents (4 or odd primes). Write $XYH=nt^3$ with $n>0$ cube-free. The following criterion uses a matrix over $\mathbb F_3$ computed solely from $n$.

**If $n$ is even and the kernel consists only of constants, there are no such equalities. One can return $K(n)=0$.** For example it excludes $n=2q$ for every prime $q\equiv1\bmod3$ with $2^{(q-1)/3}\not\equiv1\bmod q$. The construction below allows arbitrarily many distinct primes in $n$. There is no restriction on the Mordell–Weil rank, the factors of $t$, or their multiplicities. For an arbitrary $n$ the known finiteness theorem still gives no computable height cutoff. [Fixed-product finiteness](CubicSupport.md#from-the-exponent-bound-to-finiteness)

## The coefficient assignment as a linear equation

Sign the three terms to have sum zero, writing them $M_i=c_i u_i^3$ for $i\in\mathbb F_3$. The positive cube-free coefficients are pairwise coprime with product $n$. At $t\mid n$ put $b_t=v_t(n)\in\{1,2\}$ and let $f(t)$ name the term containing $t$. This is a single assignment for the three coordinates. Construct the following rows on the columns $S=\{t:t\mid n,\ t\text{ prime}\}$.

* For $q\in S$ with $q\equiv1\bmod3$, let $\chi_q:\mathbb F_q^\times\to\mathbb F_3$ be any nonzero cubic character in additive notation. Compute it by identifying the three values of $x^{(q-1)/3}$ with $0,1,2$, sending 1 to 0.
* If $3\in S$, use $\chi_3:(\mathbb Z/9)^\times\to\mathbb F_3$ with $\chi_3(2)=1$. Its kernel is $\{\pm1\}$. There is no row at 2 or at primes $q\equiv2\bmod3$.

The row at $q$ acts by
$$
 L_q(f)=\sum_{t\in S,\ t\ne q} b_t\,\chi_q(t)\bigl(f(t)-f(q)\bigr).
$$
Every equality supplies $L_q(f)=0$. In fact, with $i=f(q)$, the other two coordinates are units at $q$. At $q\ne3$, reduction of $M_i+M_{i+1}+M_{i-1}=0$ gives $\chi_q(c_{i+1})=\chi_q(c_{i-1})$, since $-1$ and the unit cube factors are cubes. At $q=3$ use the same argument **modulo 9**. The occupied term is a true power divisible by 3 and hence divisible by 9, even if $b_3=1$. The weights $f(t)-i$ are respectively $0,1,-1$ on the three terms, giving the displayed row. Changing the generator of a character scales its row by a unit. Permuting term labels acts on $f$ by $f\mapsto\pm f+j$ and preserves its kernel membership.

Constants are always in the kernel. If these are its only vectors and $n>1$, all coefficient primes belong to the same term, so the other two terms are actual integer cubes even when their selected labels differ from 3. Sign their roots to obtain $x^3+y^3=Z^e$ with $Z>1$ positive, for either position of the designated term. All three bases are nonzero and coprime in pairs. Here $e\ne3$ because its coefficient is $n>1$. Chen–Siksek's Theorem 2 excludes $e=4$ and the odd primes below 17. For prime $e\ge17$, Proposition 2.1(i) makes $Z$ odd. Its normalization $2\mid xZ$ is automatic if $Z$ is even and available by exchanging the two cube roots if $Z$ is odd. Since $n\mid Z^e$, even $n$ is impossible. For odd $n$ this argument still allows an odd target divisible by 3 and forces valuation exactly 3 on the even cube term by that proposition. Its selected label must then be 3. The case $n=1$ is Fermat's theorem for cubes. [Chen–Siksek, Theorem 2 and Proposition 2.1](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3)

Thus every even $n$ arising from a Beal equality must have matrix nullity at least two. Nonconstant kernel vectors are only necessary assignments. The proof compares characters of the actual coprime terms, and the last implication uses the third global power. For example $5^3-3^3=98$ gives a primitive point with two nonunit cubes. At $n=98=2\cdot7^2$ the single row forces $f(7)=f(2)$ because $2^2\not\equiv1\bmod7$. The even term 98 fails the third power condition. The associated Fermat cubic has a nontorsion point, so a rank-zero argument alone would miss this example. [Dasgupta–Voight, §1.1, torsion on the Fermat cubic](https://sites.math.duke.edu/~dasgupta/papers/clay.pdf#page=1)

## An unbounded family of excluded inputs

Take $n=2^\alpha 3^\beta\prod_{j=1}^m q_j^{\gamma_j}$, with $\alpha,\gamma_j\in\{1,2\}$ and $\beta\in\{0,1,2\}$. Choose distinct primes $q_j\equiv1\bmod9$ at which 2 is a noncube and 3 and every other $q_i$ are cubes. The $q_j$ row has only one nonzero off-diagonal weight, at 2, and forces $f(q_j)=f(2)$. When present, the row at 3 also only sees 2 off its diagonal. Hence the kernel consists exactly of constants, independently of $m$ and of every allowed coefficient multiplicity.

These conditions can be maintained for arbitrarily many, arbitrarily large primes. Given a finite list, let
$$
 F=\mathbb Q\bigl(\mu_{9\prod q_i},\sqrt[3]{3},\sqrt[3]{q_1},\ldots,\sqrt[3]{q_m}\bigr).
$$
This is Galois, contains $\mu_3$ and is unramified at 2. The cyclotomic conductor is odd and each defining cubic has odd discriminant. At any place over 2, $x^3-2$ is Eisenstein. Thus $F(\sqrt[3]2)/F$ has degree 3 and the total extension is Galois over $\mathbb Q$. Take rational primes with Frobenius in the conjugacy class of a nonidentity element of that order-three subgroup. They split in $F$ and keep 2 a noncube. Each new prime is $1\bmod 9\prod q_i$, and all the previous primes and 3 are cubes modulo it. Conversely its residue 1 is a cube at each previous prime. Chebotarev gives infinitely many choices above any lower bound. Testing successive primes by modular exponentiation is therefore a terminating construction of each next member. [Chebotarev's theorem, Lenstra, Theorem 3.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3)

## Exact denominators and the effective step still needed

For cyclic $(i,j,k)$ the three points on the integral $J_n$ have
$$
 \xi_i=-c_jc_k u_j u_k/u_i^2,\qquad
 \eta_i+\epsilon/2=-\frac{n(M_j-M_k)}{2M_i},\qquad \epsilon=n\bmod2 .
$$
The common completed-square equation is $(\eta+\epsilon/2)^2=\xi^3+n^2/4$. The chord through $T=(0,(n-\epsilon)/2)$ gives $P_{i+1}=P_i+T$ with $3T=0$. The same formulas hold for odd $n$ by completing the square over $\mathbb Q$. Reversing the cyclic order negates the points. The square root $B(P_i)$ of the reduced abscissa denominator is exactly $|u_i|$, since the numerator is coprime to $u_i$. [Marked formula and primitivity](CubicSupport.md#the-nine-cube-classes-supported-on-two-and-three) · [General signed chord identity](../lean/ThreePowers.lean)

If $|M_i|=Z_i^{e_i}$, then at **every** prime $s$,
$$
  3v_s(u_i)+v_s(c_i)=e_i v_s(Z_i).
$$
A cube label gives $c_i=1$ and $|u_i|=Z_i$, with no additional power on its denominator. For $e_i=4$ or a prime $\ge5$, let $d_i$ be the product of $s^{r_s}$ over $s\mid c_i$, where $0<r_s<e_i$ solves $3r_s\equiv-v_s(c_i)\bmod e_i$. Then $|u_i|=d_i h_i^{e_i}$ and $Z_i=(c_i d_i^3)^{1/e_i}h_i^3$. Primes of $d_i$ may recur in $h_i$. Scaling this chart by $(\xi,\eta)\mapsto(d_i^2\xi,d_i^3\eta)$ gives an integral Weierstrass model with reduced abscissa denominator $h_i^{2e_i}$, including at primes dividing $d_i$. For at least one occupied term the earlier exponent bound makes the possible scaled models and exponents a finite computable list at fixed $n$. Everest–Reynolds–Stevens, Theorem 1.1, now applies literally, but its use of Faltings gives no height bound. Their effective Theorem 1.6 requires a given subset in a rational isogeny image of degree greater than one and support of the denominator on a single prime. The valuation identities constrain each multiplicity. A bound on the number of prime divisors from the three simultaneous powers remains unproved. [Fixed-product exponent bound](CubicSupport.md#the-comparison-at-a-divisor-of-the-designated-power) · [Everest–Reynolds–Stevens, Theorems 1.1 and 1.6, Remarks 1.4 and 1.8](https://doi.org/10.1112/blms/bdm061)

A computable bound on **any one** $|u_i|$ in each equality would suffice. Enumerate its position, the coefficient assignments and its finitely many signed values. Each gives a binary cubic $c_j x^3+c_k y^3=M$ with fixed $M\ne0$. If it is irreducible the Thue equation is effectively soluble. Otherwise coprime cube-free coefficients force $c_j=c_k=1$. Enumerate the signed divisors $v=x+y$ of $M$ and use $xy=(v^3-M)/(3v)$ to recover $x,y$ from a quadratic. The maximum of the recovered absolute terms bounds $H$. Conversely $|u_i|^3\le H$ for all three. Thus this coordinate bound is the exact missing effective step on the unresolved inputs. [Tzanakis–de Weger, effective solution of Thue equations](https://doi.org/10.1016/0022-314X(89)90014-0)

## What finite denominator data can preserve

For the two-cube placement, the designated chart really is in a rational degree-three isogeny image. A primitive point $Q=[x:y:w]$ on $x^3+y^3=nw^3$ maps to the marked point with $\xi=-xy/w^2$ by the dual isogeny. Its translates have denominator roots $|x|,|y|$ in some order. The terms are pairwise coprime. If a prime divides $x,y$, then its third power divides $nw^3$ and cube-freeness forces it into $w$. A prime dividing $w$ and either $x$ or $y$ divides the other by the equation. Both cases contradict primitive coordinates. A prime of $n$ dividing either $x$ or $y$ would divide both. The earlier index-three statement on the other curve does not bound any of these three integers. [Isogeny and its index](FermatCubicDenominator.md#the-rational-lift-and-its-index)

**Finite-place control.** Fix any cube-free $n>2$ with a nonboundary rational point $Q_0$ on this Fermat cubic. For any finite set of primes, one can preserve the exact denominator valuations of **all three** of its charts at these primes and its real sign placement, yet give each denominator arbitrarily many new prime divisors. The resulting primitive additive equalities have two global cubes. Whether the third term is a power is an additional condition.

Indeed, $Q_0$ and its isogeny image $P_0$ are nontorsion. On multiples of $Q_0$ the three tested points are $kP_0+iT$. Near a nonboundary point the three valuations are locally constant. Each such neighborhood on the local Fermat curve contains a coset of an open subgroup of finite index. Taking a common multiple of these indices gives an arithmetic progression of $k$ through the seed index preserving all the valuations. An infinite subsequence stays in any prescribed real neighborhood of the seed, by recurrence in the compact real elliptic group. For any fixed finite set $S$ only finitely many of the distinct points in each chart have denominator supported on $S$, by Siegel's theorem for $S$-integral points. Choose a common index outside the union of these three finite sets, preserving the old valuations and signs. Take one new denominator prime per chart, and refine the progression through this new index to preserve their positive depths. Iteration gives the assertion, with pairwise disjoint denominator primes by primitivity. In particular a finite test passed by a putative genuine two-cube solution, including its coefficient-prime depths, cannot on its own force a bound or prime-power support on one chart. The proved compatibility concerns the indicated valuations and the real signs. Prescribing normalized local units or a global exponent requires further input. It works in the cyclic subgroup of the seed in any ambient rank. [Siegel's theorem, Silverman IX.3.2.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=291)

For the surviving $n$, finiteness and the effective bound for one label stand. A height bound still needs to use the global power conditions away from every finite collection of primes or another independent height estimate. An effective cutoff for each $n$ would leave infinitely many inputs for the full conjecture.

## Verification

`python3 -B verify_cube_product_partition.py 98` gives the row $(1,2)$ at 7. At the input 42, the same command with `42` gives rows $(1,1,1)$ at 3 and $(1,2,0)$ at 7, of rank two. The finite checks exercise both types of row. The infinitude argument and the application of Chen–Siksek are written proofs.

`lake env lean ThreePowers.lean` checks `Beal.cube_partition_signed_row` (the signed character sum), `Beal.cube_partition_one_weight` (one off-diagonal weight) and `Beal.cube_partition_dilation` (the rational scaling identity). The full file with SHA-256 `30a3e22f82c41523f8c54cce0ce3fd23fe4c34570e04ba20912690117a56dcd0` passed with Lean 4.36.0. The number-theoretic applications and the recurrence and Siegel argument are written. [Lean declarations](../lean/ThreePowers.lean) · [Exact matrix computation](../scripts/verify_cube_product_partition.py)
