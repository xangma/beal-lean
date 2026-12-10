# A moving prime in the even base

Write a primitive equality in signed form

$$a^r+b^p+c^s=0,\qquad 5\le r<s,\qquad (rs,abc)=1,$$

with $r,s,p$ distinct odd primes greater than three, $b$ even and $abc\ne0$. Interchange the two outside terms to put the smaller exponent first. There is no restriction on the prime factors of $a,c$.

* If $|b|=2^k\ell^m$ with $\ell$ any odd prime, $k,m\ge1$ and $r\mid k,m$, then $p$ **and all three bases** are effectively bounded in terms of $r,s$ alone. The bound below also admits more prime factors.
* If $|b|$ is neither an $r$-th nor an $s$-th power, a solution above a computable $P(r,s)$ forces two extensions of the **same** number field, with Galois groups $(\mathbb Z/s)^{r-1}$ and $(\mathbb Z/r)^{s-1}$. The first is unramified away from $s$, the second away from $r$. This includes $m=1$. Both abstract extensions already exist over this field for every such $b$. The specific generators supplied by an equality carry the remaining information.
* Independently of the factorization of $b$, the last section gives effective finiteness on polynomial families of outside bases and an outright exclusion on a balanced family. None of these arguments uses modularity.

## A height bound independent of the moving prime

Use absolute multiplicative heights and set

$$K=\mathbb Q(\zeta_r),\quad K_0=\mathbb Q(\zeta_{rs}),\quad
D_0=|\operatorname{disc}K_0|,\quad
A_{r,s}=r s^{2r},\quad E_{r,s}=r^2s^{3r}.$$

The pure-power-of-two proof uses a superelliptic height estimate over the $S$-integers. Simply adding $\ell$ gives the factor $Q_S=2\ell$ in that estimate, and the normalized coefficient can grow with $\ell$ as well. [Pure-power normalization](ModularityBridge.md) · [Bérczes et al., Theorem 2.1](https://arxiv.org/pdf/2310.09704#page=4)

We use the following special case of Levin's covering form of Runge's theorem. Let $N$ be a number field, $f_i=X-\alpha_i$ for $r$ distinct algebraic integers of $N$, and $x$ an $S$-integer of $N$, including the infinite places in $S$. Adjoin $\zeta_s$ and the $s$-th roots of all $f_i(x)$ to $N$. If the number of places above $S$ in that extension is strictly less than $s^{r-1}$, then

$$ H(x)< |\operatorname{disc}N(\zeta_s)|^{A_{r,s}}
  (2rs^3 B)^{E_{r,s}},\qquad
 B\le 1+\max_{i,\sigma:N\hookrightarrow\mathbb C}|\sigma\alpha_i|. $$

In particular the norms of the finite places in $S$ do not appear. The field in the discriminant is the coefficient field with $\zeta_s$ adjoined. [Aaron Levin, *Variations on a theme of Runge*, Theorem 4.3, (4.4)](https://www.numdam.org/article/JTNB_2008__20_2_385_0.pdf#page=16)

Suppose $|b|=B_0^r$ and take $t=B_0^p$, $\epsilon=\operatorname{sgn}(b)$. Put $\alpha_i=-\epsilon\zeta_r^i$, $\gamma_i=a-t\alpha_i$ for $i\in\mathbb F_r$. Their product is $-c^s$. Any prime dividing two factors divides $t(\alpha_i-\alpha_j)$, so lies over $b$ or $r$. The product is a unit there. Thus $(\gamma_i)=I_i^s$ for integral ideals $I_i$. The rational factor $\gamma_0=a+\epsilon t$ is a signed $s$-th power. Indeed it is coprime to the complementary rational factor, whose reduction modulo $\gamma_0$ is $r(-\epsilon t)^{r-1}$. Here $r\nmid c$ and $(a,t)=1$.

Let $V$ be the span of the classes of the $\gamma_i$ in $K^\times/K^{\times s}$, $g=(r-1)/2$, and use the eigenspaces of complex conjugation. The $g$ conjugate-pair sums span $V^+$ and sum to zero, since $[\gamma_0]=0$ and $[\prod\gamma_i]=0$. Hence $\dim V^+\le g-1$. The map $[z]\mapsto[I]$ for $(z)=I^s$ has kernel given by units modulo powers. For a unit $u$ of $K$, $u/\bar u$ is a root of unity by Kronecker's theorem. Its order divides $2r$, so its class modulo $s$-th powers vanishes. Consequently $V^-$ injects into $\mathrm{Cl}(K)[s]^-$.

The order of the minus part of the $s$-primary class group divides the relative class number $h^-$. Extension and norm identify the plus part with the $s$-primary class group of the real subfield, since both composites act as squaring there. Louboutin's bound gives

$$ h^-\le 2r (r/24)^{g/2}<r^{g/2}<s^{g/2}. $$

The strict inequality follows from $2r=4g+2<4^g<24^{g/2}$ for $g\ge2$. Thus $\dim V^-\le\lfloor(g-1)/2\rfloor$. This estimate applies to every outside pair. [Stéphane Louboutin, *Mean values of L-functions and relative class numbers of cyclotomic fields*, (14)](https://publi.math.unideb.hu/paper/1570/download/10_5486_PMD_2011_4882.pdf#page=10)

At $x=a/t$ the $r$ classes $[x-\alpha_i]=[\gamma_i]-[t]$ have rank at most $v=g+\lfloor(g-1)/2\rfloor$. Kummer theory over $K_0$ therefore bounds the degree of Levin's extension over $K$ by $(s-1)s^v$. The number of places of $K$ over infinity and the prime divisors of $b$ is

$$ M=g+\sum_{q\mid b}\frac{r-1}{\operatorname{ord}_r(q)}. $$

Since $r-1-v=\lfloor g/2\rfloor+1$, the sufficient condition is

$$ (s-1)M<s^{\lfloor g/2\rfloor+1}. \tag{1} $$

For two prime factors including 2 this always holds. For $r=5$ and $7$, the number of places over 2 is respectively 1 and 2, so $M\le7\le s$ and $M\le11\le s$ respectively. For $r\ge11$, $M\le5g$, $5g(s-1)<s^3$, and $\lfloor g/2\rfloor+1\ge3$. Coprimality gives $H(a/t)=\max(|a|,t)$, and the bound becomes

$$ \max(|a|,B_0^p)< C(r,s):= D_0^{A_{r,s}}(4rs^3)^{E_{r,s}}. \tag{2} $$

Thus $p<\log_2 C(r,s)$, $|b|<C(r,s)^{r/p}$ and $|c|<(2C(r,s)^r)^{1/s}$. For each fixed pair this gives a finite, computable search, including the smaller $p$. The proof of (2) also works for any positive integer middle exponent and either sign of the middle term, taking $\epsilon$ to be that sign.

There is also a version with unrestricted extra prime support. Write $B_0=UV$ with $(U,V)=1$, $U\ge2$. Impose (1) on the primes of $U$ alone. Use $x=a/U^p$ and roots $V^p\alpha_i$. The evaluated factors are $\gamma_i/U^p$, so the same rank bound applies. Now $B\le2V^p$ and

$$ U^p\le H(x)<C(r,s)V^{p E_{r,s}}. $$

In particular $U\ge 2V^{E_{r,s}}$ implies the same bound on $p$, however many primes divide $V$.

## The obstruction when the radical field varies

Keep $|b|=2^k\ell^m$. Write $|b|^p=W h^{rs}$ with $W,h>0$ and $0\le v_q(W)<rs$. Then $W\le |b|^{rs-1}$. Use an ordered pair $(R,S)=(r,s)$ or $(s,r)$ and write $a_R,a_S$ for the corresponding outside bases. Suppose $|b|$ is not an $R$-th power. Some $q\mid b$ has $R\nmid v_q(W)$ because $p\ne R$. This $q$ is unramified in $K_0$. Put $N=\mathbb Q(\zeta_R,W^{1/R})$, $L_0=N(\zeta_S)$. The valuation forces degree $R$ on adjoining $W^{1/R}$ over either $\mathbb Q(\zeta_R)$ or $K_0$. Thus $\mathrm{Gal}(N/\mathbb Q)$ is the full affine group on $\mathbb F_R$, acting on the roots $\alpha_i=-\epsilon W^{1/R}\zeta_R^i$.

Set $x=a_R/h^S$ and $\gamma_i=a_R-h^S\alpha_i$. Their product is $-a_S^S$, and the factor ideals are pairwise coprime since the root differences and $h$ have support only at $Rb$, away from $a_S$. The classes $[x-\alpha_i]=[\gamma_i]$ in $N^\times/N^{\times S}$ span a quotient of $\mathbb F_S^R/\langle(1,\ldots,1)\rangle$, by conjugacy and the product relation. This latter module is absolutely irreducible. Over an algebraic closure, translation of order $R$ has the $R-1$ distinct nontrivial eigenspaces on the quotient, and the multipliers permute these transitively. Thus the span has dimension **zero or $R-1$**. Base change to $L_0$ preserves it by the norm, since $[L_0:N]$ divides $S-1$.

In rank zero the field in the place count is $L_0$. At most $\tfrac52 R(R-1)(S-1)<S^{R-1}$ places lie above infinity, 2 and $\ell$. Indeed $5^{R-2}>\tfrac52 R(R-1)$ for $R\ge5$, by induction. Let $n=(r-1)(s-1)$. The relative discriminant of $L_0/K_0$ divides the discriminant ideal of $X^R-W$, so

$$ |\operatorname{disc}L_0|\le D_0^R(R^R W^{R-1})^n . $$

Apply (4.4) with $B\le2W$, $A=A_{R,S}$, $E=E_{R,S}$. Define $C_0=(D_0^R R^{Rn})^A(4RS^3)^E$ and $J=n(R-1)A+E$. Coprimality gives $H(x)\ge h^S$, so $|b|^p=W(h^S)^R\le C_0^R W^{1+RJ}$. In particular rank zero implies

$$ p\le P_{R,S}:=R\log_2 C_0+(rs-1)(1+RJ). \tag{3} $$

The same implication (3) holds for a base with $w$ distinct prime divisors whenever $(w+1/2)R(R-1)(S-1)<S^{R-1}$, by the same place count.

In full rank the archimedean places alone in Levin's extension number $[L_0:\mathbb Q]S^{R-1}/2$. That exceeds the admissible number even before counting the primes over $b$. The extension has group $(\mathbb Z/S)^{R-1}$ over $L_0$ and is unramified at every finite prime away from $S$. Indeed all factor valuations are divisible by $S$, and adjoining an $S$-th root of a unit away from $S$ is unramified.

If $|b|$ is neither an $r$-th nor an $s$-th power and $p>\max(P_{r,s},P_{s,r})$, both full-rank alternatives hold over the common field $F=\mathbb Q(\zeta_{rs},W^{1/(rs)})$. To pass from $L_0$ to $F$ one adjoins $W^{1/S}$. Choose $q\mid b$ with $S\nmid v_q(b)$, so $S\nmid v_q(W)$. The ramification index in $L_0$ divides $R$ there. Consequently $F/L_0$ is cyclic of degree $S$ and ramifies above $q$, whereas the factor extension is unramified there. Their intersection is $L_0$. Unramified extensions stay unramified under base change. The resulting two extensions over $F$ have coprime degrees.

The two abstract extensions exist for **every** $b$ in this nonsplit case, without an equality. In each orientation the real field $E_R=\mathbb Q(W^{1/R})$ has one real place, $(R-1)/2$ complex places and hence positive unit rank. Square a primitive generator of the free part of the unit group to obtain a norm-one unit $u_R$ with nonzero class modulo $S$-th powers. This class stays nonzero in $N$. Indeed $N$ is unramified at $S$ since $S\nmid RW$, so it contains no nontrivial $S$-th roots of unity. An $S$-th root in $N$ of an element of $E_R$ would then be fixed by $\mathrm{Gal}(N/E_R)$. The conjugates of $u_R$ therefore generate the entire dimension $R-1$ by the same representation argument. The degree and ramification arguments above preserve this rank over $F$ in both orientations.

Even the two norm products can be powers of nontrivial, pairwise coprime bases. Choose a positive multiple $j_R$ of $2rs|b|$ in each orientation and take the conjugates of

$$u_R(1+j_R W^{1/R})^S.$$

Their product is $d_R^S$, $d_R=1+j_R^R W$. Their ideals are pairwise coprime since differences of the conjugates of $1+j_R W^{1/R}$ are supported at $Rj_R W$, coprime to $d_R$. The Kummer classes are unchanged. Choose the second multiplier also divisible by the first $d_R$. Then the two $d_R$ are coprime to each other and to $rsb$. Assign the outside bases $a_S=-d_R$ so both products are exactly the prescribed $-a_S^S$. The multipliers can make both outside powers larger than $|b|^p$. These data pass the norm, ideal and extension tests while failing the sum. The missing condition is that each *individual* conjugate must equal $a_R-h^S\alpha_i$ with the same $a,c,h,W$ in the two orientations.

## An independent restriction from the two outside bases

Fix nonzero coprime $P,Q\in\mathbb Z[T]$ (coprime over $\mathbb Q[T]$), at least one nonconstant, and signs $\sigma,\tau$. Let $r,s\ge3$ be integers. There is an effective finite list of all $(t,b,p)$ with $t,b\in\mathbb Z$, $|b|\ge2$, $p\ge3$ and

$$ \sigma P(t)^r+\tau Q(t)^s=b^p. $$

There is no condition on the prime factors or valuations of $b$. To prove this, put $D=\max(r\deg P,s\deg Q)$, $f=\sigma P^r+\tau Q^s$. The polynomial abc inequality gives $D\le\deg P+\deg Q+\#\{\text{distinct roots of } f\}-1$. Indeed the Wronskian of the two summands is nonzero by coprimality. The product of the two summands and their sum, divided by its radical, divides the Wronskian. Expressing it using the two of smallest degree gives the inequality, also when a summand is constant. A zero sum would force both summands constant. Write $n$ for the number of distinct roots of $f$. Then $n-1\ge D-\deg P-\deg Q\ge D/3>0$.

The explicit Schinzel–Tijdeman bound gives $p$ from $f$ alone. For each remaining $p$, a root of multiplicity $e_i$ has multiplicity parameter $m_i=p/\gcd(p,e_i)$. The two exceptional patterns in the superelliptic height theorem are impossible. If at most one $m_i$ exceeds one, then $\deg f\ge p(n-1)+1>D$. If exactly two parameters are 2 and all others 1, then $p$ is even, $p\ge4$, and $\deg f\ge p(n-1)\ge4D/3>D$. Thus the theorem bounds $|t|$, and the equation bounds $|b|$. This argument includes exponents equal to three or four and repeated exponents. In particular a bounded nonzero affine relation $ua+vc=h$ between the outside bases, with $uvh\ne0$ and $|u|,|v|,|h|\le M$, gives $p\le P(r,s,M)$ effectively. Each of the finitely many lines admitting integer points has an integral linear parametrization with no common root, because $h\ne0$. [Bérczes, Bugeaud, Győry, Mello, Ostafe and Sha, Theorems 2.1 and 2.2](https://arxiv.org/pdf/2310.09704#page=4)

For an unconditional exclusion, take any even $t\ge2$, $a=t^s-1$, $c=t^r+1$ with the original outside primes $r<s$. These odd bases are coprime. A common prime would give $t$ order dividing $\gcd(s,2r)=1$ and then divide 2. The ratio $a^r/c^s$ tends to one for each pair. Write

$$ a^r+c^s=t^rG,\qquad G\equiv s\pmod t,\qquad G>1. $$

This follows by expanding $(1+t^r)^s-(1-t^s)^r$ modulo $t^{r+1}$, and $c^s>t^r$. A proposed equality with $s\nmid b$ implies $s\nmid t$, so $(G,t)=1$. Hence $t$ must itself be a $p$-th power, since $p\ne r$, and $G$ supplies a prime factor of $b$ outside $t$. This excludes every parameter $t$ with a valuation not divisible by $p$, for any support of $b$. In the two-prime case it excludes **every** $t$ having an odd prime divisor, even when $t$ is a $p$-th power.

This last exclusion reaches arbitrarily large least odd prime divisors of the sum, even after the $p$-th power condition on $t$ passes. To see this, fix any cutoff $L$, take any prime $r\ge5$, then a prime $s>2^r+2$ with $s\equiv1\pmod{r-1}$ by Dirichlet, and any prime $p>s$. Take $t=T^p$ with $T$ even and divisible by a chosen odd prime above $L$ outside $rs$. Impose $t\equiv2\pmod{rs}$ and $t\equiv1$ at each odd prime at most $L$ outside $rs$. These are compatible by CRT since powering by $p$ is bijective on units modulo $rs$, and one can take $T\equiv1$ at the other small primes. Modulo $r$ the outside bases and their power sum are respectively $1,3,4$. Modulo $s$ they are $1,2^r+1,2^r+2$. All are units. At the other protected odd primes the sum is $2^s$. Thus every odd divisor of the sum exceeds $L$, and the cofactor still forces a second such divisor. These are exclusions for varying outside pairs and candidate bases.

The rank-to-place inequality, the cofactor identity and its coprime-factor consequence are checked by `runge_rank_place_bound`, `balanced_power_cofactor` and `power_parameter_and_extra_prime` in [ThreePowers.lean](../lean/ThreePowers.lean). The Kummer, class-number, height and polynomial-finiteness arguments are written proofs. General outside bases need not lie in any fixed polynomial family. In the two-prime case (3) still permits the two full-rank extensions, and the effective bounds leave smaller exponents to decide for infinitely many outside pairs.
