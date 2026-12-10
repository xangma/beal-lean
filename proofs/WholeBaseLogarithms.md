# An exponent estimate at a whole base

Let $A^r+B^s=C^u=H$ be positive and primitive with nonunit bases. Take the least reduced label (four or an odd prime) on each term. Write $D=\operatorname{sf}(A^rB^sC^u)$ and $N=\max(A,B,C)$. The following estimates apply at every height and to any reduced presentation. They give an absolute multiple of a **residue order** at an admissible largest base. The issue at fixed $D$ is whether one of the three bases supplies a sufficiently inexpensive order.

## The exact test on a divisor

Designate $W^k$, with companion bases $U,V$ and labels $i,j$. At a summand the unsquared difference of the height and other summand is exactly $W^k$. In every placement put $\alpha=U^2,\ \beta=V^2,\ \Lambda=\alpha^i-\beta^j$. For every prime $l\mid W$,
$$
 v_l(\Lambda)=k v_l(W)+[l=2].
$$
Indeed one of the factors $U^i\pm V^j$ is $\pm W^k$. Modulo $W^k$ the other is a signed double of a unit. At 2 the even term is divisible by eight, giving exact depth one in that other factor. Equality of the two positive companion powers would contradict primitivity. In particular $\nu_W(\Lambda)=k$ except when $W=2$, when it is $k+1$. Here $\nu_m$ is the largest integer depth for a composite modulus.

For $1<m\mid W$ set
$$
 m_1=m,\qquad m_2=\operatorname{rad}(m).
$$
When $m$ is even take the lcm of **each** with 4. For an ordered pair of units define
$$
 g=\operatorname{lcm}\big(\operatorname{ord}_{m_1}(\alpha),
                              \operatorname{ord}_{m_2}(\beta)\big).
$$
Bugeaud's H1–H2 hold for this ordering exactly when $(g,m)=1$, and then $g$ is the least possible parameter. H1 requires full depth for the first unit and only depth one for the second at each prime. H2 requires depth two for both at 2. Squaring gives that dyadic depth automatically, while the order at another prime of an even modulus can still be even. The test can be repeated with the units exchanged. The coefficient hypothesis of Theorem 2 is $\gcd(m,i,j)=1$. In particular different reduced labels satisfy it, even if one divides $m$. The author's observation after the theorem that a coefficient 1 suffices specifies the collective coprimality convention. The two units are multiplicatively independent by the disjoint nonempty supports of $U,V$. [Bugeaud, §2, H1–H2 and Theorems 2–3](https://doi.org/10.1023/A:1015825809661)

**Admissible-divisor bound.** Write $z=\log N/\log m$, $d_m=\nu_m(W)$. In any ordering passing the preceding tests,
$$
 k\,d_m\ \le\ 90000\,g z^2(1+\log z)^2. \tag{1}
$$
At $m=W=N\ge64$ this sharpens to $k\le3430.4g$. If signed, unsquared roots realize the difference and meet the same order test, one has $k\le857.6g$ there. In particular, a computable upper bound in $D$ for the minimum of $g z^2(1+\log z)^2/d_m$ over the eligible choices would bound one actual exponent. Since $d_m\log m\le\log W\le\log N$, one has $d_m\le z$. Bounded cost in the simplified (1) is thus equivalent to bounding both $g$ and $z$ in at least one common choice. A divisor with $\log m\ge\theta\log N$ and $g\le J$, for fixed $0<\theta\le1,J\ge1$, already suffices with $90000 J\theta^{-2}(1+\log(1/\theta))^2$. No term, parity or individual base prime is prescribed by this conditional assertion.

**Proof.** Put $h_1=\max(\log m,\log|\alpha|)$, $h_2=\max(\log m,\log|\beta|)$ and $b'=i/h_2+j/h_1$. The exact lower member and the independent-unit upper estimate with $\mu=4$ are
$$
 k d_m\le \min_{l\mid m}\left\lfloor\frac{k v_l(W)+[l=2]}{v_l(m)}\right\rfloor
 =\nu_m(\Lambda)
 \le 53.6\,g\frac{h_1h_2}{(\log m)^2}
 \max\left(4,\frac{\log(b'\log m)+0.64}{\log m}\right)^2. \tag{2}
$$
The first inequality retains the gain from repeated prime powers in $W$. At fixed $m$ the exact floor can be used instead. Hu–Le's single-solution theorem gives $\max(i,j,k)<6500(\log N)^3$, hence $b'\log m\le i+j<13000(\log N)^3$. For $t=\log m\ge\log2$, the last logarithmic ratio is at most
$$
 \frac{\log13000+0.64+3\log z}{t}+\frac{3\log t}{t}
 \le20(1+\log z),
$$
using $\log2>2/3,\ \log13000<10,\ \log t/t\le1/e$. Using $h_1,h_2\le2z\log m$ gives the constant $53.6\cdot4\cdot20^2<90000$. For $m=N\ge64$, $t\ge4$ and $4t-3\log t>\log13000+0.64$ (check $t=4$ and differentiate). The maximum in (2) is then four. With signed unsquared roots both height ratios equal one. For two odd companion labels one can orient a signed difference in every placement. At an even $m$ the two signed roots then agree modulo 4, so a simultaneous sign change puts both in $1+4\mathbb Z$. The rest of H1 still has to be tested for that sign choice. For $N<64$ Hu–Le already gives an absolute cutoff. [Hu–Le, Theorem 2.1](https://arxiv.org/pdf/1702.03424#page=2)

If $\gcd(m,i,j)>1$, the two reduced labels coincide. Let $l$ be their unique prime factor, split $m$ into its $l$-part and prime-to-$l$ part, and use the larger factor $m'\ge\sqrt m$. Any order passing H1–H2 on $m$ still works on $m'$. The prime-to-$l$ block uses Theorem 2; the prime power uses Theorem 3, with $67$ in place of $53.6$ and no coefficient restriction. Thus (1) holds with $110000$, $z'=\log N/\log m'\le2z$ and $d_{m'}\ge d_m$. The same prime-power estimate applies directly at any prime modulus ($g=l-1$ at odd $l$, $g=1$ at 2 for the squared roots). These choices need not have large $\log m$ or bounded $g$. A term already labelled 3 or 4 of course gives one bounded label immediately.

## What the congruence fixes

With $h=\gcd(i,j)$ choose integers $a,b$ with $(j/h)a+(i/h)b=1$. The unimodular change
$$
 Z=\alpha^{i/h}\beta^{-j/h},\qquad S=\alpha^a\beta^b
$$
gives $Z^h=1\bmod W^k$. When the labels are distinct, $h=1$. Modulo both $m_1,m_2$ one has $\alpha=S^j,\ \beta=S^i$. These moduli divide $W^k$ even when $2\parallel m$. With $t_\nu=\operatorname{ord}_{m_\nu}(S)$ the exact order in (2) is therefore
$$
 g=\operatorname{lcm}\left(t_1/\gcd(t_1,j),\ t_2/\gcd(t_2,i)\right). \tag{3}
$$
At a squarefree odd $m$ this is $t_1=t_2$, by $(i,j)=1$. The equality fixes one relation in this cyclic subgroup. It leaves the order of its generator to be determined at the actual primes. For shared labels the general relation only bounds the order of $Z$ by $h$. [Earlier companion-root generator](BaseDivisorOrders.md#the-order-supplied-by-the-companion-roots)

Changing generators to the relation incurs an explicit height cost. The rational logarithmic height of $Z$ for squared roots equals $2\log\max(U^i,V^j)/h$, by coprimality. The maximum is at least $H/2$. With distinct labels, using this near-one unit as a single logarithm incorporates the heights of the whole terms. In fact $W^k$ divides the difference of its coprime numerator and denominator, so its height is already at least $k\log W$. In Bugeaud's dependent-unit bound for $Z-1$, $g=1$ works, but the height product divided by $(\log m)^2$ is at least $k\log W/\log m\ge k d_m$. The right side therefore already pays for the desired depth at every divisor. More generally a unimodular change preserves the subgroup modulo $\operatorname{rad}(m)$. For two independent monomials of index $J$ in the original units, the original subgroup exponent there divides $Jg$ if both images are killed by $g$. The new logarithmic heights have product at least $J\log|\alpha|\log|\beta|/2$. Indeed, for the row $(a,b)$, disjoint supports give height at least $\max(|a|\log|\alpha|,|b|\log|\beta|)$, then use the two terms of the determinant. Thus passing to powers to remove an order factor also changes the inputs to (2). For odd labels, writing $U=d_U u^2,\ V=d_V v^2$ with $d_Ud_V\mid D$ leaves the coefficients $d_U^i,d_V^j$ in the unsquared difference. Dropping them would change the congruence. Even a fixed coefficient such as 2 has unbounded residue order as the modulus varies, as the last control shows. [Formal order and determinant identities](../lean/WholeBaseLogarithms.lean)

## An exact fixed-squarefree-part control

There are primitive positive sums with $D=2$, one arbitrarily large genuine prime exponent and **no admissible whole base in any rotation**, even if every prime-power factor of each modulus is thinned to its radical. The two missing global labels can independently be arbitrarily large primes locally at the very places certifying this failure.

Fix any distinct primes $r,p,s>113$. For positive odd coprime $m,n$ put $t=2^{p-2}$ and
$$
 A=|m^{2p}-t n^{2p}|,\qquad B=2(mn)^2,\qquad C=m^{2p}+t n^{2p}.
$$
Then $A^2+B^p=C^2$, the terms are pairwise coprime and $D=2$. The even term has exact dyadic depth $p$. We choose the parameters so that $A^2,C^2$ are respectively $r$-th and $s$-th powers over $\mathbb Q_l$ for every $l\in\{2,3,5,7,41,73,113\}$. Their maximal global exponents will both be two.

Assign the prime pairs $(l,q)=(7,113),(5,41),(3,73)$ to the bases $A,B,C$, respectively. In each pair $l\mid q-1$. Make both primes divide their owner and make a companion unit have order divisible by $l$ modulo $q$. Then no integer coprime to the owner's radical kills both companion units there. Squaring or changing signs preserves that odd order factor, as does replacing a companion by its local $r$-th or $s$-th root at $q$ (the exponents are coprime to $q(q-1)$). This excludes every unimodular change too.

Here are the simultaneous choices. For owner $A$ or $C$, prescribe a unit $n$ and solve $(m/n)^{2p}\equiv t$ or $-t$ at its two primes. The square condition is $(2/l)=1$ at 7 and $(-2/l)=1$ at 3. Both signs work at their respective $q\equiv1\bmod8$. Raising to $p$ permutes units there. The derivative in $m$ is a unit. Lift to exact depth $r$ of $A$, respectively $s$ of $C$, at both assigned primes. This is possible by following the simple root through that depth and selecting a lift that fails at the next. At $q$ simultaneous scaling $m,n\mapsto v m,v n$ scales $B$ by $v^4$ and preserves those depths. Since $l$ is odd, $v$ can be chosen so that $B\bmod q$ has order divisible by $l$. For owner $B$, prescribe $m$ of depth one and $n$ a unit at 5 and 41. At 41 the residue $C=t n^{2p}$ can have order divisible by 5, since $5\nmid 2p$. These local choices prove the claimed power memberships. On units raising to $r$ or $s$ is bijective at each of the specified primes, and the two nonunit depths are multiples of the requested exponents. At 2 both odd terms are units and odd powering is bijective.

Finally at 17 give $A$ depth one, and at 89 give $C$ depth one, by the same simple-root argument (both primes are $1\bmod8$). Choose $n$ first by CRT, then choose $m$ in its prescribed classes, coprime to $n$ by avoiding its additional prime divisors. Arbitrarily large positive $m$ are available, so $A,B,C>1$. The depths at 17 and 89 certify that the two odd terms have maximal exponents two. These exact sums retain the square classes, signed addition and the three independently requested powers at the indicated completions.

Conversely, at the same seven places $A,C$ themselves have respective $r$-th and $s$-th roots. Approximate these roots to any prescribed finite precisions by positive integers $a,c$, coprime to each other and to $B$, using CRT as above. Choose enough precision to retain depth one of the new roots at the respective assigned pairs. Then $a^{2r},B^p,c^{2s}$ have squarefree product part 2 and **least reduced labels exactly $r,p,s$**. Their defect can be divisible by each tested prime to a depth exceeding that of the entire term located there. Their base radicals retain the same order obstructions, since raising to $r,s$ or squaring preserves the relevant odd order factor. Choosing $c$ sufficiently large makes $c^{2s}>a^{2r}+B^p$. There is no exact addition in this second control. The additional prime factors matter here. If the correctly signed defect were divisible by all three whole terms, their product would divide it, which for positive pairwise coprime nonunits forces equality by size.

The same construction works for $D=2f$ with any positive squarefree $f\equiv1$ modulo $2\cdot3\cdot5\cdot7\cdot17\cdot41\cdot73\cdot89\cdot113$. Take $t=(2f)^p/4$, $B=2f(mn)^2$ and require $(m,fn)=1$. The product identity holds with these substitutions. The new $t$ has the same residues at the prescribed primes, so the simple-root lifts, unit scalings and depth-one certificates all apply. For $f>1$ the exact sum has odd depth at each prime of $f$ and depth two at 17, so its collective multiplicity gcd outside six is one. To obtain infinitely many such $f$, take an infinite set of primes in one unit class modulo the displayed modulus. Multiplying distinct primes from that class in blocks of its order gives the required squarefree products.

## The cost of restricting the modulus

The same identity with $m=n=1$ gives the simple control $(2^h-1)^2+2^p=(2^h+1)^2$, $h=p-2,\ p\ge7$ prime. It exhibits a different failure. Over **all** divisors of the three bases, the best direct upper estimate (2), divided by the multiplicity gain, has unbounded cost as $p\to\infty$. This concerns the estimate evaluated on these roots. The two odd terms have maximal exponent two. If $2^h\pm1=x^j$ with odd $j>1$, factoring $x^j\mp1$ gives an odd cofactor greater than one dividing $2^h$. The minus value is 7 modulo 8. For the plus value to be a square, $(x-1)(x+1)=2^h$ forces $h=3$.

Indeed for an odd base $W=2^h\pm1$, both original companion bases are congruent to $\pm2\bmod W$, and one has logarithmic height comparable to $\log W$. Thus for any $M\mid W,\ M>1$, signed or squared units meeting the order test satisfy $M\le4^g+1$, regardless of their order in H1. Write $\tau=\min_{l\mid M}v_l(W)/v_l(M)$, even granting the full real multiplicity gain before flooring. The height product divided by $\tau(\log M)^2$ is at least a fixed positive constant since $\tau\log M\le\log W$. Consequently bounded cost would require bounded $g$, hence bounded $M$. For every fixed such odd $M$ choose $l\mid M$ and $f=\operatorname{ord}_l(2)$. As $l\mid 2^{2h}-1$, LTE gives $v_l(W)\le v_l(2^f-1)+v_l(2h/f)=O_l(1+\log h)$. The same height product divided by $\tau(\log M)^2$ now grows at least as $h/(1+\log h)$. At the sole divisor 2 of the even base both companion logarithmic heights grow as $h$, and the extra dyadic depth is one. This proves the divergence, including optimization over divisors. In the preceding CRT construction, deleting a cross-order prime can likewise restore admissibility, but no logarithmic size or order bound follows just from deleting it.

For genuine three-power equalities it remains to prove a bound in $D$ for a usable order and height cost at **one** rotation, or to bound a label by an independent argument. The controls establish the limitation of using addition, square classes and these local powers alone. They leave the fixed-$D$ question open for three global powers, in particular for three distinct large odd labels.
