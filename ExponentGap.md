# Base sizes and a square-summand exclusion

Consider a positive primitive equality $A^r+B^s=C^u=H$ with all bases greater than one. The bases are pairwise coprime. Reduced exponents are $4$ and the odd primes. Logarithms are natural.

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

Indeed $0<u\log C-e\log X\le\log2$. The triangle inequality bounds $|ne-ku|\log X$ by the left side of the displayed hypothesis. If $e,u$ are distinct reduced exponents and $\gcd(k,n)=1$, this forces $(e,u)=(k,n)$. Applying the comparison to both possible dominant summands avoids assuming which one is larger. The older two-adic height and small-residue results do not select this rational ratio. [Lean integer comparison](ThreePowers.lean) · [Earlier bounds and controls](ThreePowers.md)

## A unique exponent pair when one summand is small

Suppose $B^{2s}<H$ and $\gcd(r,u)=1$. For each fixed $A,C$, there is at most one possible pair $(r,u)$, even allowing $B,s$ and their prime divisors to vary. Put

$$
\alpha=\log C/\log A,\qquad D=6464\lceil\log_2 A\rceil .
$$

Then $r/u$ must be the largest rational strictly below $\alpha$ with denominator at most $D$. Each comparison $m/n<\alpha$ is the integer comparison $A^m<C^n$. Once $(r,u)$ is known, a squarefree $B$ and its exponent are unique if they exist. In that case $B=\operatorname{rad}(C^u-A^r)$ and all prime multiplicities in the difference equal $s$.

**Proof.** In the proof of Hu–Le's Lemma 2.3 substitute $(a,b,c)=(B,A,C)$ in (2.5), (2.8) and (2.9). This yields $u<6464\log A$, $r<6464\log C$ and $0< u\log C-r\log A<2/\sqrt H$. To use the last bound it suffices that $H\ge2^{32}$, already implied for a primitive Beal counterexample by Sikora's search. Since $\lceil\log_2 A\rceil\le2\log_2 A<4\log A$, we obtain $u\le D$ and $D(u\alpha-r)<1$. A fraction strictly between $r/u$ and $\alpha$ with $n\le D$ would give $1\le um-nr<n(u\alpha-r)<1$. Coprimality recovers the exponent pair from its fraction. For repeated outer exponents, this argument selects only their reduced ratio. [Hu–Le, pp. 3–4](https://arxiv.org/pdf/1702.03424#page=3) · [Sikora, §2](https://arxiv.org/pdf/2410.21552#page=2) · [Lean comparison and power gap](ThreePowers.lean)

There is a whole interval where even that pair cannot work. If $|\log C-t\log A|\le 1/13000$ for an integer $t\ge1$, the small-summand condition is impossible for **any** $r,s,u\ge3$. In fact $H>B^{2s}\ge64$ already gives a logarithmic gap $<1/4$. Hence

$$
|r-tu|\log A < \tfrac14+(6464/13000)\log A < \log A .
$$

Thus $r=tu$ and $C>A^t$, whereas $C^u-(A^t)^u\ge C^{u-1}\ge\sqrt H>B^s$. No height search is needed for this interval.

The uniqueness also constrains a large prime of the smaller base. For $Q,Y\ge2$, among primes $q\in[Q,2Q]$ at most

$$
\frac{1616\,Y(1+\log Y)(\log Y)^2}{3\log Q}
$$

can divide such a $B$ when $AC\le Y$, $B^{2s}<H$ and $\gcd(r,u)=1$. Take the product of the positive differences $C^u-A^r$ for the single reduced fraction for each ordered pair $A,C$ with $AC\le Y$, keeping only candidates with $u<6464\log A$ and $r,u\ge3$. There are at most $Y(1+\log Y)$ pairs and each logarithm is at most $6464\log A\log C\le1616(\log Y)^2$. Every eligible prime contributes at least $3\log Q$ to the log of the product. Thus, for each $\varepsilon>0$, taking $Y=Q/(\log Q)^{3+\varepsilon}$ excludes a proportion tending to one of the primes in $[Q,2Q]$, by the prime number theorem. All the other prime factors of $B$ are unrestricted.

The one-pair conclusion needs a small summand. For the fixed squarefree bases $A=2,C=3$, both $(r,u)=(7,5)$ and $(17,11)$ satisfy $A^r<C^u<2A^r$. For the earlier near-equality with $A=384736270591$, $C=1538$, the pairs $(107,389)$ and $(617,2243)$ do so as well. These integer comparisons make no assertion that the remaining difference is a perfect power. [Earlier near-equality](ThreePowers.md)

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

**A complete application.** No primitive equality of the stated kind has a square summand and an opposite summand whose base has only prime factors in $\{2,3,5,7,11\}$. Write the equation as $x^2+D=y^n$. Bennett and Siksek's Theorem 2 counts exactly 1,240 positive triples $(x,y,n)$ with $n\ge3$, $\gcd(x,y)=1$, and a positive difference $D$ supported on those primes. Checking each distinct triple against the equation, the stated counts by $n$ and the five valuations of $D$ leaves exactly 12 with $D>1$ a power of exponent at least three. In each, $x$ has a prime of multiplicity one. This makes $x^2$ ineligible for every exponent $\ge3$. The other two bases and all three exponents were unrestricted. In particular this settles a left fourth power with an 11-smooth companion at any relative size. For a right fourth power, moving the smooth summand across the equality gives a negative difference in $x^2+D=y^n$ and this table does not apply. [Bennett–Siksek, Theorem 2](https://personal.math.ubc.ca/~bennett/BeSi-TAMS-2023.pdf#page=3) · [Pinned author table](https://github.com/samirsiksek/lebnag/blob/e8b1dab1f30487b0c38eee94b297bd88c821924f/lebesgue_nagell_solutions.txt) · [Exact verifier](verify_exponent_gap.py)

With distinct odd exponents and all bases squarefree, no term is square. Comparable summands on bases outside the excluded ranges can still pass the size comparison. Closing this case requires a further restriction when both square classes and the denominator primes vary.
