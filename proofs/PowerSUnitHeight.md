# Power S-units and the height of the same equality

Let $A^r+B^s=C^u=H$ be positive and primitive, with each label independently $4$ or an odd prime. Put $R=\operatorname{rad}(ABC)$. The bases are pairwise coprime and exceed one. Two unit summands give $H=2$. One unit summand would give consecutive nonunit powers, whose only solution is $9-8=1$ and whose upper term has no label at least three. Thus $k=\omega(R)\ge3$, and $2\mid R$. [Mihăilescu's consecutive-power theorem](https://doi.org/10.1515/crll.2004.048)

**Place and regulator bounds.** For every signed ordering below and **every** choice of its root $x$, the minimal set $S$ of places in $K=\mathbb Q(x)$ has at least as many members as there are $K$-orbits on $\{0,\infty\}\cup\mu_n$. If $Q$ is the second-largest rational prime dividing $R$, its $S$-regulator satisfies

$$R_{K,S}\ \ge\ \frac{(\log2)^4}{20}\,(\log Q)\log R. \tag{1}$$

In the middle third with squarefree bases, the height that the power S-unit estimate bounds is already at most $\log R+(\log3)/n$. Thus the small-support alternative never applies and, as $Q$ grows, the regulator alone overtakes the height in **every** ordering. These are restrictions on this height argument. They use the actual equation and give no exclusion of a primitive equality.

## The height and the places

Write $(Z_1,Z_2,Z_3)=(A^r,B^s,-H)$. For a permutation $i,j,k'$ choose the original numerator label $n$, and put $U=-Z_i/Z_{k'}=x^n$ and $y=-Z_j/Z_{k'}$. Then $x^n+y=1$. Reduced fractions and the absolute logarithmic Weil height give

$$
\max\{h(x),h(y)/n\}
= \frac{\max\{h(U),h(y)\}}n
=\frac{\log H}{n}. \tag{2}
$$

This uses both ratios even when the denominator is a summand. Using $h(x)$ alone loses at most $\log2$ in $n h(x)$, since either the numerator or denominator has absolute value at least $H/2$. Every prime of $K$ above any $\ell\mid R$ sees a nonzero valuation in $U$ or $y$, and every other finite place sees two units. Thus $s_K=|S|=r_1+r_2+\sum_{\ell\mid R}g_K(\ell)$, where $g_K(\ell)$ counts prime ideals, including ramified ones just once. The arithmetic orbit count is

$$b(K,n)=2+\sum_{a\mid n}[K\cap\mathbb Q(\zeta_a):\mathbb Q].$$

Indeed the automorphisms of the compositum over $K$ act freely on the primitive $a$-th roots, through the subgroup fixing the intersection. The singleton orbits at zero and infinity contribute two.

## Why small support is impossible

Write $U=\epsilon a^n/D$, $\epsilon=\pm1$, with $a,D>1$ coprime and $D$ the absolute denominator term. The companion is $|D-\epsilon a^n|$ and exceeds one.

**Odd prime $n$.** If $D$ is not an $n$-th power, a denominator valuation prime to $n$ forces $n\mid e$ at any place above it, since $n v(x)=e v_\ell(U)$. Hence the root field has degree $n$, signature $(1,(n-1)/2)$ and trivial intersection with $\mathbb Q(\zeta_n)$. There are at least three finite places, so $s_K\ge5>b(K,n)=4$.

Otherwise write $U=(\epsilon a/b)^n$. The rational root has $s_K=1+k\ge4=b(K,n)$. Each other root generates $\mathbb Q(\zeta_n)$, with $b(K,n)=n+2$. Here the **third term** supplies a completely split prime. The homogeneous cyclotomic factor $\Phi_n(\epsilon a,b)$ of the difference has absolute value greater than $n$. For the minus sign use $(a^n+b^n)/(a+b)\ge\min(a,b)^{n-1}>n$. For the plus sign the cofactor is a sum of $n$ positive terms exceeding one. If $n\mid\epsilon a-b$, the odd-prime lifting formula gives cofactor valuation exactly one at $n$; otherwise the cofactor is a unit at $n$ by reduction modulo $n$. Any other prime $\ell$ of the cofactor is prime to $ab$ and gives $\epsilon a/b$ order $n$ modulo $\ell$, since a shared divisor with the linear factor must divide $n$. Thus $\ell$ splits into $n-1$ primes. The numerator and denominator each contribute a further prime. With $(n-1)/2$ complex places this gives $s_K\ge n+2$, also for $n=3$.

**Fourth powers.** Here $b(K,4)$ is five unless $i=\sqrt{-1}\in K$, when it is six.

- If $D$ is nonsquare, an odd valuation as above forces degree four. For $U>0$ there are two real embeddings and one complex pair. For $U<0$ there are two complex pairs. Neither field contains $i$. In the negative case, writing $T=|U|$, containment would give $K=\mathbb Q(i,\sqrt T)$ because $x^2=\pm i\sqrt T$. Taking the norm to $\mathbb Q(i)$ yields $N(x)^2=T$, impossible for a positive rational nonsquare in $\mathbb Q(i)$. Counting three finite places suffices.
- Suppose $D=b^2$, $U>0$, and $a^2/b$ is nonsquare. The real quadratic root fields have two archimedean places. The imaginary root field is $\mathbb Q(\sqrt{-b})$ with one, and does not contain $i$. If $k=3$, look at $b+a^2$. Any odd divisor $\ell$ splits in this field since $-b\equiv a^2\bmod\ell$ and $\ell\nmid2ab$. If there is none, the companion $|b-a^2|(b+a^2)$ is a power of two, since each of the three terms has exactly one prime divisor. Both factors are even with gcd two, so $|b-a^2|=2$. For $b=a^2+2$, the odd $a>1$ has $a^2+1\equiv2\bmod8$ and $a^2+1>2$. For $b=a^2-2$, $(a-1)(a+1)$ a power of two forces $(a,b)=(3,7)$. Even here 2 splits in $\mathbb Q(\sqrt{-7})$, and $D=49$ is ineligible as a reduced power. Thus $s_K\ge5$. For $k\ge4$ the count is immediate.
- For $U>0$ a rational fourth power, write $D=b^4$. An odd $\ell\mid a^2+b^2$ exists since $v_2(a^2+b^2)\le1$. It splits in $\mathbb Q(i)$. A prime of $a+b$ differs from $\ell$ since $\gcd(a+b,a^2+b^2)\mid2$. Both divide $|a^4-b^4|$ and are prime to $ab$. Hence $s_K\ge5$ for the rational roots and $s_K\ge6$ for the roots generating $\mathbb Q(i)$.
- For $D=b^2$ and $U<0$ all root fields contain $i$, since $x^2=\pm ia^2/b$. An odd prime dividing $a^4+b^2$ exists and splits in $\mathbb Q(i)$ by the same sum-of-two-coprime-squares argument. In degree four this gives at least four finite places and two complex places. Degree two occurs precisely when $b=2c^2$ for an integer $c\ge1$, by squaring a Gaussian rational with purely imaginary square. The positive odd factors $a^2-2ac+2c^2$ and $a^2+2ac+2c^2$ of $a^4+4c^4$ are both greater than one and coprime. A shared odd prime would divide $ac$ and then both $a,c$. They supply two different split primes in addition to primes over the numerator and denominator. Thus $s_K\ge6$ in both degrees.

This proves $s_K\ge b(K,n)\ge\tau(n)+2$ throughout, for either sign, with repetitions or additional powers in any base. Only the minimal fields for the actual roots are used.

## The cost of the moving primes

Győry's formula (5.11) gives $5R_{K,S}\ge\prod_{\mathfrak l\in S_f}\log N\mathfrak l$. In this normalization the exact regulator is the ordinary regulator times that product times the order of the subgroup of the ideal class group generated by $S_f$. Indeed, the valuation vectors of the $S$-units are the kernel of $\mathbb Z^{S_f}\to\mathrm{Cl}(K)$; adjoining lifts of a basis of that lattice to the ordinary units gives a block triangular regulator determinant. [Győry, Lemma 1 and (5.11)](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf)

At odd $\ell\mid R$ at least one factor contributes $\log\ell$ and each additional factor exceeds one. The sole possible loss at 2 comes from primes of norm two. For fourth roots there are at most four. For odd prime $n$ there is at most one. In the irreducible case $n\nmid v_2(U)$ forces total ramification. Otherwise scale $x$ by a rational power of 2 so its $n$-th power is a 2-adic unit. The monic polynomial then reduces to the separable $T^n-1$ over $\mathbb F_2$ with exactly one linear factor. The other cases are $\mathbb Q$ and $\mathbb Q(\zeta_n)$, the latter with residue degree $\operatorname{ord}_n(2)>1$. Thus the contribution of 2 is at least $(\log2)^4$ uniformly in the label.

Let $P>Q$ be the two largest primes of $R$. The product of the logarithms of the other odd primes is at least $k/4$. For $k=3$ it is one. For $k\ge4$ retain one factor at least $\log3>1$, taking the smallest, and each of the other $k-4$ factors is at least $\log5>5/4$. Bernoulli's inequality gives $(5/4)^{k-4}\ge k/4$. Since $\log R\le k\log P$, this proves (1).

For the balanced squarefree test every absolute term is at least $H/3$. If $a$ is the numerator base, even squarefreeness of that base alone gives $a\mid R$ and

$$\frac{\log H}{n}\le\log a+\frac{\log3}{n}\le\log R+\frac{\log3}{n}. \tag{3}$$

For example, $\log Q\ge40/(\log2)^4$ gives $R_{K,S}\ge2\log R>(\log H)/n$. This compares the quantities on the very same hypothetical equality, independently of $n$. In units of the target height the regulator costs $nR_{K,S}/\log R\ge n(\log2)^4\log Q/20$, before the prime-norm factor. Conversely for any fixed $T$, $Q\le T$ already puts two entire bases on primes at most $T$, since at most one prime of $R$ exceeds $T$. The existing two-support theorem bounds $H$ effectively in terms of $T$ with all labels free. Thus along any hypothetical sequence with $H\to\infty$, also $Q\to\infty$. This observation needs no existence assumption about such a sequence. [Effective bound for two specified supports](ExponentGap.md#using-the-primes-of-the-other-summands)

## Comparison with the height estimates

Le Fourn's statement of the joint power S-unit theorem uses the height in (2). Write $d=[K:\mathbb Q]$, $\log^*t=\max(1,\log t)$, and $P'$ for the $(\tau(n)+2)$-th largest place norm in $S$ (archimedean norm one). The general bound is given there in the form

$$C(d,s_K)\frac{P'}{\log^*P'}
 \left(1+\frac{\log^*R_{K,S}}{\log^*P'}\right)R_{K,S}.$$

The separate bound $2\log(2n)$ requires $s_K<\tau(n)+2$. Even counting the larger number of orbits over the root field cannot make that inequality strict. Both displayed factors involving $P'$ are at least one. With the degree and place prefactor set to one, the resulting expression already exceeds (3) in the stated large-$Q$ range. For bounded $d,s_K$ the finitely many positive prefactors have a positive minimum, so the same comparison holds for sufficiently large $Q$. When $d,s_K$ vary, the slides leave $C(d,s_K)$ symbolic. Conversion to $\log H$ costs a further factor $n$. The place count and regulator lower bound are independent of that prefactor. The quantitative comparison uses the coauthor's theorem statement. The final article's numerical constants remain unverified here. [Le Fourn, slides 13–14](https://ntrg.math.unideb.hu/SLF2022Talk.pdf#page=14) · [Győry–Le Fourn, Acta Arith. 214 (2024), 311–326](https://doi.org/10.4064/aa230530-24-8)

Independently, Győry's published Theorem 1 applied over $\mathbb Q$ to $U+y=1$ bounds $\log H$ directly by

$$
 (k+1)^5(16\mathrm e)^{4k+7}\,
 \frac{P_3}{\log^*P_3}
 \left(1+\frac{\log^*\log P}{\log^*P_3}\right)
 \prod_{\ell\mid R}\log\ell ,
$$

where $P_3$ is the third-largest prime of $R$. Here the ordinary unit rank is zero, the field parameter and coefficient height are one, and the $S$-regulator is exactly the final product. The proof of (1) over $\mathbb Q$ gives the same growing ratio to $\log R$. The published correction to Proposition 5 preserves the bounds. [Győry, Theorems 1–2](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=5) · [Corrigendum](https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs)

For the separate rational subgroup estimate (Theorem 2), use $\langle-1,A,B,C\rangle$. Its rank is three by primitivity, and $\Theta=\log A\log B\log C$. With $c_6=8\log^*(3)(16\mathrm e)^{14}$, the bound is $16c_6(k+1)(P_3/\log^*P_3)\Theta\max\{\log(c_6(k+1)P_3),\log^*\Theta\}$. Choosing the bases as generators retains all three of their heights. Formula (1) concerns the full $S$-unit regulator and makes no assertion about arbitrary optimized subgroup generators.

The result adds no finite-search family to the previous two-support bound or the balanced theorem with a fixed right support and a positive contribution from small outside primes. On the reciprocal-exponent complement the missing estimate is $\log H\le\log K_0+\tfrac32\log R$, with a single effective $K_0$. Combined with $R^{156}<H^{103}$ it would give $H<K_0^{104}$, leaving the unchecked part of that finite range. Across the exceptional signatures an independent effective slope below $105/71$ would suffice with its own finite verification. The support comparison proves neither estimate. [Balanced outside primes](BalancedOutsidePrimes.md) · [Reciprocal-exponent partition and exceptions](ReciprocalRadical.md#the-independent-height-estimate)

The field and height arguments are written proofs. Lean proves the finite-product estimate $1+m/4\le\prod_{j=1}^m f_j$ for $f_j\ge5/4$ used in (1). Running `gp -q -f verify_power_s_unit.gp` factors the root polynomials for twelve signed additive controls, counts the actual prime ideals and factors $T^n-1$ over all eighteen irreducible root factors. The controls test the exceptional splitting cases. [Lean lemma](../lean/ThreePowers.lean) · [PARI/GP replay](../scripts/verify_power_s_unit.gp)
