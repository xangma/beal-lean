# Whole-space exclusions for two left exponents

Let $P,Q$ be **any two distinct primes in $\{23,31,127\}$**. For any distinct primes $r,s\ge5$ there is no primitive positive equality
$$
                 (P^i a^s)^r+(Q^j b^r)^s=2^n,\qquad s\nmid i,\quad r\nmid j.                 \tag{1}
$$
Here $i,j,n$ are positive, $a,b$ are arbitrary positive odd integers, and the two outside bases are coprime. Equivalently, in $A$ the only prime with multiplicity indivisible by $s$ is $P$, and in $B$ the only prime with multiplicity indivisible by $r$ is $Q$. Every other prime factor may vary. The assertion includes every right exponent $u\ge3$ with $C=2^h$ by taking $n=hu$.

**With the other base unrestricted**, there is no primitive positive $(23^i a^s)^r+B^s=2^n$ for any prime $s\ge7$, any integer $r\ge3$, any $i\ge0$ and outside bases greater than one. Equivalently, a primitive $A^r+B^s=2^n$ in this range would force a prime **different from 23** to occur in $A$ to multiplicity indivisible by $s$. This also covers $r=3$ and $r=4$.

There is a stronger criterion for arbitrary right support. For $A^r+B^s=C^u$ put $V=A^rB^sC^u$ and $T_p=\{\ell\text{ odd prime}:p\nmid v_\ell(V)\}$. If $v_2(V)\ge4$, **$T_r$ and $T_s$ cannot be distinct singletons from $\{23,31,127\}$.** The criterion allows any placement of the even term. For example, (1) remains impossible with right side $2^n c^{rs}$ for every $n\ge4$ and every positive odd $c$ coprime to the outside bases. Its prime factors, their number, and their quadratic residue classes may vary.

These results exclude both comparable and unequal summands, at every height and with both left exponents free. The earlier fixed-support theorem bounds height effectively after fixing one left exponent. Its bound uniform in the two left exponents uses a gap of power size between the smaller summand and the target. The balanced small-prime result allows $23$ to account for an arbitrarily small share of $\log A$, as happens for $A=23a^s$ with a large prime $a$. [Perfect-power gap theorem](PerfectPowerGap.md) · [Balanced small-prime bound](BalancedOutsidePrimes.md)

## The common local data

Assume (1). Both odd bases exceed one, so $n>4$. The same normalized semistable full-rational-2-torsion Frey curve yields irreducible weight-two comparisons of trivial character in characteristics $s$ and $r$. The respective exact levels are $P$ or $2P$, and $Q$ or $2Q$. For characteristic $p$, the level is odd precisely when $p\mid n-4$. All these statements allow either residual characteristic to divide an outside base. With one choice $\delta=\pm1$ the two retained odd signs are $(-\delta2^n/P)$ and $(\delta2^n/Q)$, using Legendre symbols. They are **opposite** since each eligible prime is $7\bmod8$. At 2 the curve is multiplicative with a common sign $\sigma$. A newform at even level has $a_2=\sigma$. At odd level it satisfies $a_2\equiv3\sigma\bmod\lambda_p$ for its prime $\lambda_p\mid p$. [Exact levels, irreducibility and signs](JointFreyComparisons.md)

At 3 the two newforms must select one integer $t_3\in\{-4,0,4\}$, with $a_3(f_p)\equiv t_3\bmod\lambda_p$. Good reduction of the Frey curve gives zero by full rational 2-torsion and Hasse's bound. Multiplicative reduction, necessarily removed on both sides, gives $\pm4$ with the same sign. The corresponding integers at 5 are $t_5\in\{-6,-2,2,6\}$, with good values $\pm2$ and removed values $\pm6$. This remains true for $p=5$. A good curve is then ordinary since its trace is $\pm2$. A removed multiplicative 5 has an ordinary unramified quotient of value $\epsilon_5=\pm1$. The weight-two form of level prime to 5 with the same residual representation is ordinary, with $a_5\bmod\lambda_5$ the value on that quotient. Thus the good values reduce to $\pm2$ and the removed values to $6\epsilon_5\equiv\epsilon_5\bmod5$. The four residues remain distinct. [Edixhoven, Theorems 2.5–2.6](https://pub.math.leidenuniv.nl/~edixhovensj/public_html_rennes/publications/weight.html) · [Wiles, Theorem 2.14](https://www.wstein.org/edu/Spring2003/21n/papers/Wiles%2CModular_Elliptic_Curves_and_Fermats_Last_Theorem.pdf#page=62)

## The six exact newspaces

At levels $q,2q$ with $q=31,127$, restrict to the entire rational $U_q=\epsilon$ eigenspace. The table gives its dimension, $D_2=|\det(T_2^2-9I)|$ at odd level, and $|\det(T_3-tI)|$ for the three possible $t$. The zero in the $D_2$ column at even level omits that condition.

| $N$ | $\epsilon$ | dimension | $D_2$ | $t=-4$ | $t=0$ | $t=4$ |
|---:|:---:|---:|---:|---:|---:|---:|
| 31 | − | 0 | | | | |
| 31 | + | 2 | 55 | 4 | 4 | 20 |
| 62 | − | 1 | 0 | 4 | 0 | 4 |
| 62 | + | 2 | 0 | 22 | 2 | 6 |
| 127 | − | 3 | 153 | 19 | 3 | 109 |
| 127 | + | 7 | 217161 | 10352 | 16 | 1680 |
| 254 | − | 5 | 0 | 1152 | 0 | 384 |
| 254 | + | 6 | 0 | 304 | 32 | 4176 |

A surviving eigenform would make both corresponding determinants divisible by $p$. Indeed each determinant is a product of integral eigenvalues over all conjugates, and its reduction at a prime extending $\lambda_p$ has a zero factor. This only uses a necessary condition and works in every coefficient field. For $\epsilon=+$ with $t=0$, and for $\epsilon=-$ with $t=\pm4$, every applicable gcd divides $1152=2^7 3^2$. Thus a survivor has $\epsilon=-$ for good 3 and $\epsilon=+$ for removed 3. The two signs coincide if the primes are 31 and 127, contradicting (1)'s opposite signs. [Exact Hecke matrices and determinants](../scripts/verify_whole_frey_spaces.gp)

At 23 and 46 the full newspace has $U_{23}=I$. Consequently the companion sign is negative and $t_3=0$. At 23 the identities $T_3^2=5I$, $T_3+2T_2+I=0$ and $T_5=2T_2$ force $p=5$, $a_2\equiv2=-3\bmod5$, and $a_5\equiv4\bmod5$. At 46 the sole eigenform has $(a_2,a_3,a_5)=(-1,0,4)$. In both cases $\sigma=-1$ and $t_5\equiv4\bmod p$.

* For companion 31, the negative eigenspace is empty at level 31 and has $U_2=+I$ at level 62. This contradicts $\sigma=-1$.
* For companion 127 at odd level, the negative sign and $t_3=0$ give $\gcd(153,3)=3$. At level 254 the joint $(U_2,U_{127})=(-1,-1)$ eigenspace has dimension one and $a_5=-1$. For $t_5=-6,-2,2,6$ the distances from 4 are $10,6,2,2$, and the distances from $-1$ are $5,1,3,7$. Both distances can have a prime divisor at least five only in the first column, where both primes must be 5. The residual characteristics are distinct.

This proves (1). A sign-only instance occurs when $\{P,Q\}=\{23,31\}$ and $n\equiv4\bmod rs$. Both whole spaces have positive odd sign. For the $A$ side the allowed signed dyadic square classes are $\{-1,-2\}$, and for the $B$ side they are $\{1,2\}$. The common comparisons at 2, 3 and 5 give the unrestricted theorem above.

One can also see why testing the spaces separately loses information. At 62 the negative $U_{31}$ eigenform has $(a_2,a_3,a_5,a_{127})=(1,0,-2,-8)$. At 254 the double-negative eigenform has $(a_2,a_3,a_5,a_{31})=(-1,0,-1,-10)$. Take $s=17,r=7$ and $2rs\mid n$. Separately, the opposite removed-prime coefficients are $128\bmod17$ and $32\bmod7$, the dyadic signs are allowed, and the 3 and 5 coefficients each admit a local value. Together the forms require opposite dyadic signs, different reduction types at 5 and equal retained odd signs. These are exact comparisons for candidate forms. [Simultaneous operator checks](../scripts/verify_whole_frey_spaces.gp)

## Moving right support and the Eisenstein alternatives

Write $T_p=\{q\}$. Normalizing the three terms once gives exact level $q$ or $2q$ in characteristic $p$, for any placement of the even term. If $v_2(V)=4$, the Frey curve has good ordinary reduction at 2, so its trace is $\pm1$. At each of the exact odd levels 23, 31 and 127 the absolute determinant of $T_2^2-I$ on the entire newspace is 1. The good-2 comparison already gives a contradiction. If $v_2(V)>4$, the dyadic comparison uses $\sigma$ as above, while the signs at the two odd primes can now be freely tested. [Local models and level formula](JointFreyComparisons.md)

For each choice of retained odd sign, restrict to its eigenspace and, at even level, to the simultaneous $U_2=\sigma$ eigenspace. Compute the gcd of $|\det(T_3-t_3I)|$, $|\det(T_5-t_5I)|$ and, at odd level, $|\det(T_2-3\sigma I)|$. A zero gcd leaves every residual prime possible. Match the two lists on $(\sigma,t_3,t_5)$, keeping distinct residual primes at least five. The complete list has $\sigma=+1,t_3=4,t_5=6$ and positive odd signs throughout.

| Exact levels in increasing order | Corresponding residual characteristics |
|---|---|
| $23,31$ | $11,5$ |
| $23,127$ | $11,7$ |
| $31,127$ | $5,7$ |

The determinant tests give necessary congruences. In every row at least one form must have $(q,p)=(23,11)$ or $(31,5)$. For its actual prime $\lambda_p$ it must satisfy $a_2\equiv3,\ a_3\equiv4,\ a_5\equiv6$. At level $q$ compare it to the weight-two Eisenstein series with constant $(q-1)/24$ and coefficient $\sum_{d\mid m,\ q\nmid d}d$ at index $m\ge1$. The constant vanishes modulo $\lambda_p$. Up to index five its positive coefficients are $1,3,4,7,6$, with $a_4(f)=a_2(f)^2-2\equiv7$. The weight-two Sturm bounds $\lfloor(q+1)/6\rfloor$ are 4 and 5. Multiplying both series by 24 clears denominators and gives congruence of every coefficient. Chebotarev and Brauer–Nesbitt now identify the residual semisimplification with $1\oplus\bar\chi_p$, where $\bar\chi_p$ is the cyclotomic character. This contradicts the irreducibility of the Frey representation. Thus all three alternatives disappear even when the two retained odd signs may agree. [Complete pair computation](../scripts/verify_whole_frey_spaces.gp) · [Mazur, prime-level Eisenstein series](https://www.numdam.org/article/PMIHES_1977__47__33_0.pdf#page=47) · [Sturm, modular-form congruences](https://doi.org/10.1007/BFb0072985)

**Consequences independent of the other level.** Suppose $p\ge5$ is prime and $v_2(V)\ge4$. Then $T_p=\{23\}$ requires $p=5$, nonsplit multiplicative reduction at 2 and 5, and good reduction at 3. If $T_p=\{31\}$ or $\{127\}$, it requires $v_2(V)>4$ and $p\nmid v_2(V)-4$. The opposite comparison may have arbitrarily large level.

To verify this, keep every row in each single space before matching. At 23 or 46 only $p=5$ with $(\sigma,t_3,t_5)=(-1,0,-6)$ or, at 23, $p=11$ with $\sigma=+1$ remains. At the odd levels 31 and 127 the sole possible characteristics are 5 and 7 respectively, both with $\sigma=+1$. For all three odd-level exceptions $(q,p)=(23,11),(31,5),(127,7)$, the condition $a_2\equiv3$ already forces the Eisenstein congruence. For each eigenform orbit write the coefficients through its Sturm bound $4,5,21$ as polynomials in an integral field generator $y$. The checker verifies their denominators are $p$-units. Modulo $p$, the gcd of the field polynomial and $a_2(y)-3$ divides every $a_m(y)-\sum_{d\mid m}d$ through the bound. Every actual prime with that $a_2$ maps $y$ to a root of this gcd. Sturm and irreducibility finish as above. This single-characteristic argument uses the valuation formula for the semistable full-2-torsion curve and requires no second prime exponent. [Whole-space and Sturm checks](../scripts/verify_whole_frey_spaces.gp) · [Semistable Frey comparisons, §§3–4](https://doi.org/10.4153/CJM-1997-056-2)

For the dyadic family with $A=23^ia^s$, if $s\nmid ir$ then $T_s=\{23\}$ and $n>4$ by positivity. Hence $s\ge7$ is impossible. If $s\mid ir$, both odd summands have common exponent $s$, and the odd quotient $(x^s+y^s)/(x+y)>1$ cannot divide $2^n$. This proves the unrestricted-$B$ assertion.

## Where disjoint sign spaces end

**Uniform sign bound.** For every squarefree $N\ge N_* = 2^{64}$, every simultaneous choice of signs at **all** $q\mid N$ occurs on a weight-two newform of level $N$ and trivial character.

Write $w=\omega(N)$ and $L=1+\log(2\sqrt N)$. Martin's dimension formula bounds the full newspace dimension below by $\varphi(N)/12-(7/12)2^w-1$. For $d\mid N$, $d>1$, his trace bound gives $|\mathrm{tr}\,W_d|\le2^{\omega(N/d)+1}h(\Delta_d)+1$, with $\Delta_d$ the discriminant of $\mathbb Q(\sqrt{-d})$. Minkowski supplies an integral ideal of norm at most $(2/\pi)\sqrt{|\Delta_d|}<2\sqrt d$ in each class. The quadratic Euler factors bound the number of ideals of norm $m$ by $\tau(m)$. Summing over $m\le x$ gives at most $x(1+\log x)$, so $h(\Delta_d)\le2\sqrt d\,L$. Applying the simultaneous sign projector and expanding the divisor sum gives
$$
  2^w\dim S_2^{\rm new,\epsilon}(N)
  \ \ge\ {\varphi(N)\over12}-6L\prod_{q\mid N}(\sqrt q+2).
$$
Here $\sum_{d\mid N}2^{\omega(N/d)}\sqrt d=\prod_{q\mid N}(\sqrt q+2)$, which also dominates $2^w$. These estimates include $d=2,3$. [Martin, Corollary 1.5, Theorem 2.1 and Proposition 3.2](https://kimballmartin.github.io/papers/refined-dim.pdf)

For $q\ge16$, put $z=q^{1/4}\ge2$. Then $z(z^2+2)\le z^4-1$. For $q=2,3,5,7,11,13$, lower bounds for $(q-1)/(q^{1/4}(\sqrt q+2))$ are $1/5,3/8,3/5,3/4,1,1$, respectively. Their product exceeds $1/32$. Therefore $\prod_{q\mid N}(q-1)/(\sqrt q+2)\ge N^{1/4}/32$. For $z=N^{1/4}\ge65536$, the inequality $\log(z/65536)\le z/65536-1$ gives $2304(1+\log 2+2\log z)<z$. The dimension is strictly positive. Since $U_q=-W_q$ at these squarefree weight-two levels, this proves the bound for either sign convention. [Lean inequalities](../lean/ThreePowers.lean)

If either exact level reaches $N_*$, its retained signs accept every signed square class and every retained dyadic sign permitted by the other space. This argument concerns the retained signs. At a removed prime the Hecke coefficient still has to satisfy its congruence in the same coefficient-field prime as at the other places.

For dyadic right support there is even an explicit bound on where **a new incompatibility from retained signs alone** can occur among pairs that already pass both individual comparisons. Each exact level contains an odd prime. Otherwise one outside base is a power of the opposite exponent and the two odd summands have a common odd exponent $v$. The quotient $(x^v+y^v)/(x+y)$ is an odd integer greater than one for positive odd $x,y>1$. If both levels are below $N_*$, choose an odd prime $q$ of the opposite level. It is removed in characteristic $p$. Either $p=q<N_*$, or $p$ divides the nonzero absolute norm of $q+1-\epsilon_q a_q(f_p)$. Every conjugate of $a_q$ has absolute value at most $2\sqrt q$. Since $[K_{f_p}:\mathbb Q]\le\dim S_2^{\rm new}(N_p)\le N_p$ by the dimension formula, both $r,s$ are at most $(\sqrt{N_*}+1)^{2N_*}$ in this bounded-level case. The explicit constants serve to delimit the sign argument. [Deligne, Weil bound](https://www.numdam.org/articles/10.1007/BF02684373/)

## Large levels can also agree at 3 and 5

For every distinct $r,s\ge7$, both exact levels can grow arbitrarily large while the retained signs, the two designated removed-prime tests and the common good traces at 3 and 5 all pass. Use the earlier $M=64$ construction with large designated $P,Q$, requiring $m\equiv1\bmod3,\ m\equiv0\bmod5,\ k\equiv1\bmod15$. The two comparison curves are good at 3 and 5. At 3 both traces vanish. At 5 the root triples $\{0,3,4\}$ and $\{0,1,4\}$ are translates, both of trace $-2$. The CRT conditions on $P,Q,m,k$ remain compatible. The two lowered forms thus have a common choice $D=1,\sigma=+1$. [Construction and designated primes](JointFreyComparisons.md)

These local values are available for the same primitive base data at their stated precisions. With $A=A_0a^s,B=B_0b^r$ as in that construction and $H=2^n$ with $2rs\mid n$, prescribe $A^r/H=-1,\ B^s/H=2$ locally at 3 and 5. The $rs$th-power maps are automorphisms on both local unit groups. The cubic $x^3-H^2x$ has traces $0,-2$ there since $H$ is square. CRT preserves the dyadic conditions and the designated congruences, and primes $a,b$ in the resulting progressions can place both shares in the middle third.

This control also works when one residual characteristic is 5. On the side whose **own** exponent is different from 5, take its designated retained prime $q\equiv4\bmod25$, compatible with $q\equiv-1\bmod 5$ and the earlier progressions. Replace its multiplicity one by $j\in\{1,2,3,4\}$. Its class generates $\mathbb Z_5^\times/(\mathbb Z_5^\times)^{rs}$ of order five since $q^4\equiv6\bmod25$. The four multiplicities allow four distinct classes for this side's normalized term, leaving its lowered level unchanged. The other normalized term ranges over all local fifth powers because $5\mid n$. Choose it to be $-1$ or the fourth root of unity $\eta\equiv7\bmod25$. Their complements $2,1-\eta$ have distinct fifth-power classes, as their fourth powers are $16,21\bmod25$. At least one is available among the four classes. Modulo 5 the two normalized terms are $4,2$ in either order, giving the same trace $-2$. All choices lift to any specified precision. These constructions give candidate forms and local power data; an integral equality would have to use the same coordinates at every prime.

The remaining global step is to force a mismatch for every candidate pair at their moving exact levels. One sufficient input would force a congruence with a reducible system through the Sturm bound of at least one candidate, as above. That bound grows with the level. The large-level construction supplies pairs sharing the displayed local values. Other pairs of odd valuation supports and $v_2(V)=3$ with a moving right base remain open here. The joint test uses two distinct left primes at least five. A left exponent 3 or 4 or repeated left exponents can still enter the single-characteristic corollary. The right exponent can be 3, 4, a repeated exponent, or any other $u\ge3$ under the stated valuation hypotheses.

The modular comparison and dimension arguments are written proofs. PARI/GP 2.15.4 computes over the complete rational newspaces with flag zero. Six Lean lemmas verify the determinant divisibilities, finite residue tests and numerical inequalities used above. [PARI modular forms manual](https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.15.4/tutorial-mf.pdf) · [PARI checker](../scripts/verify_whole_frey_spaces.gp) · [Lean certificates](../lean/ThreePowers.lean)
