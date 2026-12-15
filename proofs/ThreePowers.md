# What three exact powers imply

Let $X+Y=H$ be a positive primitive equality in which all three terms are powers of exponent at least three. The bases are pairwise coprime. They all exceed one by Mihăilescu’s theorem on consecutive powers, since $9$ has no representation of exponent at least three. Exactly one term is even. Write it as $w^k$, and write the two odd terms as $a^m,b^n$. The following results allow all three exponents and all prime divisors to vary. [Mihăilescu](https://doi.org/10.1515/crll.2004.048) · [Reduction to independent exponents](../lean/Beal.lean)

## A height restriction from the even term

Use natural logarithms. Set $L=\log H$, $P=(\log a)(\log b)$, $h=v_2(w)$, $d=(\log w)/h$ and $D=\max(1,d)$. Then

$$
L<4\,000\,000\,P D(1+\log D).
\qquad
d\le2\ \Longrightarrow\ L<10\,000P,\quad kh<2420P.
$$

In particular, **no solution has both**

$$
\frac{w}{2^h}\le 2^h
\quad\text{and}\quad
h\ge400\lceil\log_2 a\rceil\lceil\log_2 b\rceil .
$$

Indeed $d\le2\log2<2$ and $3h\le kh<2420P$, while $2420(\log2)^2<1200$. This excludes base choices with arbitrarily large prime divisors. For example take any two distinct odd primes $a,b$ and $w=2^h q$ with an odd prime $q\le2^h$ distinct from both. If every prime in each base has multiplicity at most $B$, set $R=\operatorname{rad}(abw)$. The first bound gives $L<4\,000\,000(B\log R)^3(1+\log(B\log R))$ because the logarithm of each base is at most $B\log R$. This includes squarefree bases.

**Proof.** Put $t=L/P$, $M(t)=\max(10,\log(5t))$ and $V=kh$. Choose signs so that $\alpha=\pm a,\ \beta=\pm b$ are $1\bmod4$. Of the sum and the absolute difference of the two odd powers exactly one is divisible by four. Both $w^k$ and $|\alpha^m-\beta^n|$ are that value, including when the even term is on the right. The bases have absolute value at least three and are multiplicatively independent by coprimality. Write $b'=m/\log b+n/\log a\le2t$.

Hu–Le’s Lemma 2.2 gives

$$
V<19.57P\max\{12\log2,\ \log b'+0.4+\log(2\log2)\}^2
 <20P M(t)^2.
$$

Here $4e^{0.4}\log2<5$. A second estimate is linear in the logarithm of $b'$. In Chim’s Theorem 2.1 take the rational 2-adic field, so $e=f=g=D_{\rm Chim}=1$, $Z_1=4$, $C=4250$ and $\log A_i=\log|\alpha_i|$. In (2.4) the coefficient is $8500(2\log2+4.85)/(\log2)^3<200000$. Both constant entries of the maximum in (2.6) are less than 800, and its variable entry is $\log(b'\log2)$. This gives $V<200000P\max\{800,\log(5t)\}$. Using the quadratic estimate when $M(t)\le800$ yields $V<200000P M(t)$ throughout. [Hu–Le, Lemma 2.2](https://arxiv.org/pdf/1702.03424#page=2) · [Chim, Theorem 2.1](https://tugraz.elsevierpure.com/ws/portalfiles/portal/92346766/1-s2.0-S0022314X24001793-main.pdf#page=5)

If $w^k\ge H/2$, then $L\le Vd+\log2$. Otherwise the odd terms are $H$ and $H-w^k>H/2$. Their logarithmic difference satisfies $0<\Lambda=|m\log a-n\log b|\le2w^k/H$. Laurent’s real estimate gives $-\log\Lambda\le25.2P\max\{10,\log b'+0.38\}^2<26P M(t)^2$. The rational logarithmic heights in this estimate equal $\log a,\log b$. Since $P>1$, both placements give

$$
t<1+26M(t)^2+\min\{20dM(t)^2,\ 200000D M(t)\}.
$$

For $x\ge1$ one has $M(Tx)\le M(T)\sqrt{x}$ by $\log x\le2(\sqrt{x}-1)$. Thus a bound $t\le1+cM(t)^2+eM(t)$ with $c,e\ge0$ gives $t<T$ as soon as $1+cM(T)^2+eM(T)<T$. For $T=4\,000\,000D(1+\log D)$ use $M(T)\le17(1+\log D)$ and $1+\log D\le D$. For $d\le2$ take $T=10000$ and use $M(T)<11$, $1+66\cdot11^2<T$. Substituting back gives $V<2420P$. Lean checks both cutoffs. [Bennett–Bugeaud–Mignotte, Theorem 4](https://irma.math.unistra.fr/~bugeaud/travaux/BBM-Cambridge.pdf#page=3) · [Lean proof](../lean/ThreePowers.lean)

Rubin’s height example has a term of valuation one at 79. In the doubled Nitaj example the two odd cubes do give a 2-adic logarithm of valuation six, but the even term has valuation five at 3. Those two valuations have gcd one, so it has no exponent $k\ge3$. The identities $2^7+17^3=71^2$ and $7^3+13^2=2^9$ check both placements of the even power in the signed-logarithm step. [Exact checks](../scripts/verify_full_support.py)

## The two smallest exponents and the height

Order the three reduced labels as $e_1\le e_2\le e_3$, counting ties, and set $T_*=e_1e_2/L$. Keep $w^k$ for the even term, $a^m,b^n$ for the odd terms, $L=\log H$, $P=\log a\log b$, $\beta=v_2(w)$ and $d=\log w/\beta$. Define
$$
 E=\min\{v_2(a^2-1),v_2(b^2-1)\},\qquad G=\max\{1,d/E\}.
$$
Every primitive positive equality supplies these quantities, with $E\ge3$. The following bounds allow either placement of the even term, repeated labels, fourth powers and arbitrary prime multiplicities:
$$
 T_* < 400000\,\frac{k}{e_3}\,G(1+\log G)^2,\qquad
 \beta(e_1e_2)^{3/2}<6\,000\,000\,L^2(1+\log L).                 \tag{1}
$$
In particular $e_1e_2<400000\log H$ whenever $\log w\le\beta E$, or more generally whenever $kG(1+\log G)^2\le e_3$. The first condition allows $d$ to grow without bound. For example, with $w=2q$ for an odd prime $q$, the odd-base conditions $a\equiv1,\ b\equiv-1\bmod 2^j$ with $j\ge\log(2q)$ suffice. They specify residues and allow additional primes of arbitrary size. On the old range $d\le2$ the earlier constant $10000$ is smaller. [Earlier even-term bound](#a-height-restriction-from-the-even-term) · [Scoped theorem](../research/results/gaps.md#least-exponent-product-at-common-dyadic-depth)

**The estimate for one solution.** Choose signs $s_a=\pm a,s_b=\pm b$ congruent to $1\bmod4$. Their powers have difference divisible by four. Of $a^m+b^n$ and $|a^m-b^n|$ exactly one is divisible by four, and the equality identifies it with $w^k$. The difference is nonzero by coprimality and the unit cases above. Thus $v_2(s_a^m-s_b^n)=k\beta$ in every placement.

Apply Miyazaki–Pink, Proposition 3.1, to these two coprime odd integers of absolute value greater than one, with positive exponents $m,n$, $g=2$ and the above $E>2$. Both $s_i^g-1$ are divisible by $2^E$, and $4\mid s_b-1$. The logarithmic heights required are $H_a=\log\max(a,2^E)$ and $H_b=\log\max(b,2^E)$. Since $v_2(s_i+1)=1$, we have $2^{E-1}\le |s_i-1|\le |s_i|+1$ and $2^E\le2(|s_i|+1)\le |s_i|^2$. Hence $H_aH_b\le4P$. Put $t=L/P$ and $M(v)=\max(10,\log(5v))$, writing $M$ for $M(t)$ below. The proposition gives
$$
 k\beta\le\frac{36.1g\,H_aH_b}{(\log2)^4 E^3}
 \max\!\left\{\log(m/H_b+n/H_a)+\log(E\log2)+0.4,\ 6E\log2\right\}^{\!2}.
$$
Here $m/H_b+n/H_a\le2t$. The maximum is at most $EM$ since its first entry is at most $M+\log E$ and $M\ge10$. Using $\log2>2/3$ gives $k\beta E<1500P M^2$. This application uses the signed proposition directly, including when $w^k$ is a summand. [Miyazaki–Pink, Proposition 3.1, journal version](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-miyazaki-pink-FINAL.pdf#page=7)

If $w^k<H/2$, the logarithmic difference of the two odd powers is positive in absolute value and at most $2w^k/H$. Hu–Le's real estimate gives $\log(H/w^k)\le\log2+32.31P M^2$. If $w^k\ge H/2$, the left side is at most $\log2$. Since $P>1$,
$$
 t\le1+(33+1500d/E)M^2\le1+1600G M^2 .
$$
Put $T=400000G(1+\log G)^2$. Then $M(T)\le15(1+\log G)$ and $1+1600G M(T)^2<T$. The scaling $M(Tx)\le M(T)\sqrt x$ for $x\ge1$, proved above, gives $t<T$. Finally $mnP\le L^2$ and $e_1e_2=kmn/e_3$, proving the first bound in (1). The third power supplies $k$ in this comparison of the three labels. [Hu–Le, Lemma 2.1](https://arxiv.org/pdf/1702.03424#page=2) · [Lean checks for the depth saving and cutoff](../lean/ThreePowers.lean)

For the unrestricted bound take $D=\max(1,d)$. The earlier estimate $t<4\,000\,000D(1+\log D)$ gives $mn<4\,000\,000L D(1+\log D)$. Since $d\ge\log2$, $\beta kD\le k\log w/\log2\le L/\log2$, and $D\le L$. Now $(e_1e_2)^{3/2}\le e_1e_2e_3=kmn$. This proves the second bound. It excludes least pair products of order larger than $L^{4/3}(1+\log L)^{2/3}$ even when the dyadic depth is minimal. [Even-term estimate](#a-height-restriction-from-the-even-term) · [Lean check for ordered labels](../lean/ThreePowers.lean)

There is a simple restriction on the remaining depths. A label at most four already gives $T_*\le4/\log2$ since $e_2\log2\le L$. Otherwise all labels are odd. In that case $v_2(s_a^m-1)=v_2(a^2-1)-1$ and likewise for $b$. If the two depths differ, $k\beta=E-1$, the lesser of these valuations. Thus $k\log2\le\log(a+1)\le2\log a$ and $e_1e_2\le km\le2L/\log2$. A large $T_*$ therefore requires equal depths at the two odd bases. Equal depths can both be three.

### What the estimates allow at equal depths

Hu–Le, Theorem 2.1, gives $e_3<6500(\log\max(a,b,w))^3$ for **one** positive solution on coprime bases greater than one. Direct substitution gives $e_1^3 e_3<6500L^3$, which still grows with $L$. Bennett's Theorem 1.1 bounds the number of positive exponent pairs for fixed $A_0^{x}-B_0^{y}=c\ne0$, $A_0,B_0\ge2$, by two. Applying it with $c$ the remaining signed power counts possible pairs. Only one pair is supplied. The determinant inequalities in Styer's Lemmas 2.2 and 2.3 explicitly assume two distinct exponent vectors for the same ordered bases. For example, when $A_0$ is the even summand base in $A_0^x+B_0^y=C_0^z$ and $A_0^{\min(x_1,x_2)}>2$, the proof of the latter lemma compares $v_2(A_0)\min(x_1,x_2)$ with $v_2(B_0^2-1)-1+v_2(|y_1z_2-y_2z_1|)$. Its proof uses a nonzero determinant. Permuting one equality supplies no such determinant on the same bases. [Hu–Le, Theorem 2.1](https://arxiv.org/pdf/1702.03424#page=2) · [Bennett, Theorem 1.1](https://personal.math.ubc.ca/~bennett/B-CJM-Pillai.pdf#page=2) · [Styer, Lemmas 2.2–2.3](https://hrcak.srce.hr/file/470066#page=4)

The following control realizes $e_1e_2\asymp L^{4/3}$ in the numerical bounds. Take an integer $J$ tending to infinity. By Bertrand's theorem take primes $m,n,k$ in $(J,2J),(3J,6J),(16J,32J)$ and a prime $Q$ between $\exp(100\sqrt J)$ and twice that quantity, for all large $J$. Set $w=2Q$, $H=w^k$. For $(i,j)=(m,3),(n,5)$ put $z=((2H/5)^{1/i}/j)^{1/2}$. For large $J$, $\log z>100\sqrt J$. By Dusart, Proposition 6.8, the first five primes above $z$ are at most $z(1+1/(25\log^2 z))^5$. Two are equal modulo eight. Form the base $j$ times their product, calling it $a$ or $b$ according to $i$. Its $i$-th power lies strictly between $2H/5$ and $H/2$, since the ratio to $2H/5$ is at most $\exp(10i/(25\log^2 z))<5/4$. The prime intervals for the two constructions are disjoint and lie above $Q$ for large $J$: their lower-endpoint logarithms are asymptotic to $L/(2m)$ and $L/(2n)$, with $n/m>3/2$ and $k/(2n)>4/3$. The three bases are squarefree and pairwise coprime. Their odd bases are $3,5\bmod8$, respectively, so both depths are exactly three and their odd powers add to zero modulo eight. [Dusart, Proposition 6.8](https://arxiv.org/pdf/1002.0442#page=8)

Here $L\asymp J^{3/2}$, all three base logarithms are $\asymp\sqrt J$, and $T_*\asymp\sqrt J$. Hu–Le's one-solution bound holds numerically. In the dyadic inequality the valuation required of $w^k$ is $k\asymp J$, while $P\asymp J$, $E=3$ and the coefficient maximum grows as $\log J$. The older single-solution height bound and (1) also hold numerically. The support estimates give no contrary inequality:

- For each term $N$ the two companion exponents give $T\asymp\sqrt J$ and $t_N=L/(\log V\log Y)\asymp\sqrt J$. At $T^{1/4}$ the omitted prime powers and the loss $\log(H/N)$ together cost $O(J)$ in logarithmic size. This is a fraction $O(J^{-1/2})$ of $L$, smaller than the allowance $500K/T^{1/4}$. In (8) of the large-prime proof the same loss bound applies at every $y\ge2$ below the first moving prime of $N$. Above that prime $y\ge\exp(c\sqrt J)$ for some absolute $c>0$ and the right side of (8) exceeds one. Thus all three cutoff comparisons hold simultaneously.
- The exact divisor count on these squarefree bases is $(1+m)^3(1+n)^3(1+k)^2=O(J^8)$, whereas $\log\operatorname{rad}(abw)\asymp\sqrt J$. It satisfies both radical upper bounds in (5) of the support comparison for all large $J$. The fixed-right-support bound (4) has a constant depending on $Q$.

Both summands are strictly below $H/2$. These controls test the consequences for sizes, depths and prime-power contributions. They do not satisfy the addition equation or certify its full congruences. Even in this balanced range an absolute bound for $T_*$ would require a further consequence of exact addition when both odd bases have equal shallow depth and large primes carry almost all three terms. This checkpoint leaves that implication open. [Simultaneous prime-power estimates](BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary) · [Divisor-count estimates](BalancedOutsidePrimes.md#height-from-all-three-prime-supports) · [Unrestricted question](../research/results/gaps.md#least-exponent-product-against-height)

## The two largest exponents near equal summands

Write $X=A^r,\ Y=B^s,\ H=C^u=X+Y$, $L=\log H$ and $e_1\le e_2\le e_3$ for the sorted labels. Fix $0<\varepsilon<1$. For any primitive equality with $0<D=|X-Y|\le H^{1-\varepsilon}$,
$$
 rs\le 10^9\varepsilon^{-2}L,\qquad
 e_2e_3\le 10^{12}\varepsilon^{-2}L(1+\log e_2).
 \tag{2}
$$
For either $k=r$ or $k=s$, let $n=\max(k,u)$, $m=\min(k,u)$ and $b=\operatorname{dist}(n,m\mathbb Z)$. There is also an effective bound
$$
 ku\le C_\varepsilon L\bigl(1+\log(3+b)\bigr).                 \tag{3}
$$
In particular the linear bound holds for the largest pair if both labels are on the left, if one base is a power of two, if a label repeats, or if the larger label in a largest pair involving $H$ is within a fixed distance of a multiple of the smaller. The last condition includes $n\equiv\pm1\bmod m$ with both labels and their quotient unbounded. The constants are independent of the bases, their prime factors and the unselected label. There is no least-height assumption or restriction on the placement of a fourth power.

**One gap for three comparisons.** Each label is at most $L/\log2<2L$. When $L<8/\varepsilon$, every pair product is at most $32L/\varepsilon$. Otherwise put $t=(X-Y)/H$. Then $|t|\le e^{-\varepsilon L}<1/2$. Each term has logarithm in $[L/2,L]$, since $X,Y\ge H/4$. The three ratios $2X/H,2Y/H,X/Y$ are $1+t,1-t,(1+t)/(1-t)$ respectively. All differ from one by primitivity and the nonunit bases. The inequalities $|\log(1\pm t)|\le2|t|$ show that each of their logarithms $\Lambda$ satisfies $-\log|\Lambda|\ge\varepsilon L-\log4\ge\varepsilon L/2$.

For a positive rational $a$ use $h(a)=\max(1,\log\operatorname{num}(a),\log\operatorname{den}(a))$ in lowest terms. For multiplicatively independent positive rationals $a,b_0$ and positive integers $i,j$, the two-logarithm theorem bounds $-\log|i\log a-j\log b_0|$ by
$$
 25.2 h(a)h(b_0)\max\{10,\,0.38+\log(i/h(b_0)+j/h(a))\}^2.
$$
When this form has the preceding gap estimate and $ih(a)+jh(b_0)\le8L$, put $x=L/(h(a)h(b_0))$. Then $\varepsilon x/2\le25.2\max(10,\log(16x))^2$. For $x\ge1$, $\log(16x)\le10x^{1/4}$ by $\log y\le y-1$ at $y=x^{1/4}$. Hence $x\le T_\varepsilon=(5100/\varepsilon)^2$, also valid for $x<1$. Apply this to the coprime nonunit bases $A,B$. For every integer $a\ge2$, $h(a)\le2\log a$, so $rh(A)+sh(B)\le4L$ and $rs\le4xL$. This proves the first inequality in (2). In particular $e_2e_3\le 10^9\varepsilon^{-2}L\max(1,u/\min(r,s))$. [Bennett–Bugeaud–Mignotte, Theorem 4](https://irma.math.unistra.fr/~bugeaud/travaux/BBM-Cambridge.pdf#page=3)

**The factor two.** If any base is $2^v$, compare its term against each of the other two. With dyadic label $i$ and other term $M^j$, the form up to sign is $(vi+\eta)\log2-j\log M$. Here $\eta=0$ for the two summands, $+1$ for a dyadic summand compared with $H$ and $-1$ for dyadic $H$. The coefficient $vi+\eta$ is positive. The odd base $M>1$ is independent of 2 and $(vi+\eta)h(2)+jh(M)\le8L$. The preceding bound gives $j\le2L/h(M)\le2T_\varepsilon$ for each nondyadic label. Thus $e_2e_3\le4T_\varepsilon L$.

Suppose henceforth that no base is a power of two. In a pair involving $H$ let $P,Q$ be the bases carrying $n,m$. Up to overall sign the form is
$$
 \Lambda=n\log P-m\log Q+\sigma\log2,\qquad \sigma\in\{1,-1\}.
$$
Each base has its own odd prime, so $\log P,\log Q,\log2$ are linearly independent over $\mathbb Q$. Use Matveev's three-logarithm theorem over $\mathbb Q$, taking the three height parameters to be the actual logarithms and putting $A_1=\max(\log P,\log Q)$ first. Its coefficient parameter is $B_*=L/A_1$ because one of the terms is $H$. The interval for the term logarithms gives $m\le B_*\le2m$. The real, degree-one constant is $(5\cdot16^5/6)e^3\cdot9(3e/2)26.25<10^{11}$. Thus
$$
 \varepsilon L/2\le 10^{11}\log P\log Q\log2\,\log(1.5e B_*).
$$
Using $mn\log P\log Q\le L^2$ gives $mn\le10^{12}\varepsilon^{-2}L(1+\log m)$. This proves (2), including whichever pair gives the largest product. In particular $e_2<2L$ gives the bound $2\cdot10^{12}\varepsilon^{-2}L(1+\log L)$. [Mignotte–Voutier, Theorem 3.1](https://arxiv.org/pdf/2205.08899#page=6) · [Matveev, Theorem 2.1](https://www.mathnet.ru/eng/im314)

**The exponent remainder.** Choose a nearest integer $j$ to $n/m$ and put $d=n-jm$, $\gamma=Q/P^j$. Then $\Lambda=\sigma\log2+d\log P-m\log\gamma$. Primitivity and the inequalities $jm\le3n/2$, $m\log Q\ge L/2$ give
$$
 h(Q)\le h(\gamma)=\max(1,\log Q,j\log P)\le 3h(Q).
$$
If $d=0$, apply the two-logarithm estimate with $2^\sigma,\gamma$ and coefficients $1,m$. The odd prime of $Q$ proves independence, and $1+mh(\gamma)\le1+6L\le8L$. Thus $L\le3T_\varepsilon h(Q)$, $m\le6T_\varepsilon$ and $mn\le12T_\varepsilon L$.

If $d\ne0$, put the number $P$ with coefficient $d$ last in Bugeaud's three-logarithm estimate (1.3). Write $x=L/(h(P)h(Q))$ and $K=3^9 c_2(1)^3$ for its effectively computable rational-field constant. With $b=|d|$ its precise coefficient parameter satisfies
$$
 B'=\max\{3,b+1/h(P),b/h(\gamma)+m/h(P)\}\le\max(3+b,4x).
$$
Indeed $b\le n$ and $nh(P)+mh(Q)\le4L$. The height product is at most $3h(P)h(Q)$ and the form is nonzero. Consequently $x\le a\log\max(3+b,4x)$ with $a=\max(1,6K/\varepsilon)$. If $4x$ is larger, $\log(4x)\le4\sqrt{x}$ gives $x\le16a^2$. Otherwise $x\le a\log(3+b)$. Now $mn\le4xL$ proves (3) with $C_\varepsilon=\max(10^{12}\varepsilon^{-2},64a^2)$, covering the previous cases as well. [Bugeaud, Theorem 1.1, (1.3)](https://arxiv.org/pdf/2209.00275#page=2)

If $r=s=k$, the gap between the distinct integer powers is at least $\max(A,B)^{k-1}\ge(H/2)^{1-1/k}$. Thus $\varepsilon L\le L/k+\log2$, so $k\le2/\varepsilon$ in the large-$L$ range. For a repeat involving $u$, the largest pair can either be taken on the left or consists of equal labels in a pair involving $H$, already covered by $d=0$.

**Remaining implication.** In the independent case, cancelling $\log2$ between the two shifted forms also cancels $u\log C$ and leaves a multiple of $\log(X/Y)$. The direct coefficient parameter is at least $m$ and the remainder parameter is at least $b$. Putting the coefficient $\pm1$ last in Bugeaud's bound (1.5) gives a height denominator of $h(2)=1$. The three resulting exponent bounds can all hold numerically with $e_2e_3/L$ unbounded. For example, take primes $s\to\infty$, prime $r=m>s^2$, and a prime $u=n>m$ congruent to $\lfloor(\sqrt2-1)m\rfloor\bmod m$ by Dirichlet's theorem. At the real scale $L=mn/\log m$ both $rs/L$ and $su/L$ tend to zero, while $ru/L=\log m$ and $\operatorname{dist}(n,m\mathbb Z)\asymp m$. This tests the exponent inequalities alone. An actual equality would additionally have to realize the common tiny difference on integer bases. Without a further restriction on that equality the absolute linear estimate for an unbounded remainder is open. The range $D>H^{1-\varepsilon}$ is outside this test. [Dirichlet's theorem](https://arxiv.org/abs/0808.1408)

The three Lean declarations at the end of ThreePowers.lean check the common logarithmic gap estimates, the upper bound on $B'$ and the scalar cutoff for $x$. Application of the published linear form bounds and the resulting equation-level theorem have written proofs above.

## Height from the least inverse denominator

Let $X=A^r,\ Y=B^s,\ H=C^u=X+Y$ be primitive and positive, with nonunit bases and independently reduced labels. Let $q$ be the least positive integer with $qX\equiv\pm1\bmod H$. The two inverse residues are negatives of one another, and $X,Y>1$ rules out $q=1$. Thus $2\le q\le H/2$. Write $qX-aH=\delta$ with $\delta=\pm1$, and put $b=q-a$. The bounds $qX,qY>1$ give $a,b\ge1$, and $\gcd(a,q)=\gcd(a,b)=1$. Exact addition gives all three unit differences
$$
 qX-aH=\delta,\qquad qY-bH=-\delta,\qquad bX-aY=\delta .
$$
In particular $H\le qT+1$ for **each** $T\in\{X,Y,H\}$. Nothing here prescribes the even term, a prime divisor or a summand proportion.

**A bounded power exponent in any term.** Take integers $Q,E\ge2$. If $q\le Q$ and any term is $V^k$ with $V\ge2$ and $2\le k\le E$, then $H\le F(Q,E)$, with the explicit integer bound given by
$$
 M=(10E^2)^{40E}Q^{11E},\qquad
 J=(6E)^{14M^3 E^3}Q^{8M^2 E^3},\qquad F(Q,E)=1+Q\,3^{EJ}.
$$
This includes a square in any position even when all three displayed labels are large odd primes. Choose another term $W^m$ with its original label $m\ge3$. For any such pair, orient its unit difference to put $V^k$ first, obtaining $\alpha V^k-\beta W^m=\eta$ with $1\le\alpha,\beta\le Q$ and $\eta=\pm1$. The polynomial $f(Z)=\alpha Z^k-\eta$ has degree $k\ge2$ and simple roots, since its constant term is nonzero and its derivative vanishes only at zero. Apply Bérczes–Evertse–Győry to $f(V)=\beta W^m$ in $\mathbb Z$. The number field is $\mathbb Q$, the only place in $S$ is real, $|D_K|=P_S=Q_S=1$, and their joint coefficient height is $\widehat h=\log\max(1,\alpha,\beta)\le\log Q$. The integer $W>1$ meets the nontorsion hypothesis. Theorem 2.3, (2.7), gives $m\le M$. Theorem 2.1, (2.4), then gives $\max(\log V,\log W)\le J$. Thus $H\le1+Q V^k\le F(Q,E)$. Every original base is at most $F(Q,E)$ and every original label at most $\log_2 F(Q,E)$, giving a finite search in principle. The integral roots of the selected pair suffice. Exact addition makes such a pair available in each placement and recovers the height of the whole triple. [Bérczes–Evertse–Győry, Theorems 2.1 and 2.3](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf#page=4)

For $H>e^e$ the same formula gives $\log\log\log H\le 280k\log(2kq)$ for every such power exponent. Indeed take $E=k$, $Q=q$ and $z=2kq$. Then $\log M\le91k\log z$, $\log J\le36M^3k^3\log z$, and $\log H\le z^2J$. Taking two more logarithms gives the claimed bound from $\log 38+3\log M+3\log k+\log\log z$. Along any sequence with bounded $q$ and $H\to\infty$, the smallest available power exponent must tend to infinity.

### When two terms share a power exponent

If two terms are actual $k$-th powers, for any common $k\ge2$, their unit difference forces
$$
 k\le\bigl(5040\max(1,\log q)\bigr)^2.
$$
Consequently $H\le F(Q,(5040Q)^2)$ whenever $q\le Q$ on this branch, independently of all original labels. This includes repeated labels and shared powers arising from the multiplicities in the bases. For $k\ge3$ the unit difference is a binomial Thue equation of the type treated by Tijdeman. For $k=2$ the height conclusion uses another term with its original exponent at least three in the preceding superelliptic bound. [Tijdeman, pp. 34–35](https://hrj.episciences.org/6458/pdf#page=5)

Write $|\alpha V^k-\beta W^k|=1$ and $Z=\max(V,W)\ge3$. For $\Lambda=k\log(V/W)-\log(\beta/\alpha)$, taking the ratio of the larger weighted power to the smaller gives
$$
 0<|\Lambda|\le1/(Z^k-1),\qquad -\log|\Lambda|\ge(k-1)\log Z .
$$
The two positive rationals $V/W,\beta/\alpha$ must be multiplicatively independent. Otherwise their nontrivial subgroup is cyclic by unique factorization. Write its generator $t=N/D>1$ in lowest terms. Since $V/W=t^i$ with $i\ne0$, $N\le Z$. The nonzero $\Lambda$ is an integer multiple of $\log t\ge1-D/N\ge1/Z$, which contradicts the preceding upper bound. This also rules out $\alpha=\beta$.

In the two-logarithm theorem the modified heights are $\log Z$ for $V/W$ by coprimality, and at most $U=\max(1,\log q)$ for $\beta/\alpha$. The coefficient parameter is at most $k+1$ since both modified heights are at least one. After cancelling $\log Z$, this gives $k-1\le25.2\,U\max(10,0.38+\log(k+1))^2\le2520\,U\sqrt k$. The second inequality uses $\log k\le4(k^{1/4}-1)$. Now $k/2\le k-1$ proves the claim. [Bennett–Bugeaud–Mignotte, Theorem 4](https://irma.math.unistra.fr/~bugeaud/travaux/BBM-Cambridge.pdf#page=3)

Equivalently, put $g(T)=\gcd_{\ell\mid T}v_\ell(T)$ for each term. At $q\le Q$ and $H>F(Q,(5040Q)^2)$, the three integers $g(X),g(Y),g(H)$ are pairwise coprime. Above $F(Q,E)$ every prime dividing any of them exceeds $E$, since each such prime is itself an available power exponent.

### What the three unit differences leave open

For $q=2$ the last difference gives $|X-Y|=1$. The only consecutive nonunit positive powers are $8,9$, and $9$ has no reduced-power presentation here. For $q\ge3$, fix coprime $a,q$ and a sign. All the identities are equivalent to
$$
 X=(aH+\delta)/q,\qquad Y=(bH-\delta)/q,\qquad aH\equiv-\delta\bmod q .
$$
For $H>2q$ in this progression and $X,Y>1$, the resulting sum is primitive, and the least signed inverse really is $q$. Thus the third difference holds throughout an affine progression. The remaining condition on it is that the three specified values be global powers. Fixed-base results on Pillai's equation count exponent pairs for *given* bases. The three unit differences concern different pairs of bases. [Mihăilescu](https://doi.org/10.1515/crll.2004.048) · [Bugeaud–Luca, §1](https://nyjm.albany.edu/j/2006/12-12.pdf#page=1)

One can absorb the coefficients of a pair into its roots to obtain an ordinary Catalan equation in algebraic integers. For distinct prime labels $k,m>\max(4,\log_2 q)$, the least possible degree for these two roots is exactly
$$
 k^{[\alpha>1]}\,m^{[\beta>1]} .
$$
Indeed, a field $K$ containing a root of $\alpha V^k$ contains a $k$-th root of $\alpha$. If $\alpha>1$, choose $\ell\mid\alpha$. Taking norms gives $k\mid [K:\mathbb Q]v_\ell(\alpha)$ and $0<v_\ell(\alpha)<k$. Apply the same argument to $\beta$, and use that $k,m$ are distinct primes. Adjoining the positive radicals attains the resulting lower bound. The weighted roots are algebraic integers greater than one, and ordering their powers by size gives difference one. For $q\ge3$ every pair of coefficients contains a nonunit. Even with only infinite places, Koymans's bound uses the field discriminant and the number of those places, at least $[K:\mathbb Q]/2$. It supplies no cutoff in $q$ alone on this branch. The direct polynomial bound instead retains $k$ in its degree. [Koymans, Theorem 1.1 and (4.1)](https://arxiv.org/pdf/1610.06440#page=2) · [Tijdeman, §5 on distinct exponents](https://numdam.org/item/SDPP_1974-1975__16_2_A3_0.pdf#page=6)

The three real logarithmic comparisons also retain a height. For each pair $\alpha V^k,\beta W^m$ the smaller weighted power is at least $(H-1)/q$, so the absolute logarithm of their ratio is at most $2q/H$. If $H\ge(2q)^2$, Bugeaud's general three-logarithm bound (1.2), which only requires a nonzero form, gives
$$
 km\le 8c_1(1)^3\max(1,\log q)\,L\log\max(3,k,m),\qquad L=\log H .
$$
Indeed the modified heights are at most $2\log V,2\log W,\max(1,\log q)$, and $k\log V,m\log W\le L$. For distinct labels the logarithms of the two bases enter this bound as a product. All three numerical inequalities permit arbitrarily large distinct labels as $L$ grows. [Bugeaud, Theorem 1.1, (1.2)](https://arxiv.org/pdf/2209.00275#page=2)

Fix any finite set of primes $S$, and add the primes of $q$ to it. Choose distinct primes $t,t'$ outside $S$ and away from $qab$. For **any** distinct prime labels $r,s,u$ exceeding these primes and all primes of $S$, the following construction gives unbounded $H=C^u$ with the *same* $q,a,\delta$ and with $X,Y$ respectively $r$-th and $s$-th powers over every $\mathbb Z_\ell$ for $\ell\in S$. At $\ell\in S$ away from $q$ take $C\equiv0\bmod\ell$, making $X,Y$ units. At $\ell^v\Vert q$ require $aC^u+\delta\equiv\ell^{v+r}\bmod\ell^{v+r+1}$, giving $v_\ell(X)=r$ and $Y$ a unit. This prescribes a unit residue for $C^u$. Each of the three power maps is bijective on local units, including at $2$, since its prime exponent is coprime to $\ell(\ell-1)$. Finally impose $aC^u+\delta\equiv t\bmod t^2$ and $bC^u-\delta\equiv t'\bmod {t'}^2$ by the same unit argument. The Chinese remainder theorem gives an unbounded progression of positive $C$. Then $v_t(X)=v_{t'}(Y)=1$. These points have exactly one global perfect power. They prove that the determinant identities and prescribed finite local powers can coexist with large labels. On the original affine progression, before imposing the two valuation-one conditions, a $q$-only height bound when both summands are genuine integer powers remains open for distinct, unbounded exponents.

## The full congruence at two and the real sizes

Write $D=X+Y-H$, with $X=A^r,\ Y=B^s,\ H=C^u$ on pairwise coprime bases greater than one, and let $e_1\le e_2\le e_3$ be the sorted labels. The relaxed conditions
$$
 X,Y<H,\quad \min(X,Y)\le H/2\le\max(X,Y),\quad
 2|D|\le\min(X,Y),\quad 2^{k\beta+1}\mid D
$$
admit **unbounded** $e_1e_2/\log H$. Here $w^k$ is the even term and $\beta=v_2(w)$. For every sufficiently large prime $k$, there are examples with the even power on either side, three distinct prime labels, pairwise coprime squarefree bases, $\beta=1$, and both odd-base depths $v_2(a^2-1),v_2(b^2-1)$ exactly three. Along either construction
$$
 \frac{e_1e_2}{\sqrt{k}\log H}\longrightarrow\frac1{2\log 2},
 \qquad 0<\frac{|D|}{\min(X,Y)}<\frac1{4k}.
$$

**When the test forces equality.** Put $M=2^{k\beta}$. The even power is $M$ times an odd integer. Let $V$ be the sum of the odd terms when $H$ is even and their positive difference when a summand is even. Then $D=\pm(V-w^k)$, so $2M\mid D$ is equivalent to $V\equiv M\bmod 2M$, or $v_2(V)=k\beta$. This includes all placements and multiplicities. Under the size test, a nonzero multiple of $2M$ requires $\min(X,Y)\ge4M$. Below this threshold the test gives $D=0$ directly. The endpoint $\min(X,Y)=4M$ is impossible because the unique even term has valuation $k\beta$. In particular a pure dyadic even base forces equality here. These observations give no independent contradiction on an actual equality. [Lean valuation and size lemmas](../lean/ThreePowers.lean)

**Construction.** Fix a sign $\sigma\in\{1,-1\}$ and a sufficiently large prime $k$. In the construction $r,s$ denote the labels of the two odd terms in either placement. Put $h=\lceil\sqrt{k}\rceil$. Take primes
$$
 2^h<a<2^{h+1},\quad a\equiv5\bmod8,\qquad
 2^{2h}<b<2^{2h+1},\quad b\equiv-5\sigma\bmod8 .
$$
The prime number theorem in the fixed progressions modulo eight gives both. Thus both depths are three. Let $m=2^{k-1}$. Any integer $c\equiv5\bmod8$ satisfies $v_2(c^{2^j}-1)=j+2$ for $j\ge0$, by successive squaring. Its order modulo $2^{k+1}$ is $m$ and it generates the $m$ residues congruent to one modulo four. Apply this to $c=-\sigma b$. There is a unique class $s_0\bmod m$ such that
$$
 (-\sigma b)^{s_0}\equiv a(1+2^k)\pmod{2^{k+1}}.
$$
The right side is five modulo eight, so $s_0$ is odd. For primes $r\equiv1\bmod m$ and $s\equiv s_0\bmod m$, put $S=a^r$ and $Z=b^s$. Since $s$ is odd,
$$
 S+\sigma Z=a^r-(-\sigma b)^s\equiv -a\,2^k\equiv2^k\pmod{2^{k+1}}.
$$
This fixes the exact valuation before choosing the even base. [Lean generator and residue calculations](../lean/ThreePowers.lean)

For this fixed $k$, take $r>2^{k^2}$ arbitrarily large in its progression. Choose $s$ in its progression with
$$
 (1-1/(4k))\,\frac{r\log a}{\log b}<s<
 (1-1/(8k))\,\frac{r\log a}{\log b}.
$$
The interval has positive relative width for fixed $k$ and the residue is prime to $m$, so every sufficiently large eligible $r$ works. In particular $k<s<r$ and $S^{1-1/(4k)}<Z<S^{1-1/(8k)}$. Take $r$ large enough that $Z<S/8$. The progression modulus grows only after this choice has been justified for each $k$. [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.3](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf#page=5)

Choose a prime $Q$ such that $W=(2Q)^k$ lies in
$$
 S+\sigma Z+\frac{Z}{8k}<W<S+\sigma Z+\frac{Z}{4k}.
$$
To see existence, take the positive $k$-th roots of these endpoints and divide by two, giving an interval $(x_0,x_1)$ for $Q$. Both endpoints are of order $S^{1/k}$ for fixed $k$. By the mean value theorem its length is $\gg_k Z S^{1/k-1}\gg_k x_1^{3/4}$. Baker–Harman–Pintz give a prime in $[x-x^{0.525},x]$ for all sufficiently large $x$. Apply this at the midpoint. The prime exceeds $2,a,b$ for large $r$. For a deterministic choice, take the least eligible $a,b$ and then the first eligible $r$ admitting $s,Q$, searching each finite interval in order. The two size tests on $s$ are $S^{4k-1}<Z^{4k}$ and $Z^{8k}<S^{8k-1}$. Multiplication by $8k$ gives integer tests on $Q$. [Baker–Harman–Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1)

| $\sigma$ | $(X,Y,H)$ | Defect $D$ |
| --- | --- | --- |
| $+1$ | $(S,Z,W)$ | $-(W-S-Z)$ |
| $-1$ | $(W,Z,S)$ | $W-S+Z$ |

In both rows $0<|D|<Z/(4k)$ and $Z<H/2<X<H$. Also $W\equiv2^k\bmod 2^{k+1}$ since $Q$ is odd. The signed congruence above gives $2^{k+1}\mid D$. Exchanging $X,Y$ includes the other summand position. Write $L=\log H$. We have $L=\log S+O(1)$, $\log Z/L\to1$, and $\log b=2\sqrt{k}\log2+O(1)$. Thus $e_1e_2/L=ks/L=(k/\log b)(\log Z/L)$ gives the stated limit.

**Comparison on the same triples.** The least two labels and the odd-base depth enter the estimates of the preceding section with $E=3$, $e_3=r$, and $\log w\asymp L/k$. Their general upper bounds hold numerically: $(k/r)G\asymp\sqrt{k}$ and $(ks)^{3/2}=O(L^{3/2}k^{3/4})=o(L^2)$. Hu–Le's bound $r<6500(\log\max(a,b,w))^3$ also holds. The extra hypothesis $\log w\le\beta E$ fails.

For the prime-power estimates (7)–(8), write $T$ for the product of the two companion labels divided by $L$, and $t$ for $L$ divided by the product of their base logarithms. At each odd term $N$, $t\asymp T\asymp\sqrt{k}$. Its prime base exceeds $T^{1/4}$ and $\log(H/N)/L=O(1/k)$. In (8) this same loss applies at all cutoffs below the base. At or above it the right side exceeds one for large $k$. At $N=W$, $t\asymp T\asymp L/k$ and $Q>T^{1/4}$. At every cutoff $2\le y<Q$ the loss is $(\log(H/W)+k\log2)/L=O(1/t)$. Above or at $Q$ the right side of (8) again exceeds one. Thus all three terms satisfy both numerical comparisons. Since the bases are squarefree, $\tau(XYH)=(1+r)(1+s)(1+k)^2$. Its logarithm is $O(\log r+\log k)=o(\log\operatorname{rad}(XYH))$, since $\log Q\sim L/k$ and $r>2^{k^2}$. This passes both radical upper bounds in (5). The lower comparisons follow from the displayed exact divisor count, and both summand logarithms exceed $L/2$ for large $k$. [Prime-power and divisor bounds](BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary)

The smaller summand satisfies $Z/H\to0$, even though $\log Z/\log H\to1$. Here $s/r\to1/2$, while the progression for $r$ alone gives $r\ge1+2^{k-1}$. A fixed positive share for both summands or three comparable labels is a stricter test. The missing congruence is explicit here: $Q^k\nmid D$, since otherwise $2^{k+1}Q^k\mid D$ whereas $0<|D|<W$. Consequently these triples refute the relaxation and leave the exponent-product bound for exact addition open. [Full-precision record](../research/results/gaps.md#least-exponent-product-at-full-dyadic-precision) · [Exact-equality question](../research/results/gaps.md#least-exponent-product-against-height)

## A modular restriction on prime multiplicities

For a prime $p\ge5$ put $T=XYH$ and

$$
S_p=\prod_{\substack{\ell\ \mathrm{odd\ prime}\\p\nmid v_\ell(T)}}\ell .
$$

This product omits every prime whose multiplicity is divisible by $p$. For an integer $N\ge1$ let $\mu(N)=N\prod_{\ell\mid N}(1+1/\ell)$, and let $g^+(N)$ be the dimension of the weight-two newspace of trivial character at level $N$. Define

$$
K(N)=\max\left\{
 (1+\sqrt{\mu(N)/6})^{2g^+(N)},
 (1+\sqrt{\mu(\operatorname{lcm}(4,N))/6})^2\right\}.
$$

**Exclusion.** Suppose every prime of $S=S_p$ is $1\bmod12$. A primitive solution is impossible if

$$
p>\max\{5,K(S),K(2S),K(8S)\}.
$$

The number and size of the primes allowed to divide the bases are unrestricted. The threshold depends on $S$. For example, fix any product of distinct primes $1\bmod12$ and an auxiliary prime above its threshold. The result excludes equality if precisely these odd primes have multiplicity indivisible by $p$, irrespective of the primes occurring to multiples of $p$.

**Level lowering.** Extract $p$th powers from the three signed terms of $X+Y-H=0$, leaving coefficients whose prime multiplicities are the remainders modulo $p$. Their product is $p$th-power-free and prime to $p$, since $K(8S)\ge(1+\sqrt{2S})^2>S$. Permute the terms and choose the overall sign to put the even term second and the first term at $-1\bmod4$. Kraus’s Frey curve has full rational 2-torsion, with an irreducible residual representation of weight two. Its level is $8S$ for $v_2(T)=3$. For $v_2(T)\ge4$ it is $S$ when $v_2(T)\equiv4\bmod p$, and $2S$ otherwise. These alternatives cover every primitive Beal equality. Modularity over $\mathbb Q$ and Kraus’s Theorem 4 then produce an elliptic curve with full rational 2-torsion of exactly this lowered conductor if $p>K(N)$. [Kraus, Theorem 4 and §4, Lemmas 2–5](https://doi.org/10.4153/CJM-1997-056-2) · [Breuil–Conrad–Diamond–Taylor](https://math.stanford.edu/~conrad/papers/tswfinal.pdf)

**Why all three conductors are impossible.** Order the three rational roots in a split cubic model of a putative curve. Scale their adjacent distances to positive coprime integers $a,b$, with third distance $a+b$. Its twist-invariant

$$
j=\frac{2^8(a^2+ab+b^2)^3}{(ab(a+b))^2}
$$

has negative valuation at every odd prime of $ab(a+b)$. Each such prime must divide the conductor and hence is $1\bmod12$. The two odd distances are therefore $1\bmod12$. Their difference is divisible by 3, whereas the even distance is prime to 3. Their sum must be the even distance, which is $2\bmod4$. [Lean congruence proof](../lean/ThreePowers.lean)

In a rational model the common scale of the distances, modulo squares in $\mathbb Q_2$, is a unit or twice a unit. Absorb the unit into the distances and translate an endpoint of the even distance to zero. The model is $y^2=x(x-u)(x+v)$ with $v_2(u)=0$, $v_2(v)=1$, or its twist by 2. The unit case has $v_2(\Delta)=6$, $a_6=0$ and $b_8=-u^2v^2$ of valuation two. The singular point is the origin, so Tate’s algorithm gives type III and conductor exponent $6-1=5$. In the twice-unit case the coefficients are $a_2=2(v-u)$, $a_4=-4uv$, $a_1=a_3=a_6=0$, so $v_2(a_2)=1$, $v_2(a_4)=3$ and $v_2(\Delta)=12$. The auxiliary cubic is $Z^2(Z+1)$, with double root zero. The first quadratic is $Z^2$, and the next is $Z^2+Z$ with distinct roots. This is type $I_2^*$ with conductor exponent $12-2-4=6$. The three lowered levels have exponents $0,1,3$ at 2. This proves the exclusion. [Cremona, Tate’s algorithm, §3.2, steps 18–64](https://wstein.org/edu/Fall2003/252/references/cremona-algs/Cremona-Algorithms_for_modular_elliptic_curves.pdf)

There are also small-level exclusions with no size threshold. **For every $p\ge5$, $S_p=1$ is impossible**, since the weight-two spaces at $1,2,8$ vanish. If $p\ge5$, $p\ne7$ and $S_p=7$, a solution requires $v_2(T)=3$. Indeed for $16\mid T$ the possible levels are $7,14$. Only level 14 has a weight-two form. It has dimension one, with $a_3=-2$. At 3 the original curve either has good reduction with $a_3=0$ (full rational 2-torsion and the Hasse bound), or has multiplicative reduction removed on lowering, giving trace $\pm4\bmod p$. Neither is $-2\bmod p$ for $p\ge5$. At the boundary $1+7=8$ gives a full-2-torsion Frey curve of conductor 56 and lowered level 56 for $p\ne7$, $p\ge5$. Its terms fail the Beal power hypotheses. [Kraus, §3 and Appendix I](https://doi.org/10.4153/CJM-1997-056-2) · [Level 14 newform and Fourier coefficients](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/14/2/a/a/)

PARI/GP 2.15.4 independently returned the predicted Kodaira symbol and conductor exponent in 1,024 models. Evaluate `elllocalred(ellinit([0,t*(v-u),0,-t^2*u*v,0]),2)` for $t=1,2$, $u=1,3,\ldots,63$, $v=2,6,\ldots,62$. The first two entries are $[5,3]$ and $[6,-6]$ respectively. The weight-two dimensions were $0,0,0,0,1$ at $1,2,7,8,14$, the level-14 coefficient was $-2$, and $y^2=x(x+1)(x+8)$ had conductor 56. The two valuation cases above give the proof for arbitrary root distances.

## A test at a surviving signature

At $(3,4,11)$, for **every fixed modulus $M$**, there are infinitely many pairwise coprime squarefree bases $A,B,C=2q$ for which

$$
0<H-A^3-B^4=o(H),\qquad M\mid H-A^3-B^4,\qquad H=C^{11}.
$$

One can require $A,B,q$ prime, $A,B\equiv3\bmod4$, and $A^3/H,B^4/H\longrightarrow1/2$. To construct them, write $M=2^iM_o$ with $M_o$ odd and put $j=\max(i,2)$. Modulo $M_o$, take residues $A=2^{40}, B=2^{30}, q=2^{10}$, using $2^{120}+2^{120}=2^{121}$. Modulo $2^j$, take $q=1$, $B=-1$ and $A^3=2^{11}-1$. Cubing is an automorphism on the odd units, and $A\equiv-1\bmod4$. The Chinese remainder theorem gives three invertible residue classes. Take unbounded primes $q$ in their class. For each $q$, take primes $A,B$ in their classes immediately below $(H/2)^{1/3},(H/2)^{1/4}$ respectively. The prime number theorem in each fixed progression gives the two limits. The three primes are eventually distinct by their different growth rates. [Prime number theorem for arithmetic progressions, Bennett et al., §1](https://personal.math.ubc.ca/~gerg/papers/downloads/EBPAP.pdf)

Here $\log R/\log H\to89/132$, so $H/(2^{16}R^{7/6})\to\infty$. The real and 2-adic height bound allows these bases since $P$ grows quadratically in $\log H$ and $h=1$. For every auxiliary $p\ge5$, both $A$ and $B$ divide $S_p$ with original multiplicities 3 and 4, and neither prime is $1\bmod12$. Thus these bases evade both modular exclusions above as well. For $M=3840$ one exact witness is

$$
(A,B,C)=(384736270591,\ 488487679,\ 1538),\qquad
0<10000(H-A^3-B^4)<H .
$$

The positive gap here is eventually smaller than $q^{11}=H/2^{11}$, so the divisibility $q^{11}\mid A^3+B^4$ required by the exact equality fails. [Exact witness checks](../scripts/verify_full_support.py)

### Testing the primes of the right base

Fix distinct reduced exponents $r,s,u$ with $r$ odd, a modulus $M\ge1$, and any squarefree odd $D$ coprime to $r$. Put $d=\max(r,s)$. For any $k\ge1$ with $2d(k+1)<u$, there are arbitrarily large primes $q$ and pairwise coprime squarefree $A,B,C=2Dq$ such that, writing $H=C^u$ and $\delta=H-A^r-B^s$,

$$
0<\delta=o(H),\qquad M\mid\delta,\qquad
\gcd(A^r+B^s,H)=(2D)^u q^k .
$$

Thus **every prime of $2D$ occurs in the sum to the full required multiplicity $u$**, and the remaining prime $q$ occurs to multiplicity exactly $k$. All three exponents may be arbitrarily large. With the left exponents fixed, $k/u$ can approach $1/(2d)$ as the right exponent increases. The number of primes tested to full precision is unrestricted.

**Residues.** Write $M_0$ for the part of $\operatorname{lcm}(M,21)$ coprime to $2D$. At $M_0$ put $l=\operatorname{lcm}(r,s)$ and choose $v>0$ with $lv\equiv-1\bmod u$. Take $A=2^{lv/r}$, $B=2^{lv/s}$ and $q=2^{(lv+1)/u-1}D^{-1}$ in this residue ring. Then $A^r+B^s\equiv(2Dq)^u$. For each prime $\ell\mid2D$ use the modulus $\ell^{j_\ell}$ with $j_\ell=\max(u+1,v_\ell(M))$. Take $q\equiv-1$ at 2 and $q\equiv1$ at each odd $\ell\mid D$. Put $B\equiv1$ and lift $A\equiv-1\bmod\ell$ to a solution of $A^r\equiv(2Dq)^u-1\bmod\ell^{j_\ell}$. Hensel’s lemma applies since $\ell\nmid r$. This forces $v_\ell(A^r+B^s)=u$ and $A,q\equiv3\bmod4$.

Let $F=M_0\prod_{\ell\mid 2D}\ell^{j_\ell}$. Dirichlet’s theorem supplies unbounded primes $q\nmid r$ in the specified class modulo $F$. At this growing prime take $A\equiv-1+q^k$, $B\equiv1\bmod q^{k+1}$. Expansion gives $A^r+B^s\equiv r q^k\bmod q^{k+1}$, so its valuation is exactly $k$. All prescribed classes for $A,B$ are units modulo $m=Fq^{k+1}$. [Lean proof of the exact divisibility](../lean/ThreePowers.lean) · [Dirichlet’s theorem](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec18.pdf)

**Finding squarefree, coprime representatives.** Put $X=(H/2)^{1/r}$, $Y=(H/2)^{1/s}$. Use the intervals $[X-X/\log H,X)$ and $[Y-Y/\log H,Y)$ in the two required progressions modulo $m$. Their counts are $N_A=X/(m\log H)+O(1)$ and $N_B=Y/(m\log H)+O(1)$. Since $k+1<u/(2d)$, $m(\log H)^2=o(\sqrt{\min(X,Y)})$ as $q\to\infty$.

For a prime $\ell\nmid m$, the fraction of first coordinates divisible by $\ell^2$ is at most $1/\ell^2+1/N_A$. The corresponding count for the second coordinate uses $N_B$. The fraction of pairs with both coordinates divisible by $\ell$ is at most $(1/\ell+1/N_A)(1/\ell+1/N_B)$. Primes of $m$ divide neither coordinate. Summing shows that the total fraction discarded is at most

$$
3\sum_{\ell\ {\rm odd\ prime}}\ell^{-2}
+O\left(\frac{\sqrt X}{N_A}+\frac{\sqrt Y}{N_B}
+\log H\left(\frac1{N_A}+\frac1{N_B}\right)
+\frac{\min(X,Y)}{N_A N_B}\right).
$$

The error tends to zero by the bound on $m$. The sum over all odd integers $2i+1\ge3$ is less than $\sum_{i\ge1}1/(4i(i+1))=1/4$, so a positive proportion of pairs remain. They give the stated real gap. The prime divisors of $2Dq$ already divide $m$, proving pairwise coprimality of the bases and the gcd formula.

The height bound allows these pairs since $P\sim(\log H)^2/(rs)$ and $v_2(C)=1$. The squarefree $A\equiv3\bmod4$ has a prime divisor $\lambda\equiv3\bmod4$ greater than 7, since $A$ is prime to 3 and 7. Both $\lambda$ and $q$ are $3\bmod4$ and occur in the product of the three powers with coprime multiplicities $r,u$. At least one survives in $S_p$ for every auxiliary $p$, so neither modular exclusion applies.

For instance, at $(r,s,u)=(3,4,17)$ with $D=1$, $q=30319$, the verifier checks a squarefree pair with $0<250\delta<H$, $84\mid\delta$ and $\gcd(A^3+B^4,H)=2^{17}q$. The missing step is to control divisibility by the *entire* $C^u$ at the same sizes of $A$ and $B$. [Exact factorizations and checks](../scripts/verify_full_support.py) · [Height estimate sufficient for full Beal](FullConjecture.md#a-height-estimate-that-would-suffice)

## Testing the full modulus

Write $N=C^u$ and $[x]_N$ for the least nonnegative residue. For **distinct** reduced left exponents, interchange the summands so that $r$ is odd. Then for each $C>1$ a primitive solution exists **if and only if** there is a unit $z\bmod N$ satisfying both

$$
[-z^s]_N<N^{1/r},\qquad [z^r]_N<N^{1/s}.
$$

Indeed $(-A)^r=B^s$ in the unit group modulo $N$. For $ir+js=1$, the unique common parameter is $z=B^i(-A)^j$ and it satisfies $z^s=-A,\ z^r=B$. Conversely the two residues are positive and their powers sum to a positive multiple of $N$ strictly below $2N$, hence to $N$. They are units, which gives primitivity. For **equal** left exponents $r=s=e$, the corresponding test is whether there are units $\tau,b\bmod N$ with $\tau^e=-1$ and $[\tau b]_N,[b]_N<N^{1/e}$. Here $\tau=A/B$. This covers all reduced signatures, including two fourth powers. [Lean proofs of both criteria](../lean/ThreePowers.lean) · [Reduction to these exponents](../lean/Beal.lean)

A first attempt to exclude a short pair is to write $x\equiv zy\bmod N$ with $y>0$. If $x\ge0$, then $x^s+A y^s$ is a positive multiple of $N$. If $x<0$, then $|x|^r+B y^r$ is a positive multiple of $N$. To force a contradiction by size, a lattice-vector argument must therefore reach one of the two regions where the respective sum is below $N$. The regions have areas at most $N^{2/s}$ and $N^{2/r}$, while the lattice $x\equiv zy\bmod N$ has determinant $N$. Their total area is $O(N^{2/3})$. The usual area criterion cannot supply the needed vector. Existing small-box bounds over a prime field also concern a different modulus and bound counts, whereas this test needs zero. For example $N=71^2$, $r=3$, $s=7$, $z=1256$ gives $[-z^7]_N=17$ and $[z^3]_N=2$ via $17^3+2^7=71^2$. Any emptiness argument must use more than the fact that the modulus is a prime power. [Cilleruelo–Shparlinski–Zumalacárregui, §5](https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/2012/0019/0002/MRL-2012-0019-0002-a006.pdf)

### Which residues lift to the full modulus?

Take distinct reduced $r,s$, with $r$ odd. Set $m=C^{\lceil u/2\rceil}$ and $n=C^{\lfloor u/2\rfloor}$, so $N=mn$ and $n\mid m$. Represent a unit modulo $m$ by $0<z_0<m$ and put $a=[-z_0^s]_m$, $b=[z_0^r]_m$. An eligible lift must keep these exact integers since $N^{1/r},N^{1/s}\le m$. Suppose they meet the two strict size bounds. Define

$$
e_a=(z_0^s+a)/m,\qquad e_b=(z_0^r-b)/m,\qquad
D=r z_0^{r-1} e_a-s z_0^{s-1}e_b\pmod n .
$$

**There is exactly one eligible lift if $D=0$ and none otherwise.** Indeed $z=z_0+mt$ must satisfy $s z_0^{s-1}t=-e_a$ and $r z_0^{r-1}t=-e_b$ modulo $n$. Higher terms vanish since $n\mid m$. The two coefficients generate the unit ideal modulo $n$ because $z_0$ is a unit and $\gcd(r,s)=1$. Bézout's identity then gives the unique common $t\bmod n$ precisely when the displayed determinant vanishes.

At $(r,s,u)=(3,4,11)$, $C=5$, the lower residue $z_0=284\bmod15625$ gives $a=289$, $b=54$, both in range. Its determinant is $304\bmod3125$, excluding every lift. At the square-modulus boundary $N=71^2$ the determinant vanishes and $z_0=49$ has unique lift $49+17\cdot71=1256$.

The determinant can also vanish at a genuine cube if the size bounds are dropped. For $C=6$, $u=r=3$, $s=4$ and $z_0=5\bmod36$, the two least residues are $23,17$. Neither derivative is invertible modulo 6. The two sets of permissible $t$ are $\{0,3\}$ and $\{1,3,5\}$, so $z=113\bmod216$ is the unique common lift. The bases are coprime and both powers exceed 216. This example and the square-modulus example test the two missing hypotheses independently.

Expanding $a=-z_0^s+me_a$ and $b=z_0^r-me_b$ also shows

$$
\frac{a^r+b^s}{m}\equiv z_0^{(r-1)(s-1)}D\pmod n.
$$

Thus the determinant detects exactly the remaining divisibility of the actual sum. A general proof along this route needs a nonvanishing argument using $u\ge3$ for every lower residue in range. The linear lift alone supplies no such implication. [Exact checks for both determinants](../scripts/verify_full_support.py)
