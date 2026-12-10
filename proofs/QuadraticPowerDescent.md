# The right exponent in a quadratic ideal class

Let $A^r+B^s=C^u$ be a positive primitive equality, with $r,s,u\ge3$. Write $A^r=F x^2$, $B^s=G y^2$, where $F,G$ are squarefree, and put $D=FG$, $K=\mathbb Q(\sqrt{-D})$. A prime divisor of $u$ is supplied by the equality. Its size and the other primes in $ABC$ are unrestricted.

## Odd right base and two squarefree left bases

**Theorem.** Suppose $A,B>1$ are squarefree, $r,s$ are odd and $C$ is odd. Thus $F=A,G=B$, exactly one of $A,B$ is even, and $\mathcal O_K=\mathbb Z[\sqrt{-D}]$. Every $q\mid C$ splits. Choose the prime $\mathfrak q$ above $q$ dividing $Ax+y\sqrt{-D}$, and form $J=\prod_{q\mid C}\mathfrak q^{v_q(C)}$. Then
$$
\operatorname{ord}_{\mathrm{Cl}(K)}[J]=2u.
$$
In particular $2u$ divides the exponent of the class group and the class number. This holds for repeated exponents, for $u=4$, and for composite $u$ of arbitrary size. If $C$ is prime, either conjugate prime ideal determines the same unique candidate $u$.

Let $\mathfrak a$ be the product of the ramified prime ideals over $A$, so $\mathfrak a^2=(A)$. The element $Ax+y\sqrt{-D}$ has norm $AC^u$. At $q\mid C$ its trace $2Ax$ is a unit. Thus $q$ splits and precisely one prime above it divides the element, with valuation $u v_q(C)$. At ramified primes over $A$ the norm gives valuation one. Consequently
$$
(Ax+y\sqrt{-D})=\mathfrak a J^u,\qquad [J]^u=[\mathfrak a].
$$
The latter class has order two. If $\mathfrak a=(\eta)$, then $\eta^2=\pm A$ since the only units are $\pm1$. Neither square root belongs to $K$, as $A,B$ are coprime squarefree integers greater than one.

Fix an odd prime $p\mid u$ and set $c=C^{u/p}$, $I=J^{u/p}$. The class $\kappa=[\mathfrak a I]$ satisfies $\kappa^p=1$. Suppose it is trivial. A generator $\delta$ of $\mathfrak a I$ satisfies $\delta^p=A^{(p-1)/2}(Ax+y\sqrt{-D})$ after choosing its sign. Write $\delta=Af+g\sqrt{-D}$ with integers $f,g$. Each ramified prime over $A$ divides $\delta$ and $\sqrt{-D}$, so its rational part is divisible by $A$. Put
$$
\alpha=f\sqrt A+g\sqrt{-B},\qquad \beta=\bar\alpha,\qquad
P=(\alpha+\beta)^2=4Af^2,\qquad R=-(\alpha-\beta)^2=4Bg^2 .
$$
Then $\alpha\beta=c$, $P+R=4c$, and $\alpha^p=x\sqrt A+y\sqrt{-B}$. In particular $P,R>0$. The two integers
$$
U=\frac{\alpha^p-\beta^p}{\alpha-\beta},\qquad
V=\frac{\alpha^p+\beta^p}{\alpha+\beta}
$$
satisfy
$$
P V^2=4A^r,\qquad R U^2=4B^s,\qquad P V^2+R U^2=4c^p .
$$
For integrality, the symmetric polynomial $(\alpha^p-\beta^p)/(\alpha-\beta)$ is an integer polynomial in $(\alpha+\beta)^2$ and $\alpha\beta$ for odd $p$. At $(\alpha+\beta)^2=0$ it equals $(-\alpha\beta)^{(p-1)/2}$. Applying this also to $(\alpha,-\beta)$ shows $U,V$ are odd. The two identities give $\gcd(P,c)=\gcd(R,c)=1$.

Every prime $\ell\mid U$ divides $B$, hence $R$, and every prime $\ell\mid V$ divides $A$, hence $P$. Put $k=(p-1)/2$. The binomial expansion gives
$$
2^{p-1}U=\sum_{j=0}^{k}\binom p{2j+1} P^{k-j}(-R)^j .
$$
Modulo $\ell\mid U$, only $pP^k$ remains, so $\ell=p$. Replacing $\beta$ by $-\beta$ gives the same conclusion for $V$. If $p\ge5$ and $p\mid R$, each term after the first is divisible by $p^2$, including the last since $k\ge2$. Thus $v_p(U)=1$ whenever $p\mid U$, and likewise for $V$. The norm identity now gives $c^{p-1}\le p^2$. This contradicts $c\ge3$ and $3^{p-1}>p^2$ for $p\ge5$. This use of both coordinates avoids any primitive-divisor exception at 5. [Lean bounds](../lean/ThreePowers.lean)

For $p=3$, $U=P-c$ and $V=P-3c$. Each has only the possible prime factor 3, and at most one has that factor by coprimality of $A,B$. Their difference is $2c\ge6$. Interchanging the summands sends $(P,U,V)$ to $(4c-P,-V,-U)$, so take $U=\epsilon=\pm1$ and $V=-3^k$ with $k\ge2$. Then $2c=3^k+\epsilon$ and $P=(3^k+3\epsilon)/2$ has 3-adic valuation one. Squarefreeness in $PV^2=4A^r$ forces $3\mid A$, $r=2k+1$, and
$$
8(A/3)^r=3^{k-1}+\epsilon .
$$
For $A/3\ge2$ the left side exceeds the right side. For $A=3$ the only possibility is $k=3$, $\epsilon=-1$, $c=13$, $P=12$. Then $B^s=(52-12)/4=10$, impossible. This last step really uses the other exact power. The integer equality $3^7+10=13^3$ reaches it.

Hence $\kappa$ has order $p$ and $[I]=[\mathfrak a]\kappa$ has order $2p$. Writing $m=\operatorname{ord}[J]$, we have $m\mid2u$, and $[J]^u$ of order two forces $v_2(m)=v_2(u)+1$. At each odd $p\mid u$ the order of $[J]^{u/p}$ forces $v_p(m)=v_p(u)$. This proves the theorem, including powers of two. [Lean order argument](../lean/ThreePowers.lean)

Two consequences give bounds beyond a fixed class-group computation. For squarefree $A,B$ as above, put $T=4\sqrt{AB}/\pi$. Minkowski gives an integral ideal of norm at most $T$ in each class. There are at most $\tau(n)$ ideals of norm $n$ by quadratic prime splitting, so $2u\le h(K)\le\sum_{n\le T}\tau(n)\le T(1+\log T)$. Also the exact order theorem still holds if **all nonzero valuations of $A$ and $B$ are odd**, provided $3\nmid u$ or $9\nmid AB$. Now use $D=FG$ and the ramified ideal over $F$. In the proof $P=4Ff^2$, $R=4Gg^2$, while $PV^2=4A^r$ and $RU^2=4B^s$ still hold. Every prime of $A,B$ belongs to $F,G$ respectively, so the proof for $p\ge5$ is unchanged. For $p=3$ the only base valuation used to deduce $r=2k+1$ is $v_3(A)=1$ after interchanging sides if necessary. If $3\nmid AB$, both cubic factors already have absolute value one.

**An exclusion with varying fields.** Among positive even squarefree $D$, ordered by size, a subset of lower relative density at least $1/2$ excludes every coprime factorization $D=AB$ with $A,B>1$, every odd $r,s\ge3$ and every $u$ divisible by 3. Indeed the fields above have fundamental discriminant $-4D$ and form exactly the imaginary quadratic family with $v_2(\operatorname{disc} K)=3$. Bhargava and Varma give mean $|\mathrm{Cl}(K)[3]|=2$ in this family. Its value is one or at least three, so at least half in lower density have trivial 3-torsion. The same bound holds within any additional fixed nonempty set of local specifications for these fields at finitely many primes. It counts products $D$, with each product counted once. [Bhargava–Varma, Corollary 4](https://www.math.toronto.edu/~ila/BV.pdf#page=3)

**What survives the order test.** For fixed $A,B,C$ in the theorem one can decide all exponents. Enumerate the two choices above each $q\mid C$ up to simultaneous conjugation. For each choice try $u=\operatorname{ord}[J]/2$, an integer at least three, and require $[J]^u=[\mathfrak a]$. A generator of $\mathfrak a J^u$ is unique up to sign. Its two absolute coordinates must be $A^{(r+1)/2}$ and $B^{(s-1)/2}$. Conversely those coordinate tests give the equality by taking its norm.

For $A=2,B=13$ the class group has order six. A prime ideal above 5 has order six. Its square cannot be principal, since the only elements of norm 25 are $\pm5$. Its cube cannot be principal either, since $m^2+26n^2=125$ has no integer solution. For $C=5$ the generator for one orientation is $4+3\sqrt{-26}$ of norm $250$. It yields $2^3+13\cdot3^2=5^3$. The real coordinate supplies the left cube, while the other coordinate contains 3. More generally primes $C$ in the two order-six classes have density $1/6$ among rational primes by Chebotarev in the Hilbert class field. They all pass the exact order and ramified-class tests for $u=3$. A uniform exclusion still requires control of the two coordinates as $C$ and the field vary. [Lean reduced-form count](../lean/ThreePowers.lean) · [Hilbert class fields and Chebotarev](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

### Arbitrary precision at the primes of the left bases

Suppose $A,B>1$ are coprime squarefree with $AB$ even. Let $p$ be an odd prime dividing $h(K)$ such that no $\ell\mid AB$ equals $p$ or is $1\bmod p$. For every odd $r,s\ge3$ and every $k\ge1$ there are infinitely many distinct rational primes $C$ and signed integers $a,b$ satisfying
$$
A^r a^2+B^s b^2=C^p,\qquad a\equiv b\equiv1\bmod (AB)^k .
$$
The terms are primitive. The prime over $C$ has class of exact order $2p$, and each left term has another prime of multiplicity exactly two. Thus neither left term is a perfect power, despite having the prescribed multiplicities at **every** prime of the two given bases. For example take $A=2$, $B=53$, $p=3$. The reduced forms of discriminant $-424$ have leading coefficients $1,2,5,5,10,10$, so the class number is six. This includes three distinct exponents such as $(7,5,3)$. [Lean reduced-form count](../lean/ThreePowers.lean)

To prove this, choose a class of order $p$, multiply it by $[\mathfrak a]$ and represent the result by a degree-one prime ideal $Q_0$ away from $ABp$. Its class has order $2p$ and $\mathfrak a Q_0^p=(z_0)$. At each prime over $AB$ we want $z$ arbitrarily close to $z_*=A^{(r+1)/2}+B^{(s-1)/2}\sqrt{-D}$. The quotient $z_*/z_0$ is a unit. Both numerator and denominator have valuation one above $A$ and zero above $B$. Each such prime is ramified with residue field $\mathbb F_\ell$, and every local unit is a $p$th power under the hypotheses. Also choose two distinct rational primes $L_1,L_2$ away from these supports, split in $K$ and $-1\bmod p$. They can be arbitrarily large because the even quadratic discriminant makes $K$ disjoint from $\mathbb Q(\mu_p)$. At their primes prescribe targets $L_1+\sqrt{-D}$ and $1+L_2\sqrt{-D}$, respectively, whose quotients by $z_0$ are again unit $p$th powers.

By weak approximation there is $\lambda\in K^\times$ approximating the local $p$th roots to any required precision. Take degree-one primes $Q$ in the ray class of $(\lambda)Q_0$ at sufficiently large powers of all the chosen primes. There are infinitely many, by the prime ideal theorem in ray classes. Write $Q=(\mu\lambda)Q_0$ with $\mu$ congruent to one at that precision. Then $z=z_0(\mu\lambda)^p$ generates $\mathfrak a Q^p$ and attains every prescribed congruence. Writing $z=A^{(r+1)/2}a+B^{(s-1)/2}b\sqrt{-D}$ gives the displayed equation by norms. Precision beyond $k+\max(r,s)$ in rational prime powers suffices at $AB$. At the two split auxiliary primes, congruence in both components modulo $L_i^2$ gives $v_{L_1}(a)=v_{L_2}(b)=1$. A prime common to the summands would be $C$ and would divide $z$ at both primes above $C$, contrary to its ideal factorization. [Ray classes and prime distribution](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

A primitive example above the previous height cutoff has
$$
2^7 a^2+53^5 b^2=q^3,\qquad
(a,b,q)=(5448911615350567,-2523080966037,186267008069).
$$
Both cofactors are $1\bmod106$, with $v_7(a)=v_3(b)=1$. To check the class, put $n=192857$, $m=382$, $w=\sqrt{-106}$. Then $\eta=5n+2m+mw$ has norm $5q$ and $2\eta^3/(12+w)=16a+53^2 b w$. The prime over 5 dividing $\eta$ has order six since the norm form represents 25 only by $\pm5$ and never represents 125. The prime over $q$ has its inverse class. For a primality certificate, $q-1=57628\cdot3232231$, where $3232231>\sqrt q$ is prime by trial division through 1797. Modulo $q$, $2^{q-1}=1$, $2^{57628}=126176011778$, and $\gcd(126176011777,q)=1$. Pocklington's criterion applies.

## Odd right base with other squarefree parts

For general $F,G$ and odd $C$ the same factorization uses $z=Fx+y\sqrt{-D}$, $\mathfrak a_F^2=(F)$ and $(z)=\mathfrak a_F J^u$. Take a supplied prime $p\ge7$ dividing $u$, and set $\kappa=[\mathfrak a_F J^{u/p}]$. Either $\kappa$ has order $p$, or **each** of $x,y$ has a prime divisor $\ell\nmid2D$ satisfying $p\mid\ell-(\frac{-D}{\ell})$. The two primes are distinct by coprimality.

Indeed if $\kappa=1$, the generator in Patel's Lemma 3.1 exists for the specified ideal, also when $p$ divides the class number. In her notation take $C_1=F$, $C_2=Gy^2$, $d=y$ and right base $C^{u/p}$. The coefficient condition modulo 8 in that lemma ensures the right base is odd, as assumed here. The Lehmer pair of §4 and the primitive-divisor argument of §5 give the asserted prime of $y$. The defective cases with odd right base require $p=7$ and $C^{u/p}\in\{3,5,9\}$. They are below the verified $2^{80}$ height cutoff for primitive Beal equalities. Swapping $F,G$ gives the prime of $x$ since $Gy+x\sqrt{-D}=(\sqrt{-D}/F)\bar z$ and $\mathfrak a_F\mathfrak a_G=(\sqrt{-D})$. The swapped class is $\kappa^{-1}$. [Patel, §§3–5](https://doi.org/10.1007/s11139-021-00408-9) · [Height cutoff](FullConjecture.md)

For instance, $A^4+167^s=C^p$ with $A$ even and $s\ge3$ odd has $F=1$, $G=167$. The factor $y$ has no prime outside $2D$. The class number is 11, so the only possible prime $p\ge7$ is 11. There the product $J$ must itself have class of order 11. A right base composed of principal split primes is excluded. The split primes 311 and 263 are both $23\bmod48$. The first is principal by $311=12^2+167$. The second has class of order 11, since $126^2\equiv-167\bmod263$ and $m^2+167n^2=4\cdot263$ has no solution ($|n|\le2$). Thus even a fixed nontrivial class group allows some right primes and forbids others. This one-sided primitive-divisor argument leaves $p=3,5$ open for a fourth power on the left. [Lean counts and witnesses](../lean/ThreePowers.lean)

In the principal case the two complementary Lehmer factors must be exact powers after removing at most one copy of the index prime on one side. The same calculation preserves both original labels on the coordinates of the generator if \(p\nmid AB\). It gives a strictly smaller Beal equality if the odd base \(C\) is itself a power of exponent at least three. [Power criterion, support bound and descent](ComplementaryLehmerPowers.md)

## Even right base

Now $F,G,x,y$ are odd, $F+G\equiv0\bmod8$, $D\equiv7\bmod8$, and $(2)=\mathfrak P\bar{\mathfrak P}$ splits. Put
$$
z=(Fx+y\sqrt{-D})/2,\qquad
t=z/\bar z=(A^r-B^s+2xy\sqrt{-D})/C^u .
$$
The trace of $z$ is $Fx$ and its norm is $FC^u/4$. As before each odd $q\mid C$ splits and exactly one prime above it divides $z$. At 2 the odd trace selects exactly one of the primes, say $\mathfrak P$. With $J$ the product of the selected primes over $q\mid C$, weighted by $v_q(C)$, this gives
$$
(z)=\mathfrak a_F J^u\mathfrak P^{-2}.
$$
In particular $t$ has valuations $\pm u v_q(C)$ at the two primes above each odd $q\mid C$ and $\pm(u v_2(C)-2)$ above 2. All its other valuations vanish. For every odd $p\mid u$, $[\mathfrak P]$ must be a $p$th power in $\mathrm{Cl}(K)$, since $[\mathfrak a_F]$ has order dividing two and $[\mathfrak P]^2=[\mathfrak a_F][J]^u$. Either prime over 2 gives the same condition. Compare the dyadic ideal factor and ratio in Bennett and Siksek for $F=1$ and four specified values of $D$. [Bennett–Siksek, Lemmas 4.2 and 5.3](https://personal.math.ubc.ca/~bennett/BeSi-TAMS-2023.pdf#page=10)

For example, $D=591=3\cdot197$ has class number 22. A dyadic prime cannot have square principal. The only elements of norm 4 are $\pm2$, since $m^2+591n^2=16$ forces $n=0$. Every eleventh power in a group of order 22 has square trivial. Consequently no primitive equality with these squarefree parts and even $C$ can have $11\mid u$. This includes $(3a^2)^r+(197b^2)^s=C^u$ for every odd $r,s\ge3$ and odd $a,b$ consistent with coprimality. [Lean class-number count](../lean/ThreePowers.lean)

**A prime-divisor exclusion at every supplied odd prime.** Fix squarefree $D\equiv7\bmod8$ and an odd prime $p\mid u$. If the dyadic ideal-class condition passes, there is a set of rational primes forbidden from $AB$ of natural density
$$
\frac{1}{p^{e+1}}\quad\text{or}\quad\frac{2}{p^{e+1}}\ \text{if }D=p,\qquad
e=\dim_{\mathbb F_p}\mathrm{Cl}(K)[p].
$$
The set depends only on $D,p$. The primes in the other factors of $AB$ and in $C$ can grow without bound.

To see this, in $K^\times/K^{\times p}$ let $W$ consist of classes with all valuations zero modulo $p$. Sending $(w)=I^p$ to $[I]$ identifies $W$ with $\mathrm{Cl}(K)[p]$, since units are $\pm1$. Conjugation acts by inversion. Let $V$ be the classes on which conjugation acts by inversion and whose valuations vanish modulo $p$ away from 2. Evaluation $v_{\mathfrak P}:V\to\mathbb F_p$ has kernel $W$. It is onto since $\mathfrak P I^p=(g)$ for some fractional ideal $I$, and $g/\bar g$ has dyadic valuation one modulo $p$. Each class of $V$ has a norm-one representative, since $w/\bar w$ represents its square and $p$ is odd.

Put $L=K(\mu_p)$, $M=L(\sqrt[p]{V})$. The classes inject over $L$ by taking norms since $[L:K]$ is prime to $p$. Kummer theory gives $H=\mathrm{Gal}(M/L)=\mathrm{Hom}(V,\mu_p)$ of size $p^{e+1}$. The extension is Galois over $\mathbb Q$. The nonidentity $h\in H$ trivial on $W$ form a conjugation-stable set of $p-1$ elements. Complex conjugation $j$ is central here. Indeed on norm-one representatives, all chosen radicals have complex absolute value one, as do all their conjugates (roots of unity times the radicals or their inverses).

Take rational primes with Frobenius in this set of $h$ or in the set of $jh$, omitting the finitely many primes dividing $2Dp$ or the supports of chosen representatives. At a prime of $L$ the Frobenius over $L$ is respectively $h$ or $h^2$, since the residue degree over $\mathbb Q$ is one or two. Each acts nontrivially on a $p$th root of $t$, as $[t]\in V$ and $v_{\mathfrak P}(t)\equiv\pm2\bmod p$. But at any $\ell\mid AB$ outside $2Dp$, $t\equiv-1$ for $\ell\mid A$ and $+1$ for $\ell\mid B$. Either is a $p$th power and lifts locally by Hensel. Thus all the selected primes are forbidden. Chebotarev gives density $2(p-1)/([L:\mathbb Q]p^{e+1})$ as claimed, since $K\subset\mathbb Q(\mu_p)$ precisely when $D=p$ here. [Kummer pairing](https://kskedlaya.org/cft/root-1-2.html) · [Chebotarev density theorem](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

**An explicit test for $D=7$.** Reorder to get $A^r=x^2$, $B^s=7y^2$. Let $\pi=(1+\sqrt{-7})/2$ and $\theta=\pi/\bar\pi$. The imaginary quadratic Minkowski bound is less than two here, so the class number is one. The dyadic identity gives $t\theta^{\pm2}=(\gamma/\bar\gamma)^u$ for a generator $\gamma$ of $J$. For $\ell\nmid14p$ let $T_\ell$ be the norm-one group of $(\mathcal O_K/\ell)^\times$ and $n_\ell=\ell-(\frac{-7}{\ell})$ its order. For every $\ell\mid xy$, reduction gives $t=\pm1$. Hence $\theta\in T_\ell^p$ for odd $p\mid u$. In particular the following test forbids $\ell$ from $xy$,
$$
p\mid n_\ell,\qquad \theta^{\,n_\ell/p}\ne1\bmod\ell.
$$
This set has density exactly $1/p$, or $2/7$ for $p=7$. Here $V$ is generated by $\theta$. The divisibility $p\mid n_\ell$ selects precisely identity or complex conjugation on $L$. At a split $\ell$ one tests in $\mathbb F_\ell^\times$ via either component. At an inert $\ell\equiv-1\bmod p$ an existing $p$th root in $\mathbb F_{\ell^2}^\times$ already has norm one because $p\nmid\ell-1$. In these two cases the failed power test selects precisely the nontrivial $h$ and $jh$ above. For $p=11,\ell=23$ one can take $\sqrt{-7}=4\bmod23$, giving $\theta=6$ and $\theta^2=13\ne1$. At fixed $p$, the integers avoiding the forbidden primes have density zero by the divergent sum of their reciprocals. Thus $A^4+(7b^2)^s=C^p$ requires $Ab$ to avoid all these primes for every odd $s\ge3$. Likewise $(a^2)^r+(7b^2)^s=C^p$ requires $ab$ to avoid them, with all three odd prime exponents independently variable. [Lean witness](../lean/ThreePowers.lean)

With **$4\mid u$**, every odd $\ell\mid y$ outside 7 has $t=1\bmod\ell$. If $4\mid n_\ell$, the same identity makes $\theta$ a square in $T_\ell$. Its quadratic character there is $(\frac{2}{\ell})$. In the split case use $\theta=\pi^2/2$. In the inert case use $\theta=\pi^{1-\ell}$ and $\mathrm N\pi=2$. Thus the split primes $\ell\equiv5\bmod8$ and inert primes $\ell\equiv3\bmod8$ are forbidden from $y$, a set of density $1/4$ by the Chinese remainder theorem modulo 56.

## What the even-base comparison detects

For $H=1663^3+223^4=2^{11}\cdot3453181$, the odd cofactor is prime. Here $D=1663$, $Fx=1663^2$, $y=223^2$. The two valuations of $t$ at that cofactor are $\pm1$, whereas an eleventh power requires multiples of 11. The tests at divisors of the left bases alone miss this example. The prime 1663 ramifies, and neither $223-1$ nor $223+1$ is divisible by 11.

The global ratio also detects the failure at a prime away from $H$. The field has class number 17. The element $\pi=(209+17\sqrt{-1663})/2$ has norm $2^{17}$ and odd trace, so $(\pi)$ is the seventeenth power of one dyadic prime. Raising the ratio of the ideal factorization and its conjugate to the seventeenth power makes $J^{17}$ principal. An exact eleventh power would therefore require one of $t^{17}(\pi/\bar\pi)^{\pm2}$ to be an eleventh power in $K$ (units $\pm1$ are eleventh powers). At $683$ take $\sqrt{-1663}=200$. The rational sum passes, $H\equiv34^{11}$. But $t\equiv628$, $\pi/\bar\pi\equiv568$, and the two corrected residues are 43 and 96. Their $62$nd powers are 341 and 4, respectively. Neither is one. Lean checks the identities, primalities and reduced-form counts used here. [Lean certificate](../lean/ThreePowers.lean)

The exclusion for $D=7$ also separates exact equality from every **fixed** modulus $M$. Fix distinct odd primes $s,p$. Take $k=4$ or $k=2r$ for an odd prime $r$ distinct from $s,p$, and choose any forbidden prime $\ell>7$ in the explicit $D=7$ test. There are infinitely many triples of distinct primes $a,b,c$ outside $14p\ell$ with
$$
0<(2c)^p-(\ell a)^k-7^s b^{2s}=o((2c)^p),\qquad
M\mid (2c)^p-(\ell a)^k-7^s b^{2s}.
$$
In the first case the fourth-power base is squarefree. In the second the reduced left bases are $(\ell a)^2$ and $7b^2$. The varying primes $a,b$ have multiplicities $k,2s$ prime to $p$, so the retained support grows without bound.

For each odd $L\mid M$ choose units $a,b$ so that $T=(\ell a)^k+7^s b^{2s}$ is a unit modulo $L$. This is automatic at $\ell,7$. Else, failure for all pairs would force $L-1\mid\gcd(k,2s)=2$ by varying each unit in turn. At $L=3$ the two unit terms sum to 2. In the unit group modulo the required power of $L$, let $d=\mathrm{lcm}(k,2s)$ and choose $j\ge0$ with $1+jd\equiv0\bmod p$. Multiply $a,b$ respectively by $T^{jd/k},T^{jd/(2s)}$ so their new sum is $T^{1+jd}=(2c)^p$ for a unit $c$. At 2 set $a=c=1$ and solve for $b$, since $7^{-s}(2^p-\ell^k)\equiv1\bmod8$ is a $2s$th power in $\mathbb Z_2^\times$. Combine by CRT. Take growing primes $c$ in their class, then primes $a,b$ in their classes just below $((2c)^p/2)^{1/k}/\ell$ and $((2c)^p/(2\cdot7^s))^{1/(2s)}$. The prime number theorem in fixed progressions gives relative error tending to zero, and the three growth rates are distinct. [Prime-in-progression approximation](ThreePowers.md#a-test-at-a-surviving-signature)

For even $C$ and both left bases squarefree with odd exponents, every left prime divides $D=AB$. There is then no unramified left divisor at which to use the positive-density prime test. Even the dyadic class condition passes automatically when $p\nmid h(K)$. At $p=3$ this holds on a subset of lower relative density at least $1/2$ among squarefree $D\equiv7\bmod8$, by the same class-group mean with 2 split. For odd $C$ the ray-class construction shows why knowing the full order and increasing the precision at all left-base primes still lets extra prime factors into both coordinates. A second factorization forces an outside prime for four infinite families. Comparison at the supplied prime also excludes some cases that pass the exact-order and ray-class tests. [Generator prime divisors](GeneratorPrimeDivisors.md)
