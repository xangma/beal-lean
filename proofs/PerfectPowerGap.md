# An effective upper bound when the gap is a perfect power

Let $A^r+B^s=C^u=H$ be a primitive positive integer equality with $r,s,u\ge3$. Write $R=\operatorname{rad}C$, the product of the distinct primes dividing $C$. The bases are pairwise coprime. They exceed one by Mihăilescu's theorem, since the only consecutive nontrivial powers are 8 and 9, and 9 has no exponent at least three. [Mihăilescu](https://doi.org/10.1515/crll.2004.048)

* For every fixed $r\ge3$ there is an explicit $L_r(R)$ such that $\log H\le L_r(R)$. This includes **comparable summands**, arbitrary outside bases, all $s,u$, and every multiplicity at every prime of $C$.
* For every fixed rational $0<\delta<1$ there is an explicit $U(R,\delta)$ such that $B^s\le H^{1-\delta}$ implies $\log H\le U(R,\delta)$ with **all three exponents free**. In particular, at the square-root threshold the exceptional $u$ at any given $C$ satisfy $u\le U(R,1/2)/\log C$.

Both statements also apply if the primes of $C$ are drawn from a prescribed finite set. The functions below increase on enlarging the support. Apply the proof to the actual prime divisors first, since inverting additional primes could make $B$ a unit. For the first statement it suffices that either outside exponent has a specified divisor $r\ge3$, by exchanging summands as needed and absorbing the quotient into the base. In particular it applies at every size when either summand is a cube or a fourth power.

## Bounding the height from the right base

Write $H=WD^r$ by dividing every $v_\ell(H)$ by $r$, putting the quotient in the exponent of $D$ and the remainder in that of $W$. Thus $1\le W\le R^{r-1}$. Over $\mathbb Q$ take $S=\{\infty\}\cup\{\ell:\ell\mid R\}$ and $x=A/D$. Then

$$
 f(x)=D^{-r}B^s,\qquad f(T)=W-T^r. \tag{1}
$$

Primitivity makes $A/D$ a reduced fraction and $B$ a nonunit of $\mathbb Z[1/R]$. The multiplier $D^{-r}$ is an $S$-unit of $S$-norm one for every $D$. The polynomial has $r$ simple roots, and its multiplicative coefficient height is $W$. These facts bound the exponent in (1) before any height bound for $D$ is available.

Put $t=1+\omega(R)$ and $P=\max_{\ell\mid R}\ell$. The following integer bounds suffice.

$$
\begin{aligned}
 J&=4^{12r^2t}(10r^2t)^{38rt}R^{12r(r-1)}P^{r^2+3rt}, & M&=2J^2,\\
 T&=(6rt)^{14M^3r^3t}R^{8(r-1)M^2r^3+3M^2r^2}, &
 L_r(R)&=(r-1)\log R+rT .
\end{aligned} \tag{2}
$$

In Theorem 2.2 of Bérczes et al., the degree of the number field and its absolute discriminant are both one. Their $P_S=P$, $Q_S=R$, and $\log^* N_S(D^{-r})=1$. Bounding $\log^*P$ by $P$ gives $s\le 2J\log J\le M$. In Theorem 2.1(ii) the root multiplicity parameters all equal $s\ge3$. Substituting in (2.9) gives $h(x)=\log\max(A,D)\le T$. Hence $\log H=\log W+r\log D\le L_r(R)$. The constants involve only rational prime data. [Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, Theorems 2.1(ii) and 2.2](https://arxiv.org/pdf/2310.09704#page=4)

## A height cutoff from any one base

Here write $R_{\rm all}=\operatorname{rad}(ABC)$. Choose **any** of the three terms $N=U^a$, and write the other two as $V^k,Y^m$. The chosen term may be either summand or the right-hand power. Put $\rho=\operatorname{rad}(U)$, $t=1+\omega(\rho)$ and $P=\max_{\ell\mid\rho}\ell$. All bases exceed one. For $B_0\ge2$ let $L$ be the product of the primes $\le B_0$ and $t_0=1+\omega(L)$.

**Theorem.** If $H^{103}\le R_{\rm all}^{156}$ and $P\le B_0$, then

$$
 H\le F(B_0)=\max\!\left\{L^{13},\ (1+L^2)\,3^{\,3(18t_0)^{10206t_0}L^{4131}}\right\}.
$$

This holds at any height, for arbitrary multiplicities and all integer labels at least three. In particular one can take $B_0$ to be the least of the largest prime divisors of the three bases. If at least one of the two companion labels exceeds three, the much smaller bound $H<\rho^{13}$ holds.

Indeed $R_{\rm all}\le\rho VY$. Both companion powers are at most $H$ and at least one is strictly smaller, so $VY<H^{1/k+1/m}$. If $\max(k,m)\ge4$, their reciprocal sum is at most $7/12$. Thus $H^{103/156}\le R_{\rm all}<\rho H^{7/12}$. The difference $103/156-7/12=1/13$ proves the strict bound. The only remaining placement has $k=m=3$, even when the exponent on $U$ is arbitrarily large. [Radical partition for reduced labels](ReciprocalRadical.md#the-partition)

**Signed equation.** Divide each valuation of $N$ by $k$ with remainder to obtain $N=WD^k$, where $1\le W\le\rho^{k-1}$ and every prime of $D$ divides $U$. Write $Y^m=\epsilon N+\eta V^k$. When $H$ is $N$, $V^k$ or $Y^m$, respectively, $(\epsilon,\eta)$ is $(+1,-1)$, $(-1,+1)$ or $(+1,+1)$. These signs belong to the coefficients, including for an even label. With $S=\{\infty\}\cup\{\ell:\ell\mid U\}$ over $\mathbb Q$, take

$$
 x=V/D,\qquad f(T)=\epsilon W+\eta T^k,\qquad f(x)=D^{-k}Y^m.
$$

Primitivity makes $x$ reduced. Every prime divisor of $Y>1$ lies outside $S$, so $Y$ is a nonunit. The multiplier $D^{-k}$ is an $S$-unit of $S$-norm one, also when $D=1$. The polynomial has $k$ simple roots since $W\ne0$, and its multiplicative coefficient height is $W$. Every root multiplicity parameter in Theorem 2.1(ii) is $m\ge3$. The field degree and absolute discriminant are one, $Q_S=\rho$ and $|S|=t$. Substitution into (2.9) gives

$$
 \log\max(V,D)=h(x)\le T(k,m;\rho,t)
 :=(6kt)^{14m^3 k^3t}\rho^{8(k-1)m^2 k^3+3m^2k^2}.
$$

The original height satisfies $H\le N+V^k\le(1+W)\max(V,D)^k$ in all three placements. For $k=m=3$ the bound for $h(x)$ is $(18t)^{10206t}\rho^{4131}$. Using $\exp(1)<3$, $\rho\mid L$ and $t\le t_0$ proves the asserted $F$. Only the constants are enlarged to the full set of primes $\le B_0$. Inverting all those primes at the outset could turn $Y$ into a unit. [Bérczes et al., Theorem 2.1(ii), (2.9)](https://arxiv.org/pdf/2310.09704#page=4)

**Bounded median.** For any fixed integer $K\ge3$, suppose the median label is at most $K$, with arbitrary $R_{\rm all}$. Whichever base supplies $U$, one can choose a companion with $3\le k\le K$. Theorem 2.2 applies to the same $f,x,Y$ since $Y\ne0$ is a nonunit. Substituting $r=k$, $R=\rho$ in (2) above yields $m\le2J\log J\le M$. This uses $P_S=P$, $\log^*P\le P$ and $\log^*N_S(D^{-k})=1$. Write $M_K(L)$ for $M$ in (2) with $r=K$, $R=L$, $t=t_0$ and $P$ the largest prime of $L$. Monotonicity gives the integer bound

$$
 H\le (1+L^{K-1})\,3^{\,K T(K,M_K(L);L,t_0)}.
$$

This extends the fixed-degree right-base estimate to a smooth summand with an odd companion of bounded degree, including comparable summands. For each fixed prime cutoff the indicated ranges are effectively searchable, since every label is at most $\log_2 H$. An unbounded sequence of radical exceptions would require the largest prime of **each** base to tend to infinity with $H$. Whether such exceptions exist remains open. [Bérczes et al., Theorem 2.2](https://arxiv.org/pdf/2310.09704#page=5) · [Earlier square-companion bound](ExponentGap.md#using-the-primes-of-the-other-summands)

## A Catalan cutoff when both companion exponents vary

Choose any term $N=U^a$ of a primitive positive three-power equality of height $H$, and denote the other two by $V^k,Y^m$. The reduced labels independently range over $4$ and the odd primes. Put $\rho=\operatorname{rad}(U)$ and $b=\gcd_{\ell\mid U}v_\ell(N)=a\gcd_{\ell\mid U}v_\ell(U)$. For positive indices $i,j$ write
$$
 n=\operatorname{lcm}(i,j),\qquad d(i,j)=\frac{n}{\gcd(n,b)}.
$$

**Theorem.** For integers $B_0\ge2,D_0\ge1$, if every prime of $U$ is at most $B_0$ and $d(k,m)\le D_0$, then $H$ has an effective bound depending only on $B_0,D_0$. The bound also works with each $4$ replaced by $2$ in the degree condition. In particular, if $N$ is both a $k$-th and an $m$-th power, the cutoff depends only on $B_0$. This permits three independently large distinct prime labels, for example under the base condition $U=T^{km}$ with $T$ supported on primes at most $B_0$. The other bases have unrestricted support and multiplicities. There is no radical or balance condition.

**Exact field.** Put $x=V/N^{1/k}$ and $y=Y/N^{1/m}$ using positive real roots. Their joint field is $\mathbb Q(\theta)$ for $\theta=N^{1/n}$ and $n=\operatorname{lcm}(k,m)$, since $n/k,n/m$ are coprime and Bézout recovers $\theta$ from its two powers. With $g=\gcd(n,b)$ and $d=n/g$, the generator satisfies $\theta^d=N^{1/g}\in\mathbb Z$, so the degree is at most $d$. Conversely, let a number field of degree $D$ contain any roots of the prescribed ratios, even allowing signs and other choices of conjugates. Taking norms of the $k$-th and $m$-th powers and then valuations at each $\ell\mid U$ gives
$$
 k\mid Dv_\ell(N),\qquad m\mid Dv_\ell(N).
$$
Here primitivity gives $v_\ell(V)=v_\ell(Y)=0$. These divisibilities together are equivalent to $n\mid Db$, hence to $d\mid D$. The positive roots attain this minimum. This argument applies to the two prime indices used below as well.

**Signs and height.** When $N=H$ the equation is $x^k+y^m=1$. When $N$ is a summand, order the companions with the larger first to get $x^k-y^m=1$. Koymans's equation (4.1) includes both signs. All bases exceed one by the unit-case argument above. Each rational ratio has reduced denominator $N>1$, so its roots are nonzero and nontorsion. They are integral outside the places over $U$ and have negative valuation at **every** finite place over $U$. The absolute logarithmic height gives the exact recovery
$$
 k h(x)=\log\max(V^k,N),\qquad m h(y)=\log\max(Y^m,N),
 \qquad \log H=\max\{k h(x),m h(y)\}.
$$

Keep each odd companion label and replace a fourth power by the square of its squared base. Denote the resulting prime indices by $p,q$ and the normalized roots by $x'=x^{k/p},y'=y^{m/q}$. The same height identity holds with $p,q,x',y'$. If $k=m=4$, the bounded-median theorem above already gives its explicit cutoff with median bound four. In every other case $pq>4$ as required by (4.1). The height bound (1.3) of Koymans's Theorem 1.1 is stated for prime indices. [Koymans, Theorem 1.1](https://arxiv.org/html/1610.06440v1#S1) · [Equation (4.1) and its hypotheses](https://arxiv.org/html/1610.06440v1#S4)

**Uniform constants for bounded degree.** Now take $n=\operatorname{lcm}(p,q)$, $g=\gcd(n,b)$, $d=d(p,q)$ and $K=\mathbb Q(x',y')$. In $N^{1/g}$ reduce each prime multiplicity modulo $d$ to obtain $W\le\rho^{d-1}$. Removing the resulting rational $d$-th power gives $K=\mathbb Q(W^{1/d})$. The degree calculation makes $T^d-W$ its minimal polynomial. Hence $|D_K|\le d^d\rho^{(d-1)^2}$ by the polynomial discriminant. Since $W>0$, there are $\lfloor d/2\rfloor+1$ archimedean places, including when $d=1$. Use all these places and all primes above $U$ for $S$. Writing $s=|S|$, $P=\max(2,\max_{\mathfrak p\in S_f}N\mathfrak p)$ and $Q=\prod_{\mathfrak p\in S_f}N\mathfrak p$, we get
$$
 s\le \lfloor d/2\rfloor+1+d\omega(U),\qquad
 P\le B_0^d,\qquad Q\le\rho^d.
$$
For the last bound use $\sum_{\mathfrak p\mid\ell}f_{\mathfrak p}\le d$. Primes of $d$ away from $U$ can affect the discriminant and need not be inverted.

For an effective absolute constant $c\ge1$, Koymans's (1.2)–(1.3) give $\max(p,q)<C_1$ and $\max(h(x'),h(y'))<C_2$, where
$$
 C_1=(P^2s)^{cPs}|D_K|^{6P}P^{P^2},\qquad
 C_2=(C_1s)^{C_1^6}(|D_K|Q)^{C_1^4}.
$$
Thus $\log H<C_1 C_2$. In these increasing expressions use the displayed upper bounds with $d=D_0$, $\omega(U)$ replaced by $\pi(B_0)$ and $\rho$ by the product of the primes at most $B_0$. The maximum of $\lceil\exp(C_1 C_2)\rceil$ so obtained and the earlier fourth-power cutoff is a computable function. Since the prime-index root field is a subfield of the original one, $d(p,q)\mid d(k,m)$. All bases and labels below the cutoff can be searched in principle. Its numerical value has not been evaluated. [Koymans, *The Catalan equation*](https://doi.org/10.1016/j.indag.2016.08.001)

**Coverage and obstruction.** One bounded companion label already suffices in the earlier signed polynomial argument. If both companion primes exceed $\max(4,D_0)$, each must divide $b$ for $d(k,m)\le D_0$, since any prime dividing $n$ and missing from $b$ divides $d(k,m)$. Thus for two distinct such primes the bounded-degree test covers exactly $km\mid b$, when the joint field is rational. Repeated odd companion labels $k=m=t$ also satisfy $t<P(U)$ from the original equality, where $P(U)$ is the largest prime of $U$. Order the coprime bases with $V>Y$. In the sum case a primitive prime divisor of $V^{2t}-Y^{2t}$ gives $V/Y$ order $2t$ modulo that prime, so the prime divides $V^t+Y^t=N$. In the difference case a primitive prime divisor of $V^t-Y^t=N$ gives $V/Y$ order $t$. Both exceed one, so the Bang–Zsigmondy exceptions do not occur. The bounded-companion estimate then applies. [Common-exponent factorization](OddOrderDescent.md#where-the-test-stops)

For distinct odd prime labels $a,k,m$, a single prime occurring once in $U$ already gives $b=a$ and $d(k,m)=km$. In particular, take the field calculation at $U=2$. Then $K=\mathbb Q(2^{1/(km)})$, $d=km$, $P=Q=2$ and $s=(d+3)/2$. The polynomial $T^d-2$ is Eisenstein at two. In its local power basis the nonzero terms $c_j2^{j/d}$ for $0\le j<d$ have distinct valuation classes modulo $\mathbb Z$, so their sum is integral precisely when all $c_j\in\mathbb Z_2$. Thus the power basis is maximal there and $v_2(D_K)=d-1$ by its discriminant, as $d$ is odd. The factor $|D_K|^{6P}$ alone is at least $2^{12(d-1)}$. For arbitrarily large $k$, Bertrand's postulate permits primes $k<m<2k$ and $2km<a<4km$. Then even $\log N<4d\log 2$ fits the numerical bounds. For any odd $V>1$ with $V^k<N-1$, the positive odd integer $N-V^k$ has an $m$-th root in $\mathbb Z_2$ by Hensel at $1$, and a positive real root. This checks the field cost and the condition at the denominator prime. A global integer $m$-th root would still have to be proved or excluded.

Consequently the cutoff still depends on $d$ for the unrestricted question. Eliminating that dependence would need a bound on the uncancelled degree at this same smooth base, or an estimate uniform in that degree for points whose two powers are rational with common denominator $N$. If the primes of all three bases grow, even the rational-field bound varies with their support. [Lean checks of the valuation criterion and the uncancelled prime](../lean/ThreePowers.lean)

## Prime growth in each base on the radical exceptions

Suppose $H^{103}\le\operatorname{rad}(ABC)^{156}$ in a primitive positive equality with all labels at least three. Choose any base $U$, put $P=\max_{\ell\mid U}\ell$ and $w=\omega(U)$, and write $\log_j$ for the $j$-fold natural logarithm. There is an effectively computable absolute $D\ge2$ such that

$$
 \log H\ \le\ D^w\left(P\prod_{\ell\mid U}\log\ell\right)^2. \tag{P1}
$$

In particular the proposed bound $\log_2 H\le K[\log(2P)+(1+w)\log(2+\log P)]$ holds at every height with $K=2+\log D/\log2$. This follows by taking a logarithm in (P1) and using $\log(2+\log P)\ge\log2$. All three bases satisfy the same bound with their own primes and the same constant.

**The two placements of the cubic form.** If both companion labels are three, the chosen term $N=U^a$ is a value of $F(X,Y)=X^3+Y^3$ at a primitive integer pair. For $N=H$ the pair is the two positive cube roots. For $N$ a summand, write $H=x^3$ and the other summand as $y^3$. Then $N=F(x,-y)=(x-y)(x^2+xy+y^2)>x^2$ since $x>y>0$ are integers. Thus $H^{2/3}\le N\le H$ in both placements. Primitivity gives coprime roots, and $N$ and $U$ have precisely the same prime divisors with any $a\ge3$. For this chosen base the estimates below hold with either radical inequality.

Over $\mathbb Q(\zeta_3)$ the factors are $X+Y$, $X+\zeta_3Y$ and $X+\zeta_3^2Y$. Their slopes give splitting degree $d=2$. Any two are independent, and their unique relation up to scale has three nonzero coefficients. Thus their graph is connected and has rank-two span, as required in (2.12)–(2.13). For $N\ge C_6(F)$, Corollary 7.1 gives $\log N<(P(\log P)^{2w})^2$. Its two alternatives give $P>(\log N)^{1/6}$ for $w\le\log P/\log_2 P$, and $P>C_5(F)\log_2 N\log_3 N/\log_4 N$ otherwise. The constants are effective for this one fixed form. Taking $H\ge C_6(F)^{3/2}$ and enlarging the threshold for the iterated logarithms suffices in both placements. [Bugeaud–Evertse–Győry, Corollary 7.1](https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=34)

To retain the dependence on $w$ also at small heights, take $S$ to be the prime divisors of $N$ in Theorem 2.10. The $S$-part is all of $N$. Formula (2.14) gives $\log N\le(\log\kappa_6)c_3^w(P\prod_{\ell\mid U}\log\ell)^2$. Together with $\log H\le(3/2)\log N$, this proves (P1) in the cube case. If either companion label exceeds three, the preceding theorem gives $\log H<13\log\operatorname{rad}(U)\le13w\log P\le13P^2$. The product of the $\log\ell$ is at least $\log 2$, since every factor other than $\log 2$ exceeds one. In both cases one may take

$$
 D=\max\{2,\;13/(\log2)^2,\;\max(1,c_3)\max(1,\tfrac32\log\max(e,\kappa_6))\}.
$$

The published constants are effective and need no input from the other bases or exponents. [Bugeaud–Evertse–Győry, Theorem 2.10](https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=12)

**Unrestricted number of primes.** For every $0<c<1/2$ and all $H$ above an effectively computable threshold depending only on $c$, every base satisfies

$$
 P>c\,\frac{\log_2 H\,\log_3 H}{\log_4 H}. \tag{P2}
$$

To see the coefficient, put $L=\log_2 H$ and $g(v)=v\log_2 v/\log v$ for $v\ge e^e$. By (P1) and the bound $\pi(P)<(P/\log P)(1+3/(2\log P))$, for $P\ge e^e$ we have

$$
 \frac{L}{g(P)}\le
 \frac{2(\log P)^2}{P\log_2 P}
 +\left(1+\frac{3}{2\log P}\right)
  \left(2+\frac{\log D}{\log_2 P}\right).
$$

The right side decreases to $2$. Choose $P_0\ge e^e$ where it is less than $1/c$. Bounded $P\le P_0$ gives $\log H\le P_0^2[D(1+\log P_0)^2]^{P_0}$ by (P1). For $L$ sufficiently large, $v=cL\log L/\log_2 L\ge L\ge e^e$. On this interval $g$ increases since $(\log v)^2g'(v)=(\log v-1)\log_2 v+1>0$. Also $g(v)/v$ is nonincreasing since its derivative has the sign of $1-\log_2 v$. Thus $g(v)\le v g(L)/L=cL$. The assumption $P\le v$ would give $L<g(P)/c\le L$. All thresholds in this inversion use monotone elementary functions and the effective $D$. [Rosser–Schoenfeld, Theorem 1, (3.2)](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.pdf#page=6)

**Few primes and stronger placements.** For $\log_2 H\ge1$, (P1) gives

$$
 P\ge \frac{\sqrt{\log H}}{(\sqrt D\,\log_2 H)^w}.
$$

Indeed either $P\ge\sqrt{\log H}$ or $\log P\le\log_2 H$ in (P1). Thus for $w\le W$ the bound is $\gg_W\sqrt{\log H}/(\log_2 H)^W$. Even for growing $w\le\log P/\log_2 P$ at large $P$, (P1) yields $\log_2 H\le(4+\log D/\log_2 P)\log P$. For each $\eta>0$ this gives $P\ge(\log H)^{1/(4+\eta)}$ beyond an effective threshold.

If either companion label exceeds three, $P>H^{1/(13w)}$ already and $\log H<13\vartheta(P)<14P$ at every height, where $\vartheta(v)=\sum_{\ell\le v}\log\ell$ sums over primes. Thus only a base opposite two cube labels needs the weaker rate (P2). For fixed $0<c<1/2$, the heights of equalities in which any base fails (P2) are effectively bounded. These lower bounds permit simultaneous growth and give no absolute upper bound on $H$. [Rosser–Schoenfeld, Theorem 9, (3.32)](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.pdf#page=8)

## Allowing the exponent of the larger summand to vary

Assume $B^s\le H^{1-\delta}$. If $H^\delta<2$ then $\log H<(\log 2)/\delta$. Otherwise set $X=\log H/\log A>r$ and

$$
 0<\Lambda=\sum_{\ell\mid R}v_\ell(H)\log\ell-r\log A
 =-\log(1-B^s/H)\le 2H^{-\delta}.
$$

Use Matveev's real logarithm estimate with $t$ positive rational integers, the primes $\ell\mid R$ followed by $A$. Choose their height parameters to be their actual logarithms, each at least $\log 2$. With $A$ last, the coefficient parameter in (1.3) is at most $X$, since $v_\ell(H)\log\ell\le\log H$ at every prime and $r<X$. In degree one, (2.6) allows the constant $(e/2)30^{t+3}t^{9/2}$. Bounding $\prod_{\ell\mid R}\log\ell$ by $R$ gives

$$
 \log\Lambda>-K\log A\,\log(eX),\qquad K=2\cdot30^{t+3}t^5R .
$$

Combining the two bounds and using $\log 2\le\log A$ gives $\delta X<1+K\log(eX)$. In the last logarithm split off $\log(K/\delta)$ and use $\log z\le z/2$ for $z=\delta X/K$. Hence

$$
 r<X< F=\frac{2+2K\log(eK/\delta)}{\delta}. \tag{3}
$$

Take $r_*=\lceil 2/\delta+2(K/\delta)^2\rceil$, using $1+\log(K/\delta)\le K/\delta$. Formula (2) increases with $r$. We may take $U(R,\delta)=\max((\log 2)/\delta,L_{r_*}(R))$. [Matveev, Corollary 2.3 and formulas (1.3), (2.4), (2.6)](https://www.mathnet.ru/eng/im314)

For example, choose any squarefree $R$ with at least two prime factors, any $\ell\mid R$, and $C=(R/\ell)\ell^v$ with $v\ge1$. Every $v$ satisfying $3\log C>U(R,\delta)$ excludes this entire right base for gaps at most $H^{1-\delta}$. The other primes have multiplicity one, so $C$ itself is never a proper power. The prime set can vary, with the displayed threshold computed separately for each $R$.

## The ideal of the small real factor

At $B^s\le\sqrt H$, write $u=kr+j$, $0\le j<r$. Put $Y=C^k C^{j/r}=H^{1/r}$ using the positive root, $F_0=\mathbb Q(C^{j/r})=\mathbb Q(Y)$ and $\beta=Y-A$. The difference of powers gives $0<\beta<B^s/Y^{r-1}\le Y^{1-r/2}<1$.

For an odd prime $r$, the degree is one if $r\mid u$ or $C$ is an $r$-th power. This would put the positive integer $\beta$ below one. Otherwise some $v_\ell(H)$ is prime to $r$. At any prime $\mathfrak l$ above it, $r v_{\mathfrak l}(Y)=e_{\mathfrak l}v_\ell(H)$ forces $r\mid e_{\mathfrak l}$ and hence degree $r$. For $r=4$ a nonsquare $H$ has an odd valuation and gives degree four by the same reasoning. A square $H$ gives degree one or two according as it is or is not a fourth power. In both cases $B^s=(\sqrt H-A^2)(\sqrt H+A^2)>\sqrt H$. In degree two the norm of $\beta$ would be $A^2-\sqrt H$. Thus every surviving case here has minimal polynomial $T^r-H$ for $Y$ and $|N_{F_0/\mathbb Q}(\beta)|=B^s$.

Primes away from $B$ have zero valuation on $\beta$. For $\ell\mid B$, $\ell\nmid r$, primitivity gives $\ell\nmid AC$. The polynomial discriminant is a unit at $\ell$, so the factorization modulo $\ell$ gives the primes in the maximal order there. The linear factor $T-\bar A$ selects the unique prime dividing $\beta$. It has ramification index and residue degree one, so $v_{\mathfrak l}(\beta)=s v_\ell(B)$. At primes of $C$, primitivity already makes $Y-A$ a unit. [Milne, Theorem 3.41 and Remark 3.43](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=64)

The following are **all** valuations that can fail to be divisible by $s$. In each row $n=s v_\ell(B)$ and each entry is $(e_{\mathfrak l},f_{\mathfrak l},v_{\mathfrak l}(\beta))$, with integer-normalized valuations.

| Condition | Primes above $\ell$ |
| --- | --- |
| $r=\ell$ odd prime, $\ell\mid B$ | $(1,1,n-1)$ and $(r-1,1,1)$ |
| $r=4$, $\ell=2\mid B$, $n\ge4$ | $(1,1,n-2)$, $(1,1,1)$ and $(2,1,1)$ |
| $r=4$, $\ell=2\mid B$, $n=3$ | $(1,2,1)$ and $(2,1,1)$ |

In the odd row, $v_r(A^r-H)=n\ge3>2v_r(rA^{r-1})$. Hensel's lemma gives a root $g\in\mathbb Q_r$ with $v_r(g-A)=n-1$. Scaling by $g$ splits the local algebra as $\mathbb Q_r\times\mathbb Q_r(\zeta_r)$. At the second factor $\zeta_rg-A=g(\zeta_r-1)+(g-A)$ has valuation one, since $\zeta_r-1$ is a uniformizer. For $r=3$, this gives the two exceptional valuations $s v_3(B)-1$ and $1$. [Conrad, Hensel’s lemma, Theorem 4.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf#page=6)

At $2$, let $w=H/A^4$. For $n\ge4$ the polynomial $((1+4z)^4-1)/16=z+6z^2+16z^3+16z^4$ reduces to $z$ with unit derivative. Hensel lifting gives $g^4=H$ with $g/A\in1+4\mathbb Z_2$ and $v_2(g-A)=n-2$. The roots $g,-g,ig$ give the two rational factors and $\mathbb Q_2(i)$, where $i-1$ is a uniformizer. This yields the second row. For $n=3$, use $((1+4z)^2-1)/8=z+2z^2$ to find $\lambda^2=H$ with $\lambda/A^2\equiv5\bmod8$. In $T^2-\lambda$ the normalized radicand $w_0=\lambda/A^2$ yields an unramified quadratic extension, as $(1+\sqrt{w_0})/2$ satisfies a polynomial reducing to $T^2+T+1$. In $T^2+\lambda$ the polynomial for $\sqrt{-w_0}-1$ is Eisenstein at 2. The respective rational norms of $\beta$ have valuations $v_2(A^2-\lambda)=2$ and $v_2(A^2+\lambda)=1$. Dividing by the residue degrees gives the last row.

In the odd row write $\mathfrak p_0,\mathfrak p_1$ for the rational and ramified factors. The table gives the ordinary ideal identity $(\beta)=\mathfrak a^s\mathfrak p_1/\mathfrak p_0$, where $\mathfrak a$ includes $\mathfrak p_0^{v_r(B)}$. Since $(r)=\mathfrak p_0\mathfrak p_1^{r-1}$, the additive class group satisfies $s[\mathfrak a]=-r[\mathfrak p_1]$. Thus $\gcd(s,r)=1$ forces $[\mathfrak p_1]\in s\,\mathrm{Cl}(F_0)$. The field for this test depends only on $C$ and $r$. The full-degree case has $\gcd(j,r)=1$, so Bézout gives $F_0=\mathbb Q(C^{1/r})$ independently of $u$. The class relation follows from the equality even if the class is trivial.

For every row, $(\beta)$ is an $s$-th power of an ideal after inverting the primes above $r$, and already in the full ring of integers if $\gcd(r,B)=1$. The root ideal's class is killed by $s$ in the corresponding class group. Even a principal root ideal $(y)$ gives $\beta=\epsilon y^s$ with a unit $\epsilon$. In a pure cubic field the unit rank is one, so positive units can approach zero at the real place. Formula (1) retains the perfect power and uses both global height estimates without a principalization or unit assumption.

The earlier depth theorem fixes both outside exponents and permits signed equations. The Ridout bound for arbitrary gaps controls the count uniformly in $C$. Here the gap being a perfect power supplies an upper endpoint. For fixed $C$ at the square-root threshold, enumerate the bounded $u$ and $r$ and take the largest integer $A$ strictly below $H^{1/r}$. The inequality $0<H^{1/r}-A<1$ leaves this as the only candidate. Exact integer power and coprimality tests finish the finite search in principle. The constants grow with $R$ and the remaining finite cases need individual resolution. With fixed right support, any sequence of primitive equalities of unbounded height must have both reduced outside exponents tending to infinity and both summands above $H^{1-\delta}$ eventually, for each fixed $0<\delta<1$. For comparable summands (3) supplies no bound on those varying outside exponents. Lean checks the support factorization, rational normalization, height transfer, logarithmic cutoff and dyadic polynomial identities. The local ideal arguments and applications of the published theorems are written proofs. [Earlier depth theorem](ExponentDepths.md) · [Uniform count](ExponentGap.md) · [Lean proofs](../lean/ThreePowers.lean)

For comparable summands, the local estimates at divisors of the outside bases also bound how much of each base can come from primes below the square root of the opposite exponent. This yields an effective height bound on that subrange with all three exponents free. [Balanced outside-prime bound](BalancedOutsidePrimes.md)
