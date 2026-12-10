# The two left powers at a dyadic target

Let $X=A^r$, $Y=B^p$, $X+Y=H=2^n$ be a primitive positive equality with $r,p,n\ge3$. Both bases are odd and coprime. A unit base would give $1+b^j=2^n$. Modulo 8 this forces $j$ odd, and for $b>1$ the quotient $(1+b^j)/(1+b)$ is odd and exceeds one. Hence $A,B>1$. The exponents $r,p$ may be distinct, arbitrarily large primes with $\gcd(n,rp)=1$. Write $X=Fx^2$, $Y=Gy^2$ with $F,G$ squarefree. Define $O(Z)$ as the product of the **full prime powers** in $Z$ whose valuations are odd. Define $E(Z)$ as the product at primes of even positive valuation and at 3, counting 3 once with its full valuation if present.

* For arbitrary $F,G$, suppose $H/3\le X,Y\le 2H/3$. If $E(X)\le\sqrt X$ or $E(Y)\le\sqrt Y$, the class of a prime above 2 in $\mathbb Q(\sqrt{-FG})$ has order exactly $e(n-2)$, where $e=2$ if $F,G>1$ and $e=1$ otherwise. Thus these kernels admit at most one exponent $n$ in this range. The same conclusion holds if **one** summand has only odd nonzero valuations, even when 3 dominates that summand.
* There is an infinite family with a stronger test at **all** heights and relative sizes. Suppose $FG=uv$ for odd squarefree $u,v>1$ with $u+v=2^h$. Then $\{F,G\}=\{u,v\}$. Order the summands so $F=u$. The integer $w=(n-2)/(h-2)$ is odd and exceeds one. At every $\ell\ge5$ in the indicated kernel the actual equality forces

  $$
  r\,v_\ell(A)=1+2v_\ell(w)\quad(\ell\mid u),\qquad
  p\,v_\ell(B)=1+2v_\ell(w)\quad(\ell\mid v).                         \tag{1}
  $$

  Both outside exponents are odd here. Every prime in either kernel, **including 3**, must divide $w$. Thus $(h-2)uv\mid n-2$ regardless of the sizes, prime divisors or multiplicities of the square factors on either side. Also $O(X)O(Y)\le w^3$ if $3\nmid uv$, and $O(X)O(Y)\le w^5$ in every case. In fact $O(X)O(Y)<\sqrt H$ at every height. The polynomial bounds give absolute height bounds whenever $O(X)O(Y)\ge H^\epsilon$ for a specified $\epsilon>0$, throughout the middle third and beyond.

The full coordinate identities now show that $w$ is 1 or a single prime for arbitrary kernels and odd left exponents. Since the complementary squarefree seeds above require $uv\mid w$, this excludes their entire family. [Prime-index theorem and further exclusions](DyadicCoordinateIndex.md)

### The class and the two coordinates

Odd squares are 1 modulo 8. Hence $D=FG\equiv7\bmod8$, so 2 splits in $K=\mathbb Q(\sqrt{-D})$ and its only units are $\pm1$. For a squarefree divisor $F$ of $D$ let $\mathfrak a_F$ be the product of the ramified prime ideals over $F$. It squares to $(F)$. A generator would have square $\pm F$ in $K$, so its class is trivial precisely when $F=1$ or $D$. Write $e$ for its order. The algebraic integer $\tau=(Fx+y\sqrt{-D})/2$ has norm $FH/4$ and odd trace $Fx$. Exactly one prime $\mathfrak P$ above 2 divides it. Its odd ideal valuations follow from the norm and primitivity, giving

$$
               (\tau)=\mathfrak a_F\mathfrak P^{\,n-2}.                  \tag{2}
$$

Let $m$ be the order of $[\mathfrak P]$ and $d=m/e$. In the cyclic group it generates, $[\mathfrak P]^d=[\mathfrak a_F]$, so $d\mid n-2$. The quotient $w=(n-2)/d$ is odd when $e=2$. When $e=1$ one summand is a square. If $n$ were even, factoring $H-X$ with $X$ chosen square would give two coprime positive odd factors. Both would be $p$-th powers. Here $p$ must be odd since two odd squares sum to 2 modulo 8. Their sum $2^{1+n/2}$ would have the odd divisor $(a^p+b^p)/(a+b)>1$ (the two factors are unequal). Thus $n$ and $w$ are odd in that case as well. [Earlier quadratic factorization](QuadraticPowerDescent.md#even-right-base)

Choose a generator $\eta=(Ff+g\sqrt{-D})/2$ of $\mathfrak a_F\mathfrak P^d$. Its trace is odd since only one dyadic prime divides it. Its trace is divisible by every prime of $F$ by reduction at the ramified ideal. Thus $f,g$ are odd integers. Put $c=2^d$, $S=Ff^2$, $T=Gg^2$. The norm gives $S+T=4c$. With $\alpha=\eta/\sqrt F$, $\beta=\bar\eta/\sqrt F$, one has $\alpha\beta=c$, $(\alpha+\beta)^2=S$, $(\alpha-\beta)^2=-T$. By (2), $\eta^w/F^{(w-1)/2}=\pm\tau$. Hence

$$
 X=S V_w^2,\qquad Y=T U_w^2,\qquad
 V_j=\frac{\alpha^j+\beta^j}{\alpha+\beta},\qquad
 U_j=\frac{\alpha^j-\beta^j}{\alpha-\beta}\quad(j\text{ odd}).         \tag{3}
$$

The quotients are integers. For odd indices both sequences have recurrence $L_{j+4}=(S-2c)L_{j+2}-c^2 L_j$, start at 1, and have $V_3=S-3c$, $U_3=S-c$. Signs of the generators disappear in (3). Modulo any odd prime dividing $F$ the recurrence gives $V_{2i+1}=(2i+1)(-c)^i$ by induction. At primes dividing $G$ it gives $U_{2i+1}=(2i+1)c^i$. At the squarefree seed this proves directly, including in characteristic 3, that a ramified prime required to divide the coordinate quotient must divide its index. [Lean recurrence and index implication](../lean/ThreePowers.lean)

For $\ell\ge5$ dividing $F$, take a valuation over $\ell$ normalized by $\nu(\ell)=1$. Both $\alpha,\beta$ are units there. The element $-\alpha/\beta$ is at distance of valuation $v_\ell(f)+1/2$ from 1. This exceeds $1/(\ell-1)$. For a unit $1+z$ above that threshold, the binomial expansion gives $\nu((1+z)^j-1)=\nu(z)+v_\ell(j)$. Indeed raising to $\ell$ makes the linear term uniquely smallest, and raising to an exponent prime to $\ell$ preserves the valuation. Apply this to $V_w$ and use $\alpha/\beta$ at primes dividing $G$ for $U_w$. It follows that

$$
 v_\ell(X)=v_\ell(S)+2v_\ell(w)\quad(\ell\ge5,\ \ell\mid F),\qquad
 v_\ell(Y)=v_\ell(T)+2v_\ell(w)\quad(\ell\ge5,\ \ell\mid G).         \tag{4}
$$

Scott's rank-of-apparition argument and his fixed-prime-support uniqueness theorem give the antecedents of (2)–(4). In particular the case where *both* summands have only odd nonzero valuations is already covered, with explicit small exceptions for general integers. Here the primes of even valuation on both sides may vary freely. [Scott, Theorems 1–2, pp. 156–159](https://homepage.villanova.edu/robert.styer/ReeseScott/Reese1993Paper.pdf#page=3)

### Consequences in the middle third

Suppose $w>1$ and take any prime $t\mid w$. Use $\alpha^{w/t},\beta^{w/t}$ as the pair in (3), with $c'=2^{(n-2)/t}$ and $S',T'$ in place of $S,T$. These are again odd positive coordinates with the same kernels, $S'+T'=4c'$ and $H=4c'^t$. For each prime $\ell\ge5$ of odd valuation in $X$, (4) applied to this root gives $v_\ell(V_t)=v_\ell(t)$. The remaining primes in $V_t^2$ contribute at most $E(X)$ since $V_t^2\mid X$. Hence $V_t^2\le t^2 E(X)$, and $V_3^2\le E(X)$ when $t=3$. The identical bounds for $U_t^2$ use $E(Y)$.

If $E(X)\le\sqrt X$, balance gives $4c'^t/3\le X\le4c't^2\sqrt X\le8c'^{1+t/2}t^2$, or $c'^{t-2}\le36t^4$. For $t\ge5$ we obtain $t<32$ since $2^{t-2}>36t^4$ thereafter. Then $(c'^t)^3\le(c'^{t-2})^5<2^{130}$, so $H<2^{46}$. For $t=3$ omit the factor $t^2$ to get $c'\le36$. All 22,436 distinct powers of odd bases above one with exponent at least three up to $2^{46}$ have been tested for a complement at every $2^n$, $3\le n\le46$. There is no pair. This proves $w=1$ whenever either coordinate satisfies the stated bound. [Exact enumeration](../scripts/verify_unmatched_dyadic.py) · [Lean inequalities](../lean/ThreePowers.lean)

If all nonzero valuations of $X$ are odd, every prime of $V_t$ divides $F$. For $t\ne3$, a prime above 3 in $F$ contributes zero because the exponent $t$ is prime to 3 in the binomial expansion. Thus $|V_t|\le t$. For $t=3$ only 3 could divide $V_3$. Suppose $|V_3|=3^a$ with $a\ge2$. Then $S'=3c'\pm3^a$ and $r v_3(A)=1+2a$. Removing the full power of 3 gives

$$
                 (A/3^{v_3(A)})^r=c'\pm3^{a-1}>0 .
$$

Here $c'$ is a power of 2. For a right side above one and coprime to 6 the only primitive entry of odd exponent at least three in the $\{2,3\}$-unit classification is $128-3=5^3$. It gives $a=2$ and $3\nmid 1+2a$. For value one the only entry with the positive power of 2 first and $a\ge2$ is $4-3=1$. It gives $3^5+13=2^8$, where 13 cannot be the other power. Hence $|V_t|\le t$ for an equality. Balance now gives $c'^{t-1}\le3t^2$. For $t\ge11$, $2^{t-1}>3t^2$. For $t=5,7$ the even $c'$ is at most 2, and for $t=3$ at most 4. These heights were checked above. Interchanging summands proves the assertion for $Y$. [Bennett–Billerey, Theorem 7.1](https://arxiv.org/html/1603.07922#S7.SS1)

Even without balance, for $w>1$ and $E(X)\le\sqrt X$ the same bounds give $X\le16t^4 c'^2\le16n^4 H^{2/3}$. For $n\ge1024$, $16n^4\le2^{n/12}$ (check $1024\le n\le1035$ and increment by 12). Hence $X\le H^{3/4}$. The fixed-right-support gap theorem gives the absolute, effective bound $\log H\le\max(1024\log2,U(2,1/4))$, independent of $F,G,r,p$. The same bound follows when all valuations of $X$ are odd, using $X\le4c't^2$ instead. Its general finite remainder is unresolved. [Explicit formula for $U$](PerfectPowerGap.md)

### Kernels whose sum is a power of two

The representation $u+v=2^h$ gives $[\mathfrak P]^{h-2}=[\mathfrak a_u]$, of order two. Either orientation of the split prime gives the same order and the same element of order two. Thus $m$ is even. The case $e=1$ would force $m\mid n-2$ with $n$ odd, impossible. The unique order-two element in $\langle[\mathfrak P]\rangle$ now gives $[\mathfrak a_F]=[\mathfrak a_u]$. Their product is the class attached to the squarefree divisor $Fu/\gcd(F,u)^2$, which can be principal only at $1,D$. Hence $F=u$ or $v$. Apply (2) to the known representation itself. Now $d=m/2\le h-2$, and $4\cdot2^d=uf^2+vg^2\ge u+v=2^h$. It follows that $d=h-2$, $S=u$, $T=v$ in the chosen order. This proves (1). At $w=1$ both summands would be squarefree above one, impossible.

For the size bound put $a=\min(r,p)$ and $D'=uv/\gcd(3,uv)$. Then $(D')^{(a-1)/2}\mid w$ by (1). With $3\nmid D$ the product $O(X)O(Y)$ equals $D\big(\prod_{\ell\mid D}\ell^{v_\ell(w)}\big)^2\le w^{2+2/(a-1)}$. If $3\mid u$, a $w$ prime to 3 would give $v_3(X)=1$ by the prime-to-3 binomial formula. Thus $3\mid w$. First extract the cube at the known representation, where $V_3=u-3c\ne0$ is divisible by 3 and $c=2^{h-2}$. At the cubed pair the distance of $-\alpha^3/\beta^3$ from 1 has valuation $1/2+v_3(V_3)>1/2$. The same binomial argument now gives $v_3(V_w)=v_3(V_3)+v_3(w)-1$. For $3\mid v$ replace $V_3$ by $U_3=u-c$. We have shown $D\mid w$ in all cases. The absolute value of either cubic factor is at most $u+v\le D$. Consequently $O(X)O(Y)\le D^3w^2\le\min(w^5,27w^{2+6/(a-1)})$. If $O(X)O(Y)\ge H^\epsilon$, this gives $2^{\epsilon n}\le n^5$. For example $n<\max(16,(5/\epsilon)^2+1)$ follows from $\log_2 n\le\sqrt n$ for $n\ge16$. This absolute cutoff holds at every relative size.

The polynomial bound excludes the entire range $O(X)O(Y)\ge\sqrt H$. For $h\ge4$ we have $u+v\ge16$, hence $w\ge uv\ge39$. Then $w^5<2^w\le\sqrt H$, by induction from 32. For $h=3$ the seed is $3+5=8$ and the factor at 3 has absolute value 3. Thus $O(X)O(Y)\le15w^2\le w^3$. The odd multiple $w$ of 15 is either 15, already checked at $n=17$, or is at least 45, where $w^3<2^{w/2}<\sqrt H$. This also quantifies the dependence on the two exponents. At least one prime $\ell\ge5$ divides $uv$, hence $w\ge5^{(a-1)/2}$. Since $(\log w)/w$ decreases for $w\ge5$,

$$
   \frac{\log(O(X)O(Y))}{\log H}
   < \frac{5\log_2 w}{(h-2)w}
   \le \frac{5(a-1)\log_2 5}{2(h-2)5^{(a-1)/2}} .
$$

These kernels occur without any fixed small prime. For any finite set of odd primes, take $2^h/3<u<2^h/2$, $u$ odd, and exclude $0,2^h$ modulo each specified prime in one progression. For every remaining odd prime $\ell\le\sqrt{2^h}$ remove the two square-divisibility residues modulo $\ell^2$. Their total cost in that progression of length $N$ is at most $2N\sum_{j\ge1}(2j+1)^{-2}+O(\sqrt{2^h})$. The sum is below $1/4$ by comparison with $1/(4j(j+1))$. The fixed progression has $N\gg 2^h$ as $h$ increases. Then $u,v=2^h-u$ are both squarefree and coprime. For any distinct primes $r,p\ge5$ they may in particular avoid $3rp$.

For these latter seeds choose any odd $w$ divisible by $rp$ and coprime to $uv$. The class condition holds for $n=2+(h-2)w$ and $\gcd(n,rp)=1$, but (1) excludes **every** primitive pair with these kernels, in either ordering. The exact checker includes a middle-third example with new even-valuation primes on both sides and no prime below 23 dividing either base. [Certificate](../scripts/verify_unmatched_dyadic.py)

There are also unbounded balanced candidates that survive these tests and agree at 2 to growing precision. Instead take $w=u^{(r-1)/2}v^{(p-1)/2}j$ with $j$ an odd multiple of $rp$ coprime to $uv$. Set $n=2+(h-2)w$, $k=\lfloor n/(2r)-2\log_2 n\rfloor$. Choose a prime $b$ immediately above $((H/2)^{1/p}/v)^{1/2}$. Its relative error tends to zero as $j$ increases with $u,v,r,p$ fixed. Set $B=vb^2$. The unit $-B^p/u^r$ is 1 modulo 8, since $u+v=0\bmod8$. It is a square modulo $2^k$, and odd powering by $r$ is bijective on the group of units. Choose a class for $a$ with $a^{2r}\equiv-B^p/u^r\bmod2^k$ and $a\equiv1\bmod uv$. Of the first two numbers in this progression above $((H/2)^{1/r}/u)^{1/2}$, at least one avoids $b$ for large $j$. The spacing $uv\,2^k$ is $O_{u,v,r}(n^{-2})$ times that endpoint. Taking $A=ua^2$ gives coprime bases satisfying (1), the class and size conditions, $\gcd(n,rp)=1$ and $2^k\mid X+Y$. Both shares approach $1/2$ from above, so $X+Y>H$. Any specified finite set of small primes can also be avoided by choosing the seeds as above and enlarging the odd part of the progression for $a$. For $r\ne p$ the ratio of the left bases tends to zero or infinity. The exponents may grow by choosing $j$ separately for each pair. A uniform bound on all balanced solutions still needs information about the full coordinates in (3). [Prime number theorem](https://math.mit.edu/classes/18.785/2018fa/LectureNotes16.pdf) · [Earlier balanced estimates](BalancedOutsidePrimes.md)

### Changing the right base

For $H=4C_0^b$ with $C_0$ even and $\gcd(C_0,XY)=1$, split each right prime and multiply its oriented prime ideal to multiplicity $v_\ell(C_0)$ to get $J$. The trace is a unit at every such prime, giving $(\tau)=\mathfrak a_FJ^b$. With $m=\operatorname{ord}[J]$, $d=m/e$, equations (3)–(4) apply with $w=b/d$, $c=C_0^d$ whenever $w$ is odd, automatically if $e=2$ or $b$ is odd. The middle-third estimate then gives $m=eb$ or both exceptional products exceed the square roots, for $H\ge2^{46}$. The cubic $\{2,3\}$ classification and the finite dyadic enumeration require the dyadic target. For a general even $H=C^s$ the available common exponent of $H/4$ is the gcd of $v_2(H)-2$ and all odd-prime valuations of $H$. An odd prime of multiplicity one in $C$ can reduce that gcd to 1 when $s$ is odd. This prevents a corresponding bound on the original $s$. With several right primes the actual orientations in $J$ can also differ from those of an independently known representation. A fourth power on the left is a square, so the dyadic theorem uses $e=1$. The complementary-seed family forces $e=2$ and rules out that placement. Equal odd left prime exponents already give an odd cofactor dividing the power of 2.

### The earlier matching fifth power

If $5\mid r$ and $p\ge7$ is prime, every primitive equality requires $5\nmid B$, $5\nmid n$ and $p\nmid n$. In fact $5\mid n$ gives $(2^{n/5})^5-(A^{r/5})^5=B^p$, excluded by the signed divisor test since $h_5^-m_2(5)=5$. If $5\mid B$, reduction modulo 25 gives $2^n\equiv(A^{r/5})^5\bmod25$, forcing $5\mid n$ since 2 has order 20. Finally $p\mid n$ with $5\nmid B$ gives $(2^{n/p})^p+(-B)^p=(A^{r/5})^5$. Its three coordinates are nonzero and coprime. The product of the left coordinates is even and prime to 5, exactly the hypotheses of Chen–Koutsianas, Theorem 1.1(II). This settles $p=1093$ as well. For a general matching target $z^p$, the same signed theorem applies when $2\mid zB$ and $5\nmid zB$. The unrestricted signature $(13,13,5)$ is also settled by Best–Dahmen–Freitas, Theorem 1.1. [Signed divisor test](SharedPowerCofactor.md) · [Chen–Koutsianas](https://arxiv.org/pdf/2210.02316#page=2) · [Best–Dahmen–Freitas](https://arxiv.org/html/2510.12092v1#S1)

The ideal, higher valuation, classification and size arguments are written proofs. Lean checks the coordinate recurrence modulo a ramified prime, divisibility of its index, the fifth-power congruence, the balanced inequality, the exponential cutoff and the norm identity. The Python checker exhausts the small dyadic heights, checks the two coordinate recurrences at five seeds including the prime 3, and verifies the balanced counterexample to sufficiency of the older class condition. [Lean](../lean/ThreePowers.lean) · [Exact checker](../scripts/verify_unmatched_dyadic.py)
