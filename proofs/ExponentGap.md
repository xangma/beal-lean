# Base sizes and a square-summand exclusion

Consider a positive primitive equality $A^r+B^s=C^u=H$ with all bases greater than one. The bases are pairwise coprime. Unless stated otherwise, the exponents are at least three. Reduced exponents are $4$ and the odd primes. Logarithms are natural.

## A range excluded for every reduced triple

Put $L=\min(A,B,C)$, $N=\max(A,B,C)$ and $U=6500(\log N)^3$. A primitive equality with reduced exponents requires

$$
U\log(N/L)\ \ge\ \log(L/2).
$$

This applies to repeated exponents, a fourth power in any position and nonsquarefree bases. For example, for every sufficiently large $X$, the interval $[X,X+X/(20000\log^2 X)]$ cannot contain all three bases. Its length tends to infinity. The prime factors of the bases can grow independently.

**Proof.** Hu and Le's Theorem 2.1 gives $\max(r,s,u)<U$. Suppose $\theta^U<L/2$ for $\theta=N/L$. A left exponent at least $u+1$ would give a summand at least $L^{u+1}>N^u$. If both left exponents are at most $u-1$, their sum is at most $2N^{u-1}<L^u$. Thus, after exchanging the summands, $r=u$ and $s\le u$. If $s=u$, Fermat's Last Theorem applies. Otherwise $C>A$ and $C^u-A^u\ge C^{u-1}$. For $s\le u-2$ we have $B^s\le N^{u-2}<L^{u-1}$, a contradiction. The adjacent reduced pairs $(s,u)$ are $(3,4)$ and $(4,5)$. Here $\log\theta<\log N/U=1/(6500\log^2 N)$ implies $\theta^4<3$. Consequently $B^{u-1}<uA^{u-1}\le (A+1)^u-A^u$, again impossible. The claimed interval follows since $U\log(N/L)\le(6500/20000+o(1))\log X$. [Hu–Le, Theorem 2.1](https://arxiv.org/pdf/1702.03424#page=2) · [Wiles](https://doi.org/10.2307/2118559) · [Taylor–Wiles](https://doi.org/10.2307/2118560)

For squarefree examples in these intervals, the consecutive bases $l,l+1,l+2$ with $l\equiv1\bmod4$ are pairwise coprime. Choose any three distinct primes $p_i>3$ and impose $l+i\equiv p_i\bmod p_i^2$ for $i=0,1,2$. The Chinese remainder theorem gives a progression. For every other odd prime $q$, precisely three classes modulo $q^2$ spoil squarefreeness. The remaining relative density is $\prod_{q\nmid 2p_0p_1p_2}(1-3/q^2)>0$. Indeed, up to $T$ the square divisors $q^2$ with $q>W$ discard at most $3(T+2)\sum_{q>W}q^{-2}+O(\sqrt T)$ integers before restricting to the fixed progression. Thus one can prescribe an arbitrarily large factor in each of the three squarefree bases. These families illustrate the range of the exclusion.

The dominant summand also gives a test when the bases have different sizes. If $X^e\ge H/2$ is either summand, take positive integers $k,n$. Then

$$
U\,|n\log C-k\log X|+n\log2<\log X
\quad\Longrightarrow\quad ne=ku .
$$

Indeed $0<u\log C-e\log X\le\log2$. The triangle inequality bounds $|ne-ku|\log X$ by the left side of the displayed hypothesis. If $e,u$ are distinct reduced exponents and $\gcd(k,n)=1$, this forces $(e,u)=(k,n)$. Applying the comparison to both possible dominant summands avoids assuming which one is larger. The older two-adic height and small-residue results do not select this rational ratio. [Lean integer comparison](../lean/ThreePowers.lean) · [Earlier bounds and controls](ThreePowers.md)

## Both summands must use the same right exponent

For each $X=A,B$ choose a positive coprime numerator and denominator $(k_X,n_X)$ and put $d_X=n_X\log C-k_X\log X$. Assume $d_A,d_B>0$. Choose $g$ so that

$$
e^{-g}\le\min\{1/2,\,1-e^{-d_A},\,1-e^{-d_B}\}.
$$

If $U d_X+n_Xg<\log X$ for **both** bases, then $\operatorname{lcm}(n_A,n_B)$ divides $u$. This holds for unrestricted positive exponents in a primitive equality. In particular **distinct reduced denominators force a contradiction for every reduced signature**, even when each comparison individually admits a pair of distinct odd prime exponents. No prime factors of $ABC$ are specified.

**Proof.** A summand $X^e\ge e^{-g}H$ satisfies $0<u\log C-e\log X\le g$. Hence $|n_Xe-k_Xu|\log X\le u d_X+n_Xg<\log X$. This forces $n_Xe=k_Xu$ and $u=t n_X$ for some integer $t\ge1$. One summand has share at least $1/2$, so this applies to it. Its share is then exactly $\exp(-t d_X)$. By equality the other summand has share at least $1-\exp(-d_X)\ge e^{-g}$. Applying the integer comparison there forces the second denominator as well. The least common multiple of two different members of $\{4,3,5,7,\ldots\}$, with odd entries prime, divides no member of that set. [Lean theorem joint_exponent_denominators](../lean/ThreePowers.lean) · [External exponent bound](https://arxiv.org/pdf/1702.03424#page=2)

**Explicit ranges.** Fix two such fractions with distinct reduced denominators. Write $h=\max(1,n_A/k_A,n_B/k_B)$ and choose

$$
0<\delta<1/\max(k_A,k_B),\qquad
0<\eta<\frac{\min_{X=A,B} n_X(1/k_X-\delta)}{6500h^3}.
$$

For every sufficiently large $C$, all base pairs satisfying

$$
C^{-\delta}\le n_X\log C-k_X\log X\le\eta/(\log C)^2
\qquad(X=A,B)
$$

are excluded. Indeed $N\le C^h$. With $g=\delta\log C+\log2$ the required share bounds follow from $1-e^{-d}\ge d/2$ for $0\le d\le1$. The upper bound on $\eta$ gives $U d_X+n_Xg<\log X=(n_X\log C-d_X)/k_X$ for large $C$. Thus the bases may grow like three different powers of a common parameter.

In a narrower interval the exclusion holds for **all positive exponents**, for any fixed positive coprime fractions, even with equal denominators. Replace the upper bound on $d_X$ by $\eta_0/(\log C)^3$ for $0<\eta_0<\min(n_A,n_B)\log 2/(6500h^3)$, keeping the same lower bound. The two ratios are forced as before. Each actual share would then be $\exp(-u d_X/n_X)>1/2$, an impossibility. This also gives a pointwise test whenever both inequalities $U d_X<n_X\log2$ hold in addition to the hypotheses of the joint comparison.

**Squarefree control against fixed congruences.** Take $(k_A,n_A)=(11,5)$ and $(k_B,n_B)=(13,7)$. The resulting excluded ranges contain arbitrarily large pairwise coprime squarefree bases satisfying $A^{11}+B^{13}\equiv C^5\bmod M$ for each prescribed $M$. Write $M=2^jM_o$ with $M_o$ odd. Set $C=2p$ with a prime $p\equiv1\bmod 2^{\max(1,j)}$ and $p\equiv2^{85}\bmod M_o$. Dirichlet supplies unbounded choices. At $M_o$ take $A\equiv2^{39}, B\equiv2^{33}$, since $11\cdot39=13\cdot33=429$ and $5\cdot86=430$. At $2^{\max(1,j)}$ put $B\equiv1$ and take $A$ to be an eleventh root of 31, which exists since odd powering by 11 is invertible in that unit group. Then $A^{11}+B^{13}\equiv 2^5$ there.

Inside each interval impose $\eta_0/(2(\log C)^3)\le d_X\le\eta_0/(\log C)^3$, with $\eta_0$ as above. The interval lengths are $\asymp C^{n_X/k_X}/(\log C)^3$, and the progressions have fixed modulus. Both bases are less than $p$. By the earlier squarefree sieve, odd primes outside the modulus discard a fraction at most $3\sum_{\ell\ {\rm odd\ prime}}\ell^{-2}+o(1)<1$. The error tends to zero since each interval is much longer than the square root of its endpoint and the product of the two lengths exceeds the smaller endpoint by a factor tending to infinity. The resulting bases pass the prescribed congruence. An equality would force $35\mid u$ and both shares to exceed one half. The construction chooses the bases after $M$. [Squarefree sieve and Dirichlet reference](ThreePowers.md)

An exact example passes $M=64\,488\,933\,949\,440$. The verifier certifies the distinct prime factors of the three bases and checks $2^{-40}\le1-X^{k_X}/C^{n_X}\le2^{-39}$ on each side. Then $g=40\log2$ works and $d_X\le4/2^{40}$. With $N<2^{531}$ we get $U d_X<4\log2<n_X\log2$, while each $X>2^{4+40n_X}$. For each Proth prime $P=j2^v+1$, $j$ is odd, $j<2^v$, and the verifier checks $a^{(P-1)/2}\equiv-1\bmod P$. Every prime divisor of $P$ therefore has a unit of order divisible by $2^v$ and exceeds $2^v$. A composite $P$ would exceed $2^{2v}$, impossible. [Integer and primality certificates](../scripts/verify_exponent_gap.py)

## A unique exponent pair when one summand is small

Suppose $B^{2s}<H$ and $\gcd(r,u)=1$. For each fixed $A,C$, there is at most one possible pair $(r,u)$, even allowing $B,s$ and their prime divisors to vary. Put

$$
\alpha=\log C/\log A,\qquad D=6464\lceil\log_2 A\rceil .
$$

Then $r/u$ must be the largest rational strictly below $\alpha$ with denominator at most $D$. Each comparison $m/n<\alpha$ is the integer comparison $A^m<C^n$. Once $(r,u)$ is known, a squarefree $B$ and its exponent are unique if they exist. In that case $B=\operatorname{rad}(C^u-A^r)$ and all prime multiplicities in the difference equal $s$.

**Proof.** In the proof of Hu–Le's Lemma 2.3 substitute $(a,b,c)=(B,A,C)$ in (2.5), (2.8) and (2.9). This yields $u<6464\log A$, $r<6464\log C$ and $0< u\log C-r\log A<2/\sqrt H$. To use the last bound it suffices that $H\ge2^{32}$, already implied for a primitive Beal counterexample by Sikora's search. Since $\lceil\log_2 A\rceil\le2\log_2 A<4\log A$, we obtain $u\le D$ and $D(u\alpha-r)<1$. A fraction strictly between $r/u$ and $\alpha$ with $n\le D$ would give $1\le um-nr<n(u\alpha-r)<1$. Coprimality recovers the exponent pair from its fraction. For repeated outer exponents, this argument selects only their reduced ratio. [Hu–Le, pp. 3–4](https://arxiv.org/pdf/1702.03424#page=3) · [Sikora, §2](https://arxiv.org/pdf/2410.21552#page=2) · [Lean comparison and power gap](../lean/ThreePowers.lean)

There is a whole interval where even that pair cannot work. If $|\log C-t\log A|\le 1/13000$ for an integer $t\ge1$, the small-summand condition is impossible for **any** $r,s,u\ge3$. In fact $H>B^{2s}\ge64$ already gives a logarithmic gap $<1/4$. Hence

$$
|r-tu|\log A < \tfrac14+(6464/13000)\log A < \log A .
$$

Thus $r=tu$ and $C>A^t$, whereas $C^u-(A^t)^u\ge C^{u-1}\ge\sqrt H>B^s$. No height search is needed for this interval.

For $C=h^r+1$ with $h\ge2$ and reduced $r\ge11$, the gap from $H$ to **every** lower $r$-th power exceeds $\sqrt H$. Thus the small-summand range here is empty for those bases, for every $u\ge3$. [Binomial gap theorem](BinomialPowerGap.md)

The uniqueness also constrains a large prime of the smaller base. For $Q,Y\ge2$, among primes $q\in[Q,2Q]$ at most

$$
\frac{1616\,Y(1+\log Y)(\log Y)^2}{3\log Q}
$$

can divide such a $B$ when $AC\le Y$, $B^{2s}<H$ and $\gcd(r,u)=1$. Take the product of the positive differences $C^u-A^r$ for the single reduced fraction for each ordered pair $A,C$ with $AC\le Y$, keeping only candidates with $u<6464\log A$ and $r,u\ge3$. There are at most $Y(1+\log Y)$ pairs and each logarithm is at most $6464\log A\log C\le1616(\log Y)^2$. Every eligible prime contributes at least $3\log Q$ to the log of the product. Thus, for each $\varepsilon>0$, taking $Y=Q/(\log Q)^{3+\varepsilon}$ excludes a proportion tending to one of the primes in $[Q,2Q]$, by the prime number theorem. All the other prime factors of $B$ are unrestricted.

The one-pair conclusion needs a small summand. For the fixed squarefree bases $A=2,C=3$, both $(r,u)=(7,5)$ and $(17,11)$ satisfy $A^r<C^u<2A^r$. For the earlier near-equality with $A=384736270591$, $C=1538$, the pairs $(107,389)$ and $(617,2243)$ do so as well. These integer comparisons make no assertion that the remaining difference is a perfect power. [Earlier near-equality](ThreePowers.md)

## A uniform count for every right base

Fix any integers $r\ge3$ and $C\ge2$. There are at most $2^{40}r^2$ integers $u\ge3$ for which some positive integer $A$ coprime to $C$ satisfies

$$
0<C^u-A^r\le\sqrt{C^u}. \tag{1}
$$

The bound even allows all $A$ with $C\nmid A$. Thus it applies to $C^u=A^r+B^s$ throughout the indicated range with $B,s$ free. It also allows composite $u$ and arbitrary prime divisors and multiplicities in $C$.

Here is a sharper count. Write $\eta=(r-2)/2$, use natural logarithms, and put

$$
K(\eta)=\max\{2,1+\lfloor4/\eta\rfloor\},\qquad
T(\eta,r)=2^{32}(1+\eta^{-1})^3\log(6r)\,
              \log\big((1+\eta^{-1})\log(6r)\big).
$$

With $\varphi$ denoting Euler's totient, one can take

$$
N(r)=\varphi(r)\big(K(\eta)+\lceil T(\eta,r)\rceil\big).
\tag{2}
$$

More generally, for *any* fixed $\eta>0$ and $H=C^u$, at most $(r-1)(K(\eta)+\lceil T(\eta,r)\rceil)$ exponents admit

$$
0<H-A^r\le H^{1-(1+\eta)/r},\qquad C\nmid A. \tag{3}
$$

For example $\eta=1$ gives the larger threshold $H^{1-2/r}$ for every $r\ge5$. For two exponents $u_1<u_2$ in the same residue class modulo $r$ satisfying (3), one also has $u_2>(1+\eta)u_1$.

**Proof.** Write $u=kr+j$, $0\le j<r$, and set $q=C^k$, $\xi=C^{j/r}$ (positive real root), $X=\xi q$. Factorization gives $X^{r-1}(X-A)\le X^r-A^r$. Under (3),

$$
0<X-A\le X^{-\eta}<1,\qquad
0<\xi-A/q\le \xi^{-\eta}q^{-1-\eta}\le q^{-1-\eta}.
\tag{4}
$$

In particular $A=\lfloor X\rfloor$. If $\xi$ is rational it is an integer since $\xi^r=C^j$. Then $X$ is an integer and (4) is impossible. This includes $j=0$. Otherwise the degree $d$ of $\xi$ is at most $r$. It is an algebraic integer and every complex conjugate is an $r$-th root of $C^j$ of modulus $\xi$. Consequently its absolute multiplicative Weil height is exactly $\xi<C$. The finite factors in that height are one and the normalized archimedean weights sum to one.

For each prime $\ell\mid C$, put $w_\ell=v_\ell(C)\log\ell/\log C$. The weights sum to one. With $|\ell|_\ell=\ell^{-1}$ the prescribed denominator satisfies $|q|_\ell=q^{-w_\ell}$ for every $k$. Apply Bugeaud and Evertse's quantitative Ridout theorem to $(A,q)$ with $S_1=\varnothing$, $S_2=\{\ell:\ell\mid C\}$, $f_\infty=1+\eta$ and $f_\ell=w_\ell$. The sum is $2+\eta$. Formula (4) gives the real inequality and each finite inequality holds with equality. The source uses the three forms $X_1-\xi X_2,X_1,X_2$ across all places. It bounds the number of rational lines independently of $|S_2|$. The chosen real embedding supplies the approximation. The other embeddings enter the degree and height estimates above. Evertse–Ferretti’s product Corollary 3.2 includes a factor depending on the number of places. The separate inequalities here already prescribe the weights. [Bugeaud–Evertse, Corollary 5.2, (5.10)–(5.13)](https://irma.math.unistra.fr/~bugeaud/travaux/CugiEv1.pdf#page=9) · [Evertse–Ferretti, Theorem 3.1 and Corollary 3.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=12)

The corollary requires $q>\max(2H(\xi),2^{4/\eta})$. If $k\ge K(\eta)$ then $q\ge C^2\ge2C>2\xi$ and $q\ge2^k>2^{4/\eta}$. The small values $0\le k<K(\eta)$ contribute at most $K(\eta)$ exponents for this $j$, including the unit denominator. The others lie on at most $T(\eta,d)\le T(\eta,r)$ rational lines. For coprime $A,C$, the fraction $A/q$ is already reduced. More generally if $k'<k''$ give points on the same line, their numerators satisfy $A''=C^{k''-k'}A'$, contrary to $C\nmid A''$. Thus each line contributes at most one exponent for this residue. Taking the union proves (3).

In (1), any common divisor $b\ge2$ of $r,u$ makes $H=V^b$ and $A^r=W^b$ for integers $V>W\ge1$. The factorization gives $V^b-W^b>V^{b-1}\ge\sqrt H$. Thus only the $\varphi(r)$ residues coprime to $r$ contribute, proving (2). The same exclusion holds whenever $H$ is an integer $b$-th power for any $b\ge2$ dividing $r$. In (2), $K(\eta)\le9$ and $1+\eta^{-1}\le3$. For $x=6r\ge18$, $\log x\le\sqrt x$ and $3\sqrt x\le x$. Hence the product of logarithms is at most $(\log x)^2\le6r$. Since $162\cdot2^{32}r+10<2^{40}r$, (2) implies the stated simple bound.

For the spacing claim take $m=C^{k_2-k_1}$. By (4), $A_2=\lfloor mX_1\rfloor\ge mA_1$. Equality would give $C\mid A_2$, so $mX_1>A_2\ge mA_1+1$. It follows that $1<m(X_1-A_1)\le m X_1^{-\eta}$. Taking logarithms base $C$ gives $u_2-u_1>\eta u_1$.

For a specified $u$ the integer root of $C^u$ decides (1) directly. Formula (2) bounds how many exponents can qualify while leaving their identities and largest value undetermined. The earlier depth argument supplies an effective list for a fixed *pair* of outside exponents, with size depending on the prime support and with signed terms allowed. At $C=h^r+1$, $h\ge2$ and reduced $r\ge11$, the earlier real-gap theorem gives the exact count zero in (1). Comparable summands for general $C$ remain open. The quantitative Ridout theorem is a published input. Lean checks the gap conversion, finite weight and coefficient cutoff. It also proves the count per residue given the covering lines, and the spacing inequality. [Depth count](ExponentDepths.md) · [Empty set for near-power bases](BinomialPowerGap.md) · [Lean lemmas](../lean/ThreePowers.lean)

If the gap in (1) is itself a perfect power of exponent at least three, its additional arithmetic gives an explicit upper bound for $u$ in terms of the primes dividing $C$, even with all three exponents free. [Effective upper endpoint](PerfectPowerGap.md)

## Using the primes of the other summands

Choose any term $V^m$. Write its two companions as $E z^2,F x^2$ with positive squarefree $E,F$. Then $V^m=\epsilon E z^2+\delta F x^2$ for signs $\epsilon,\delta$, and $\gcd(x,z)=\gcd(V,z)=1$. Use $S$ consisting of infinity and the primes dividing $z$. The polynomial $f(T)=\epsilon E+\delta F T^2$ has two simple roots and

$$
f(x/z)=z^{-2}V^m .
$$

Here $V$ is a nonunit over the $S$-integers and $z^{-2}$ is an $S$-unit of $S$-norm one. Put $M=\max(E,F)$, $R=\operatorname{rad}(z)$, $P$ the largest prime dividing $z$ (or 1), $t=1+\omega(z)$, and $\log^* P=\max(1,\log P)$. Bérczes et al., Theorems 2.2 and 2.1(ii), give

$$
K=4^{48t}(40t)^{76t}M^{24}P^4(\log^*P)^{6t},\qquad m\le 2K\log K,
$$
$$
\log\max(x,z)\le(12t)^{112m^3t} M^{64m^2}R^{12m^2},
\qquad \log H\le\log(2M)+2\log\max(x,z).
$$

Indeed their degree and root count are both two, $m_1=m_2=m\ge3$, the coefficient height is $M$, and the reduced fraction $x/z$ has logarithmic height $\log\max(x,z)$. This gives an effective finite search once the primes of two bases are restricted to specified finite sets. If a companion is square, put it in the numerator, so $F=1$. Then the other companion's prime divisors alone suffice, including when the square is the right-hand term. The estimates grow with the support and give no absolute height bound. [Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, (2.9) and Theorem 2.2](https://arxiv.org/pdf/2310.09704#page=4)

**A complete application.** No primitive equality of the stated kind has a square summand and a second summand whose base has only prime factors in $\{2,3,5,7,11\}$. Write the equation as $x^2+D=y^n$. Bennett and Siksek's Theorem 2 counts exactly 1,240 positive triples $(x,y,n)$ with $n\ge3$, $\gcd(x,y)=1$, and a positive difference $D$ supported on those primes. Checking each distinct triple against the equation, the stated counts by $n$ and the five valuations of $D$ leaves exactly 12 with $D>1$ a power of exponent at least three. In each, $x$ has a prime of multiplicity one. This makes $x^2$ ineligible for every exponent $\ge3$. The other two bases and all three exponents were unrestricted. In particular this settles a left fourth power with an 11-smooth companion at any relative size. For a right fourth power, moving the smooth summand across the equality gives a negative difference in $x^2+D=y^n$ and this table does not apply. [Bennett–Siksek, Theorem 2](https://personal.math.ubc.ca/~bennett/BeSi-TAMS-2023.pdf#page=3) · [Pinned author table](https://github.com/samirsiksek/lebnag/blob/e8b1dab1f30487b0c38eee94b297bd88c821924f/lebesgue_nagell_solutions.txt) · [Exact verifier](../scripts/verify_exponent_gap.py)

**Why the size test stops at comparable shares.** Suppose even one reference power $X^e/C^v$ lies in $[1/3,2/3]$, with $\gcd(e,v)=1$ and $v\le U$. No choice of positive coprime $(k,n)$ on this side can satisfy the joint test. Its hypotheses would give $0<d<\log N/U=1/(6500\log^2 N)<\log(3/2)$. Then $e^{-g}\le1-e^{-d}<1/3$, so the reference share lies between $e^{-g}$ and 1. The same integer comparison, which uses only that one share and $v\le U$, forces $ne=kv$. Coprimality gives $(k,n)=(e,v)$, but then $d\ge\log(3/2)$. This contradiction applies directly to the earlier balanced near-equalities. Changing the fractions or increasing their denominators cannot help there. With squarefree bases and distinct odd exponents, neither companion is square, and both square classes and prime supports in the superelliptic bound can grow. [Balanced controls](ThreePowers.md)

Run `python3 verify_exponent_gap.py` to check the prime certificates, the sample congruence and the 1,240 triples. It also accepts a local copy of the pinned table. The Lean development proves the exponent comparisons, transfer between shares and elementary power identities. The logarithmic bounds and published classifications enter the written proof through the cited theorems.
