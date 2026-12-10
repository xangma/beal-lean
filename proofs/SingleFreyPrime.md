# One odd prime surviving level lowering

Write $A^r+B^p=H$ for a primitive positive equality, so the three terms are pairwise coprime. The first result classifies the possible rational comparison curves when precisely one odd prime $q$ survives in characteristic $p$. The second uses the equality itself when the exceptional prime satisfies $q>p$, outside the range of that comparison.

## The exact conductor for arbitrary right support

More generally take any primitive power sum $X+Y=H$, $V=XYH$, $e=v_2(V)\ge3$, and a prime $p\ge5$ with

$$
                T_p=\{\ell\text{ odd prime}:p\nmid v_\ell(V)\}=\{q\}.
$$

Use the explicit cutoff $K(N)$ in [ThreePowers.md](ThreePowers.md#a-modular-restriction-on-prime-multiplicities). Take $N=8q$ for $e=3$. For $e\ge4$, take $N=q$ if $p\mid e-4$, and $N=2q$ otherwise. If $p>\max(5,K(N))$, the following list is necessary. Every entry occurs as a full-rational-2-torsion **comparison curve**.

| Actual dyadic valuation | Exact conductor $N$ | Possible $q$ |
|---|---|---|
| $e=3$ | $8q$ | $3,5,7$ |
| $e=4$ | $q$ | $17$ |
| $e>4,\ p\mid e-4$ | $q$ | none |
| $e>4,\ p\nmid e-4$ | $2q$ | primes $2^t-1$ or $2^t+1$, $t\ge5$ |

Indeed $K(N)\ge(1+\sqrt{q+1})^2>q$ in each row, by its $\operatorname{lcm}(4,N)$ term. The extracted coefficients are prime to $p$. Modularity, level lowering and Kraus's rationality and 2-torsion result give an elliptic curve $F/\mathbf Q$ of **exact** conductor $N$ with $F[p]\simeq E[p]$, for the normalized Frey curve $E$. At a removed multiplicative 2, good $F$ would have an integer trace in $[-2,2]$ congruent to $3$ or $-3\bmod p$, impossible for $p\ge7$. [Kraus, §§3–4, Theorem 4 and Appendix I](https://doi.org/10.4153/CJM-1997-056-2) · [Bennett–Siksek, Theorem 4](https://annals.math.princeton.edu/wp-content/uploads/annals-v191-n2-p02-s.pdf#page=6)

Order the three rational roots of $F$, scale their adjacent distances to coprime positive integers and include their sum. At an odd divisor of a normalized distance the $j$-invariant has negative valuation. Conversely $q$ has conductor exponent one and hence negative $j$-valuation. The distances have exactly the odd support $q$, and 2 divides exactly one of them. If 2 and $q$ divided the same distance the other two would both be 1, forcing the even distance to be 2. Consequently the distances are $1,2^t,q^m$ with $|2^t-q^m|=1$. For odd $m>1$, factoring $q^m\pm1$ gives an odd cofactor greater than one. For even $m$, $q^m+1\equiv2\bmod8$ cannot be a power of two greater than 2. If $q^m-1$ is a power of two, $q^{m/2}-1,q^{m/2}+1$ are powers of two differing by 2, hence 2 and 4. The only exception to $m=1$ is $3^2=2^3+1$.

For dyadic conductor exponents $3,0,1$, respectively, the possibilities for $t$ are $\{2,3\},\{4\},\{5,6,\ldots\}$. The twist calculation in Proposition 3.6 proves this for a curve with full rational 2-torsion and squarefree odd conductor, including the possible dyadic twists. The resulting curves are $y^2=x(x+1)(x+b)$, with $b=4,-4,8,-8$ at conductor $8q$, $b=-16$ at conductor 17 and $b=2^t,-2^t$ for the minus and plus primes at conductor $2q$. In the last row these curves split at 2 and have sign $\left(\frac{-1}{q}\right)$ at $q$. Their minimal discriminant valuations at $2,q$ are $2(t-4),2$. Thus the equality must also match both signs and must satisfy

$$
        \left(\frac{v_q(V)}p\right)=
        \left(\frac{(e-4)(t-4)}p\right).
$$

This follows by comparing the same Weil-pairing multiplier at 2 and $q$, where residual inertia is nontrivial. In particular all $q>5$ with $q\equiv5\bmod24$ are excluded above the threshold in every row. For $t\ge5$ the possible primes are $1$ or $7\bmod8$. The existence of the comparison curves supplies no primitive power sum. [Dieulefait–Soto, Propositions 3.1 and 3.6 and proof](https://arxiv.org/pdf/1811.05957#page=13) · [Multiplier comparison](JointMultiplicities.md) · [Freitas–Kraus, Theorem 13](https://arxiv.org/pdf/1607.01218#page=19)

## A restriction using the actual exponent, with no conductor threshold

**Theorem.** For every prime $p\ge5$ and every $h\in\mathbf F_p^\times$ there are infinitely many primes $q\equiv5\bmod24$, $q\equiv1\bmod p$, with the following property. Let $r\ge3,\ i\ge1,\ ir\equiv h\bmod p$. In every primitive positive equality

$$
              (q^ia^p)^r+B^p=2^nR^p,\qquad n\ge1,
              \tag{1}
$$

where $R$ is odd, $p\nmid R,\ F_p(R)=0$ and $R$ is a nonzero $p$-th power modulo $q$, one has

$$
  p\mid a,\quad p^2\mid n,\quad q\mid 2^{n/p}R-B,\quad
  F_p(\ell)=0\quad\text{for every prime }\ell\mid 2RB.                  \tag{2}
$$

Here $F_p(x)=(x^{p-1}-1)/p\bmod p$ on units at $p$, including rational units. It is additive on products and vanishes on $p$-th powers.

For $R=1$, this excludes **every height** if $2^{p-1}\not\equiv1\bmod p^2$. For every $p$, including the base-2 Wieferich primes, it excludes $p^2\nmid n$, $p\nmid a$, or $q^{p v_q(A)}\ge A$, where $A=q^ia^p$. Indeed $D=2^{n/p}R-B$ contains $q^{rv_q(A)}$, and $0<D^p<(D+B)^p-B^p=A^r$. This size test also holds for general $R$ in (1). In particular, for $C=2^b$ and any reduced right exponent $u$ prime to $p$, equality requires $p^2\mid b$. The case $p\parallel b$ already passes the initial reduction modulo $q$.

For **every** $p$ there are right bases $C=2^b L^p$ excluded for every $b\ge1$ and every right exponent $u\ge3$, with unbounded odd support and even with $L$ squarefree. Take any odd $L$ prime to $pq$ with $F_p(L)=0$ and $L$ a $p$-th power modulo $q$. Require some prime $\ell\mid L$ with $F_p(\ell)\ne0$. Then $R=L^u$ meets the hypotheses but violates (2). For example, take a product of two primes respectively $1+p,1-p\bmod p^2$, both $1\bmod q$, and any number of further primes $1\bmod p^2q$. Dirichlet supplies all of these. This family has $T_p=\{q\}$ and allows $r,p,u$ to vary, including $r=4$ or $u=4$. The bound $q>p$ puts it outside Kraus's rationality range at all three candidate levels.

### A finite test on $q$

Set $J=\{F_p(1-x^p):0\le x<p,\ x\ne1\}$. It contains zero and has at most $p-1$ elements. Keep the primes $q\equiv1\bmod p$ satisfying all applicable conditions below.

1. $2^{(q-1)/p}\not\equiv1\bmod q$.
2. $\beta=hF_p(q)\notin J$.
3. When $F_p(2)\ne0$, put $k_0=-\beta/F_p(2)\bmod p$. For every nontrivial $p$-th root of unity $\xi\bmod q$, $p\,2^{k_0}(1-\xi)$ is a non-$p$-th power modulo $q$.

Each test uses modular exponentiation. Every prime passing them gives (2). The extra progression modulo 24 separates the infinitude assertion from the old $1\bmod12$ exclusion.

**Proof of (2).** Reducing (1) at its actual divisor $q$ and using condition 1 gives $p\mid n$. Write $k=n/p,\ z=2^kR$. If $p\nmid a$, the unit $1-(B/z)^p=q^{ir}(a^r/z)^p$ has Fermat quotient $\beta$. Its left side has quotient in $J$, since the residue of $B/z\bmod p$ determines its $p$-th power modulo $p^2$ and cannot equal 1. Hence $p\mid a$, $p\nmid Bz$, and $p\mid D=z-B$. Factor

$$
 D\Phi=q^{ir}a^{rp},\qquad \Phi=\sum_{j=0}^{p-1} z^{p-1-j}B^j.
$$

The two factors are coprime away from $p$ because $\gcd(z,B)=1$ and $\Phi\equiv pz^{p-1}\bmod D$. The odd-prime lifting-the-exponent identity gives $v_p(\Phi)=1$, hence $v_p(D)=rpv_p(a)-1\ge3$. Thus $\Phi/p\equiv z^{p-1}\bmod p^2$, by reducing the sum modulo $p^3$.

If $q\mid\Phi$, prime valuations give $pD=X^{rp}$ and $\Phi/p=q^{ir}Y^{rp}$ with $X,Y$ positive integers. Taking the Fermat quotient of the last congruence for $\Phi/p$ gives $\beta=-kF_p(2)-F_p(R)=-kF_p(2)$. Since $\beta\ne0$, this forces $F_p(2)\ne0$ and $k\equiv k_0\bmod p$. But at $q$, $B/z=\xi$ is a nontrivial $p$-th root of unity and $pD=p\,2^kR(1-\xi)$ is a $p$-th power. Removing the $p$-th-power factors gives a contradiction to condition 3.

We therefore have $q\mid D$ and $\Phi/p=Y^{rp}$. Modulo $q$ this gives $Y^{rp}=z^{p-1}$, so $z$ is a $p$-th power there. Condition 1 and the hypothesis on $R$ give $p\mid k$. For even $r$ there is an additional exclusion. Now $8\mid z$ and $\Phi\equiv B^{p-1}\equiv1\bmod8$. The odd square $Y^{rp}$ is also $1\bmod8$, so $p\equiv1\bmod8$ is necessary. In particular $r=4$ is ruled out at all heights for every $p\not\equiv1\bmod8$ in the theorem.

In $K=\mathbf Q(\zeta_p)$, the ideal of $z-\zeta_p B$ is $(1-\zeta_p)\mathfrak a^p$. In fact the factors $z-\zeta_p^jB,\ 0\le j<p$, are pairwise coprime away from $p$. Their product is $q^{ir}a^{rp}$, and only the factor $j=0$ is divisible by primes over $q$. At $1-\zeta_p$ the valuation is one since $p\mid D,\ p\nmid B$. The pair $(z,-B)$ is coprime and $z>B>0$, so it is nontrivial in the sense of Gras–Quême. Their Corollary 2.15(ii) in the special case gives $p^2\mid \ell^{\operatorname{ord}_p(\ell)}-1$ for each prime $\ell\mid zB$, proving (2). This step needs only the ideal identity. Their Corollary 2.16(iii) gives no further restriction at a divisor of $z-B$ in this special case, in particular at $q$. [Gras–Quême, Corollaries 2.15–2.16](https://www.numdam.org/item/10.5802/pmb.a-146.pdf#page=10)

**The diagonal and unramified exceptions.** On the pure dyadic right side, $p\mid ir$ already gives a sum of two odd $p$-th powers. Its odd cofactor after division by the sum of their bases exceeds one when the bases are not both 1. If $p\mid n$ and either $q=p$ or $q\not\equiv1\bmod p$, no nontrivial cyclotomic factor can have a prime over $q$ away from $p$, by the order of $B/z\bmod q$. The same ideal identity holds with dyadic right side, with the factor $1-\zeta_p$ to exponent 1 when $p\mid D$ and 0 otherwise. Corollary 2.15(i),(ii) at $2\mid z,\ p\nmid z$ requires $F_p(2)=0$. In particular $q=p$ is impossible at every $n$ if $F_p(2)\ne0$. Reducing (1) with $R=1$ modulo $p^2$ already forces $p\mid n$.

### Arbitrary odd factors on the right

Drop both local hypotheses on $R$ in (1). For $q$ in the finite test, write $g=2^{(q-1)/p}\bmod q$. Define $L_q(x)\in\mathbf F_p$ for a unit at $q$ by $g^{L_q(x)}=x^{(q-1)/p}\bmod q$. In particular $L_q(2)=1$. If $p\mid R$, primitivity and reduction modulo $p^2$ give $q^{ir}\equiv-(B/a^r)^p$, which contradicts $\beta\ne0$. Thus every solution has $p\nmid R$. The arguments giving $p\mid n$, $p\mid a$ and $v_p(D)=rpv_p(a)-1$ still apply. Thus $p\nmid A$ alone excludes an equality for these $q$, even with completely unrestricted odd factors in $R$.

* If $F_p(2)\ne0$, every equality requires
  $$
     L_q(R)-\frac{F_p(R)}{F_p(2)}
       \ \in\ \{-k_0-L_q(p(1-\xi)):\ \xi^p=1,\ \xi\ne1\bmod q\}.
       \tag{3}
  $$
  The set misses zero by condition 3. Indeed $q\mid D$ would give the special cyclotomic ideal identity and contradict Gras–Quême at $2\mid z$. Hence $q\mid\Phi$. Its quotient forces $k=k_0-F_p(R)/F_p(2)\bmod p$, and $pD=X^{rp}$ gives $L_q(p(1-\xi))+k+L_q(R)=0$ at the actual root $\xi=B/z\bmod q$. This proves (3) for every odd $R$.
* If $F_p(2)=0$, the alternatives are disjoint. When $q\mid\Phi$, necessarily $F_p(R)=-\beta$. When $q\mid D$, every prime divisor of $RB$ has Fermat quotient zero and $n/p\equiv-L_q(R)\bmod p$. The latter follows by reducing $\Phi/p=Y^{rp}$ modulo $q$. In particular a single prime $\ell\mid R$ with $F_p(\ell)\ne0$ forces the **exact** nonzero digit $F_p(R)=-\beta$, however many other primes divide $R$.

These tests apply when $q$ divides $A$ and $T_p=\{q\}$, with even right term and arbitrary odd right support. In that setting the odd part of $H$ is automatically $R^p$, and $p\nmid r$ permits $A=q^ia^p$. For $p\mid r$, a prime in $A$ cannot be retained.

**Quantifiers for prescribed support.** For any $p\ge5$ with $F_p(2)\ne0$, any $h\ne0\bmod p$ and **any finite set $S$ of odd primes**, there are infinitely many $q\equiv5\bmod24$, $q\equiv1\bmod p$ outside $S$ for which (1) is impossible for *every* $R$ supported on $S$, every $n\ge1$, and every $i,r$ as in the theorem. For an even right base, this covers every $C^u$ with odd right prime support in $S$ and $p\mid u v_\ell(C)$ for all odd $\ell$. The primes $q$ may depend on $S,p,h$. For any $p$, even a Wieferich prime, and any **fixed** odd $R$ with some prime $\ell\mid 2R$ having $F_p(\ell)\ne0$, infinitely many such $q$ exclude (1) for every $n$ and every admissible $i,r$. If $p\mid R$ the preceding direct exclusion suffices.

### Infinitely many primes pass the test for each $p,h$

Fix $\beta\notin J$ and write $\zeta=\zeta_p,\ t=-\beta/h\ne0$. In $K^\times/K^{\times p}$ let $W$ be generated by $[\zeta],[2]$ and $[v_j]$, where $v_j=p(1-\zeta^j)$, $1\le j<p$. The class of $\zeta$ is nonzero because $K$ does not contain $\mu_{p^2}$. The valuations above 2 show that $[2]$ is independent of the other classes.

At least one of $[v_1],[v_2]$ lies outside the span of $[\zeta]$. Otherwise their ratio $1+\zeta$ would lie in that span, as would the real unit $w=\zeta^{-1/2}(1+\zeta)$, where $1/2$ denotes the inverse of 2 modulo $p$. Conjugation fixes $w$ and negates $[\zeta]$, forcing $[w]=0$. A $p$-th root $\gamma$ of $w$ in $K$ can be chosen real by multiplying by a $p$-th root of unity. It is an integral unit since $1+\zeta$ has norm 1. At every real embedding $0<|\sigma\gamma|\le2^{1/p}<\sqrt2$, so $|\sigma(\gamma^2-1)|<1$. The integer norm forces $\gamma=\pm1$, impossible since $|1+\exp(2\pi i/p)|>1$.

Choose an $\mathbf F_p$-linear functional $\lambda$ on the span of $[\zeta],[v_j]$ taking value $t$ at $[\zeta]$ and zero at one independent $[v_j]$. Among its $p-1$ values on the $[v_j]$, a nonzero value $b_0$ is missing. Extend to $W$ by $\lambda([2])=-b_0/k_0$ if $F_p(2)\ne0$, and by any nonzero value otherwise. Then the character at $2$ is nontrivial, and whenever condition 3 applies the character at every $2^{k_0}v_j$ is nontrivial as well.

The subspace $W$ is Galois-stable, so $M=K(W^{1/p})$ is Galois over $\mathbf Q$. Kummer duality realizes $\lambda$, identifying $1\in\mathbf F_p$ with $\zeta$, in $\operatorname{Gal}(M/K)$. Its action on $\zeta_{p^2}$ has exponent $1+pt\bmod p^2$. Moreover $K\cap\mathbf Q(\mu_{24})=\mathbf Q$ and $[K(\mu_{24}):K]=8$ is coprime to $[M:K]$. Extend this element to act by exponent 5 on $\mu_{24}$. Chebotarev gives infinitely many rational primes with a prime above them having this Frobenius. They have degree one in $K$, $q\equiv5\bmod24$ and $hF_p(q)=-ht=\beta$. Reduction of the Kummer characters gives precisely conditions 1 and 3, with the reductions of all $\zeta^j$ exhausting the nontrivial roots. [Milne, Fields and Galois Theory, Kummer theory](https://www.jmilne.org/math/CourseNotes/FT461.pdf#page=73) · [Milne, Algebraic Number Theory, the Chebotarev density theorem](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

For prescribed $S$ in the non-Wieferich case, adjoin the classes $[\ell]$, $\ell\in S\setminus\{p\}$, to $W$. They are linearly independent modulo $W$ by the valuation at a prime of $K$ above each $\ell$. Extend $\lambda$ by $\lambda([\ell])=\lambda([2])F_p(\ell)/F_p(2)$. The enlarged subspace is still Galois-stable and the degree over $K$ is a power of $p$. Chebotarev again gives the same progression and tests. At these primes $L_q(\ell)=\lambda([\ell])/\lambda([2])$, so every $R$ supported on $S$ and prime to $p$ has zero on the left of (3). For a Wieferich $p$, $J$ misses at least two values because the distinct residues $x=0,-1$ both give zero since $F_p(2)=0$. For any fixed $R$ prime to $p$ with a divisor $\ell$ satisfying $F_p(\ell)\ne0$, choose an omitted $\beta\ne-F_p(R)$. The two factor alternatives then both fail.

## Checks and remaining scope

The [GP checker](../scripts/verify_single_frey_prime.gp) computes the seven exact conductors $24,40,56,24,17,62,514$, the minimal multiplicities and the multiplicative signs in the last row. It checks the moving-prime test for $(p,ir,q)=(5,7,1061),(7,11,701),(13,7,53),(1093,7,4373)$. At the Wieferich prime 1093 it also checks both local lifts past the first nonzero digit. For $p=5,\ ir=7,\ q=1061$, the right side of (3) is $\{1,2,4\}$. The left side is zero at both $R=3$ and $R=19$ even though neither of their individual characters vanishes. Thus every $R=3^j19^k$ is excluded. At $p=1093,\ ir=7,\ q=4373$, allowing $R=3^u$ with $u\ge1$ requires $u\equiv995\bmod1093$. At $p=5,\ ir=7$, primes 461 and 1061 give the same omitted digit and the same non-power condition on 2. Only 1061 passes the condition at every nontrivial fifth root. Thus $(1061a^5)^7+B^5=2^n$ is impossible at every height. The [five Lean lemmas](../lean/ThreePowers.lean) check cofactor reduction, the valuation identity, the omitted-value argument, the real conjugate inequality and the consecutive powers of 2. The number-field, modular and infinitude arguments are written proofs.

For a Wieferich $p$, subject to the additional condition on $p\bmod8$ for even $r$, the pure dyadic branch $p\mid a,\ p^2\mid n,\ q\mid D,\ \Phi/p=Y^{rp}$ remains. For odd $r$ the size condition and prescribed local precision at $p,q$ can hold together, even for comparable summands. To see this, fix $p,q,r,i$ as in the test. Locally start with $z=1,\ a=p$. At $q$, $X^p=1-q^{ir}p^{rp}$ has a root reducing to 1, by Hensel. At $p$ it has a root congruent to $1\bmod p^2$, since the error at 1 has valuation $rp$ and the derivative valuation one. Fix any desired precisions and enlarge them to at least $p^2,q^{ir+1}$ as moduli. CRT fixes a unit residue class for $B$ approximating those roots. Choose $m$ increasing through multiples of the order of 2 modulo the product of the moduli, so $n=p^2m,\ z=2^{pm}\equiv1$ at both precisions. Put $a=pc$ with $c$ prime and congruent to 1 at both precisions. The prime number theorem for fixed arithmetic progressions supplies primes $c,B$ making each of $(q^ip^pc^p)^r,B^p$ strictly between $2^n/3$ and $5\cdot2^n/12$ for all sufficiently large such $m$. Indeed each permitted interval for $c$ or $B$ has a fixed endpoint ratio greater than one. Their orders of growth differ since $r>1$, so these bases are coprime. Then $F_p(B)=0,\ q\mid D,\ A>q^{pi}$, and the local power congruences hold to the requested precision. Their sum is strictly below $2^n$. The exact global cofactor identity remains to be enforced at a solution. [Davenport, the prime number theorem for arithmetic progressions](https://link.springer.com/book/9780387950976)

The dependence on $ir\bmod p$ in the omitted-digit test is intrinsic. The $p$ values in $U=\{x^p\bmod p^2:0\le x<p\}$ give zero and exactly the units of Fermat quotient zero. If $J$ contained only zero, $1-t$ would belong to $U$ for all $t\in U$, including $t=1$. Since $-U=U$, this would make $U$ closed under addition of 1 in $\mathbf Z/p^2$, contradicting $|U|=p$. Thus $J$ contains a nonzero value, and every fixed $q$ misses the test for at least one nonzero $ir\bmod p$.

General singleton support below the threshold, $q$ outside the test for the actual $ir$, and configurations with several retained odd primes remain outside this exclusion. The three independent Beal exponents remain unbounded by these results.
