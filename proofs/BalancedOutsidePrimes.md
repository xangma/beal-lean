# Small prime factors of comparable powers

Let $A^r+B^s=C^u=H$ be a primitive positive equality, $r,s,u\ge3$. The bases exceed one by the consecutive-power theorem. Fix only a nonempty finite set $S$ containing the prime divisors of $C$. Write $L=\log H$. For $Y\ge2$ put

$$
 A_{\le Y}^{(s)}=\prod_{\substack{q\ {\rm prime},\ q\le Y\\q\nmid s}}q^{v_q(A)} .
$$

**Theorem.** There is an effective $K_S\ge1$ such that, whenever $A^r\ge\sqrt H$ and $s\ge17$,

$$
 \frac{\log A_{\le\sqrt{s}}^{(s)}}{\log A}\le \frac{8K_S}{\log s}. \tag{1}
$$

In particular, if $s$ is prime, *all* primes up to $\sqrt{s}$ are counted with their full multiplicities. For $s\ge\exp(32K_S)$ prime, at least three quarters of $\log A$ comes from primes greater than $\sqrt{s\log s/(32K_S)}$. Both conclusions apply in the other direction with $(A,r)$ and $(B,s)$ exchanged. Both size hypotheses hold throughout the middle third, since $H\ge16$. The exponent $u$ and all prime multiplicities in $C$ are free.

**Finite-search consequence.** For fixed $S$ and rational $\eta>0$, consider all equalities with $A_{\le\sqrt{s}}^{(s)}\ge A^\eta$. If $A^r\ge\sqrt H$, (1) gives $s\le\max(16,\exp(8K_S/\eta))$. The fixed-exponent height bound applied to the summand $B^s$ now bounds $H$ effectively in terms of $S,\eta$. If $A^r<\sqrt H$, the earlier perfect-power gap theorem bounds $H$ directly. Thus a single effective finite search covers this family at **every** relative size, even when the rest of $A$ and all of $B$ have unrestricted prime factors. A fourth power on either side and repeated exponents are allowed. [Fixed-exponent and small-gap height bounds](PerfectPowerGap.md)

## The estimate at an outside prime

Take an actual prime $q\mid A$ with $q\nmid s$. List the primes of $C$ as $\ell_1,\ldots,\ell_{n-1}$, set $a_i=v_{\ell_i}(H)$, and put $G=\prod_i\max(1,\log\ell_i)$. Primitivity makes $B$ and every $\ell_i$ units at $q$. The equality gives exactly

$$
 v_q\left(\prod_i\ell_i^{a_i}B^{-s}-1\right)=r v_q(A).
$$

Apply Yu's refined bound in Bugeaud's Theorem 1.3, formula (1.7), over $\mathbb Q$ with $B$ the last algebraic number, last coefficient $-s$, $B_n=s$ and $\delta=1/2$. Its hypothesis on coefficient valuations holds because $v_q(s)=0$. The product differs from one because the first summand is positive. Write $J=\max(3,s,a_1,\ldots,a_{n-1})$. The two entries in the maximum in (1.7) are

$$
 G\max(1,\log B)\log T,\qquad \frac{J}{2s c_3^n},
 \qquad T=2s c_4^{n^2}q^{n+1}G.
$$

The prefactor is $c_2^n q/(\log q)^2$, where the positive $c_i$ are effective constants in degree one. We have $J\le L/\log2$ and $\max(1,\log B)\le L/(s\log2)$. Thus **both** entries have a factor $L/s$. Taking a maximum over the finitely many actual supports contained in $S$ gives an effective $D_S$ such that

$$
 \frac{r v_q(A)\log q}{L}
 \le \frac{D_S q}{s}\left(1+\frac{\log(es)}{\log q}\right). \tag{2}
$$

For instance, put $N=|S|+1$, $G_S=\prod_{\ell\in S}\max(1,\log\ell)$ and take $c\ge\max(2,c_2,1/c_3,c_4)$. Then $D_S=c^{2N}G_S(N+2+\log(2c^{N^2}G_S))/\log2$ suffices in (2). This calculation retains the $J/s$ alternative in the theorem and the dependence on the moving prime $q$. The factor $1/s$ uses the same exponent in the height of $B$ and in the last coefficient. [Bugeaud, Theorem 1.3, (1.7)](https://arxiv.org/pdf/2209.00275#page=4) · [Yu, *p-adic logarithmic forms and group varieties III*](https://doi.org/10.1515/FORUM.2007.009)

When $A^r\ge\sqrt H$, multiply (2) by $L/(r\log A)\le2$ and sum. For $Y\ge4$ and prime $q\le Y$, one has $q/\log q\le Y/\log Y$. This follows from monotonicity above $e$ and $2/\log2=4/\log4$. Using $\pi(Y)\le2Y/\log Y$ gives, with $K_S=\max(1,4D_S)$,

$$
 \frac{\log A_{\le Y}^{(s)}}{\log A}\le
 K_S\frac{Y^2}{s\log Y}\left(1+\frac{\log(es)}{\log Y}\right). \tag{3}
$$

At $Y=\sqrt s$ the parenthesis is at most four. At $Y=\sqrt{s\log s/(32K_S)}$ with $\log s\ge32K_S$ we have $\sqrt s\le Y<s$ and the right side is at most $1/4$. This proves the theorem. For composite $s$, primes dividing $s$ can violate Yu's coefficient hypothesis and are omitted from (1)–(3). [Rosser–Schoenfeld, (3.6)](https://doi.org/10.1215/ijm/1255631807)

## What the right primes force together

At every $q\mid C$, the equality gives $v_q(H)\le v_q(A^{2r}-B^{2s})$ by the difference of squares. The two powers are distinct by coprimality. Apply the two-logarithm estimate of Bugeaud–Laurent to the independent units $A,B$ with coefficients $2r,2s$. With $x=L/(\log A\log B)$, its coefficient parameter is at most $\max(3,4x)$. Each height $\max(1,\log A)$ or $\max(1,\log B)$ costs at most $1/\log2$ times its logarithm. Summing the local estimates with weights $\log q$ gives $x\le E_S\log^2\max(3,4x)$, where $E_S\ge1$ is effective. This uses the full sum $\sum v_q(H)\log q=L$, including a prime contributing at least $L/|S|$. Since $\log y\le4y^{1/4}$ for $y\ge1$, we get

$$
 L\le J_S\log A\log B,\qquad rs<J_S L,\qquad J_S=(32E_S)^2 . \tag{4}
$$

This extends the product-of-heights conclusion to odd right bases and arbitrary multiplicities on fixed support. It still permits $r,s$ to grow when $L/(rs)$ grows. The earlier determinant compares two exponent vectors for the same three bases and leaves open the first vector as the bases vary. [Bugeaud, Theorem 1.4](https://arxiv.org/pdf/2209.00275#page=5) · [Even-term estimate](ThreePowers.md) · [Four-candidate bound](BalancedCharacters.md)

There is a second finite-search subrange for balanced summands. From $|r\log A-s\log B|\le\log2$ and $s<J_S\log A$ we obtain

$$
 |r-s|\le J_S|\log(B/A)|+\frac{\log2}{\log A}.
$$

Label the larger outside base $A$, so $A\ge3$. Consequently $|\log(B/A)|\le1/(4J_S)$ forces $r=s$, since $\log2/\log3<3/4$. For reduced exponents this leaves $4$ or an odd prime $r$ with $2r\mid q-1$ for some $q\in S$. Indeed $(A^r+B^r)/(A+B)\ge2^{r-1}>r$ in the odd case. Its common prime divisors with $A+B$ divide $r$ by reduction modulo that prime. If $r\mid A+B$, binomial expansion gives $v_r(A^r+B^r)=v_r(A+B)+1$. If $r\nmid A+B$ then $r\nmid H$ by Fermat's theorem. Thus some prime $q\mid H$ outside $r(A+B)$ divides the quotient, and $-A/B$ has order $r$ modulo $q$. Such $q$ is odd. The fixed-exponent theorem now bounds the height on this interval for the outside base ratio, independently of where $C$ lies.

**Every dyadic right base admits an explicit exclusion.** If $C=2^h$, the earlier even-term estimate gives (4) with $J_S=10{,}000$. The two outside bases are distinct odd integers exceeding one, so the larger is at least five. Thus $|\log(B/A)|\le1/20{,}000$ forces $r=s$ by the same inequality. For an even common exponent $H\equiv2\bmod8$. For an odd common exponent $(A^r+B^r)/(A+B)$ is odd and greater than one. Both are impossible for this right base. This excludes every balanced equality in the stated interval for all $h,u\ge1$ with $hu\ge3$ and all $r,s\ge3$. [Dyadic height bound](ThreePowers.md#a-height-restriction-from-the-even-term)

## Testing what the estimates leave open

Even for **each fixed $C\ge2$**, the full local order conditions at its primes, arbitrary prescribed finite congruence depths there and the size inequality (4) permit balanced candidates with all three prime exponents tending to infinity. The construction also distinguishes the new exclusion from candidates that pass (1).

Choose distinct large odd primes $r,s$ prime to $C$. For each $q\mid C$ prescribe a depth $m_q\ge2$, at least three if $q=2$. Let $g_q=1+q$ for odd $q$ and $g_2=5$. Prescribe

$$
 -A\equiv g_q^s(1+q^{m_q}),\qquad B\equiv g_q^r\pmod{q^{m_q+1}} .
$$

Expansion gives $v_q(A^r+B^s)=m_q$. At every precision $q^j$, the orders of $(-A)^r$ and $B^s$ are both $q^{\max(0,j-c_q)}$, where $c_q=1$ for odd $q$ and $c_2=2$. Indeed both units differ from one to exact depth $c_q$, and raising such a unit to the $q$-th power raises the depth by one. They each generate the full subgroup congruent to one modulo $q^{c_q}$ at higher precision. These subgroup orders are relatively prime across the different $q$, so the order agreement also holds at the full right modulus. [Prime-power unit groups](https://kconrad.math.uconn.edu/blurbs/gradnumthy/primepowerunitsandGLnQ.pdf)

Fix a prime $\lambda\nmid2C$. Put $A=d\lambda^v a$, $B=b$, with $d=1$ for even $C$ and $d=2$ for odd $C$. Let $u$ tend to infinity through other primes. Choose $v=0$ or a multiple of $\varphi(\prod q^{m_q+1})$ nearest to $L/(2r\log\lambda)$. In either case the CRT gives fixed unit progressions for $a,b$. In these progressions take distinct primes with

$$
 (2H/5)^{1/r}<d\lambda^v a<(H/2)^{1/r},\qquad
 (2H/5)^{1/s}<b<(H/2)^{1/s}.
$$

For each fixed $r,s$ these intervals for $a,b$ have fixed positive relative width and lower endpoints tending to infinity. The prime number theorem in fixed progressions supplies the primes and avoids $2C\lambda$. Increase $r,s$ in stages and choose $u$ large enough at each stage that $rs/L\to0$, the outside primes $a,b$ exceed $r^2+s^2$, and $u v_q(C)>m_q$ for every $q\mid C$. Any specified sequence of depths can be allotted before choosing $u$. Both powers are strictly below $H/2$, so no constructed pair is an equality. [Prime number theorem in progressions, Bennett et al., §1](https://personal.math.ubc.ca/~gerg/papers/downloads/EBPAP.pdf)

For the positive choice of $v$, the fixed prime $\lambda$ contributes asymptotically half of $\log A$, violating (1) for large $s$. Both outside bases still have unbounded primes of multiplicity one. In comparison, Bugeaud's greatest-prime-factor theorem bounds $s$ if the squarefree part $g$ of $A^r$ is fixed, by writing $H=B^s+gz^2$. Its constant depends on $g$. If the primes of $g$ belong to a fixed finite set, the finitely many $g$ give an effective height bound by the fixed-exponent theorem. For $v=0$, the large outside primes carry asymptotically all of each logarithm, passing the small-prime restriction on both sides (take $L$ arbitrarily large at each stage). Their actual units fail the remaining congruence digits despite having equal orders at all precisions. Thus the estimates give no general bound for $\min(r,s)$ depending on $S$ alone. In the middle third the sum is between $2H/3$ and $4H/3$, so satisfying the full congruence at every prime of $C$ would already give equality. Excluding it when both outside bases carry their weight at large primes remains open in this argument. [Bugeaud’s greatest-prime-factor theorem](https://www.sciencedirect.com/science/article/pii/S0764444298800268)

Lean checks the exact outside valuation, cancellation in the two branches of the local estimate, the prime sum, its square-root specialization and the base-separation inequality. The logarithmic estimates, prime count and construction enter the written proof through the cited results. [Lean lemmas](../lean/ThreePowers.lean)

## Large prime powers when the companion exponents vary

In a primitive positive equality $A^r+B^s=C^u=H$, choose any term $N=U^a$ and denote its companions by $V^k,Y^m$. Write $L=\log H$, $T=km/L$ and $N_{>y}=\prod_{\ell\mid N,\,\ell>y}\ell^{v_\ell(N)}$. All logarithms are natural. The labels may independently be $4$ or odd primes, with arbitrary prime multiplicities. The bases exceed one by the consecutive-power theorem, since $9$ has no representation with exponent at least three. [Unit cases](ThreePowers.md)

**Theorem.** There is an effectively computable absolute $K\ge35$ such that, for $T\ge16$,
$$
 \frac{\log(H/N_{>T^{1/4}})}{L}\le\frac{500K}{T^{1/4}}. \tag{7}
$$
Consequently for each $0<\varepsilon<1$ a threshold is
$$
 T_0(\varepsilon)=\max\{2,500K/\varepsilon\}^4.
$$
If $T\ge T_0(\varepsilon)$, the prime powers of $N$ above $T^{1/4}$ have product at least $H^{1-\varepsilon}$. The constant is uniform in all three prime supports and in the relative sizes of the summands.

**The cost at each place.** Put $D=(\log V)(\log Y)$, $t=L/D$ and $M=10+\log t$. Since $k\log V,m\log Y\le L$, we have $t\ge T$ and $k/\log Y+m/\log V\le2t$. Work with $T\ge16$.

For every prime $\ell\mid N$, both $V,Y$ are $\ell$-units. They are multiplicatively independent since they are coprime integers greater than one. When $N$ is the sum, $N$ divides the difference of the squares of its two summands. When $N$ is a summand, it is the absolute difference of its companions and again divides the difference of their squares. In each placement the squared difference is nonzero. Thus
$$
 v_\ell(N)\le v_\ell(V^{2k}-Y^{2m})
       \le c\,\ell\, h^*(V)h^*(Y)(\log B')^2,\qquad
 B'=\max\{3,2k/h^*(Y)+2m/h^*(V)\}.
$$
The second inequality is Bugeaud's Theorem 1.4 in field degree one, with effective absolute $c$. Here $h^*(V)=\max(1,\log V)\le\log V/\log2$, and likewise for $Y$. We have $B'\le4t$ and $\log(4t)\le M$. This applies also at $\ell=2$ and at primes dividing $km$. [Bugeaud, Theorem 1.4](https://arxiv.org/pdf/2209.00275#page=5)

At the real place, $N\ge H/2$ gives $\log(H/N)\le\log2$, including $N=H$. If $N<H/2$, the companions are $H$ and $H-N$. Then $0<\Lambda=|k\log V-m\log Y|=\log(1+N/(H-N))\le2N/H$. By Hu–Le's Lemma 2.1,
$$
 -\log\Lambda\le32.31D\,\max\{10,\,0.18+\log(k/\log Y+m/\log V)\}^2
 \le32.31D M^2 .
$$
It follows that $\log(H/N)\le\log2+32.31D M^2$ in every placement. Since $D\ge(\log2)^2$, we may take $K=\max\{35,c/(\log2)^2\}$ for both estimates. [Hu–Le, Lemma 2.1 and (2.7)](https://arxiv.org/pdf/1702.03424#page=2) · [Earlier real estimate at the even term](ThreePowers.md#a-height-restriction-from-the-even-term)

**Summing through a growing cutoff.** For real $y\ge2$, $\sum_{\ell\le y}\ell\log\ell\le4y^2$, with the sum over primes. Indeed, choose $2^{j-1}<y\le2^j$. The primes in $(2^{h-1},2^h]$ have product dividing $\binom{2^h}{2^{h-1}}\le2^{2^h}$. Summing their logarithms for $1\le h\le j$ gives $\sum_{\ell\le y}\log\ell<2^{j+1}\log2<4y$. Multiplying by $y$ proves the bound. Adding the loss at the real place and the actual local contributions gives
$$
 \frac{\log(H/N_{>y})}{L}
 =\frac{\log(H/N)+\sum_{\ell\mid N,\,\ell\le y}v_\ell(N)\log\ell}{L}
 \le K(1+4y^2)\frac{(10+\log t)^2}{t}. \tag{8}
$$
Take $y=T^{1/4}$ and $w=t^{1/8}$. Then $1\le y\le w^2$, and $\log w\le w-1$ gives $10+\log t=10+8\log w\le10w$. Consequently
$$
 y(1+4y^2)(10+\log t)^2\le500 y^3 w^2\le500w^8=500t.
$$
This proves (7) with all multiplicities included. The constant $c$ is effective in the cited theorem and is left unevaluated. [Lean checks for the three divisibilities, sum and cutoff](../lean/ThreePowers.lean)

**Use of the three powers.** For one choice of $N$, the proof only needs its two companions to be exact powers with coprime bases greater than one. It applies equally to their sum and positive difference, with $H$ the largest of the three terms. In a three-power equality it applies at every term with its own $T$. In particular let $T_*=\min(rs,ru,su)/L$. If $T_*\ge T_0(\varepsilon)$, then at the common cutoff $y=T_*^{1/4}$ each term contributes at least $H^{1-\varepsilon}$. The three supports are disjoint, so $(A^r B^s C^u)_{>y}\ge H^{3(1-\varepsilon)}$ and each base supplies a different prime greater than $y$. The conclusion allows one prime of high multiplicity to supply this size in each term.

The earlier fixed-support estimate (4) bounds $rs/L$ with a constant depending on all the primes of $C$. Estimate (1) controls a small-prime share of a large summand with that same support fixed. Here all supports may grow: in any chosen term, even a small summand, $(H/N)\,N_{\le y}\le H^\varepsilon$ at $y=T^{1/4}$ once $T\ge T_0(\varepsilon)$. This excludes a larger combined loss from the summand's size and its small primes even if its remaining support is unbounded. The unresolved cases include bounded $T$ and terms whose prime powers above the cutoff already supply the required size. An absolute height bound would require additional information on those alternatives. [Research record](../research/results/support.md#large-prime-factors-with-varying-companion-exponents)

## Height from all three prime supports

Let $(Z_1,Z_2,Z_3)=(A^r,B^s,C^u)$ and $Z_1+Z_2=Z_3=H$ be primitive and positive. Write $e_i=r,s,u$ in that order, $R_i=\operatorname{rad}(Z_i)$, $k_i=\omega(R_i)$, $R=R_1R_2R_3=\operatorname{rad}(ABC)$ and $T=1+\log R$. Each base exceeds one, so each $k_i\ge1$. Repeated exponents, fourth powers and arbitrary prime multiplicities are allowed. Set

$$
 V=\prod_i(1+e_i)^{k_i},\qquad k=\sum_i k_i,\qquad
 E=k+2(k_1k_2+k_1k_3+k_2k_3).
$$

**Theorem.** For an effective absolute $K\ge2$ and a constant $K_\epsilon\ge1$ for each $\epsilon>0$,
$$
 V\ \le\ V\prod_{i=1}^3
 \frac{1+\log Z_i/\log R_i}{1+e_i}
 \ \le\ \tau(Z_1Z_2Z_3)
 \le\ \min\{R(KT)^E,\ K_\epsilon R^{8/3+\epsilon}\}. \tag{5}
$$
Here $\tau$ counts positive divisors. For each fixed rational $\eta>0$, the extra condition $V\ge R T^{(1+\eta)E}$ gives the effective cutoff $1+\log R\le K^{1/\eta}$. Stewart–Yu then bounds $H$ effectively in terms of $\eta$ alone. This also covers $V\ge R^{1+\gamma}$ whenever $2E\log T\le\gamma\log R$, by taking $\eta=1$. For any fixed bound on $k$ and any fixed $\gamma>0$, the latter inequality holds above a computable radical. For example, $1+e_i\ge\ell^{1+\gamma}$ at each prime $\ell\mid Z_i$ suffices for the product condition. The primes themselves can move. With $k$ unrestricted, $V\ge R^{8/3+\eta}$ gives $R\le K_{\eta/2}^{2/\eta}$. This cutoff uses Pastén's unevaluated constant. Each condition also suffices with the larger lower bound in (5) in place of $V$. These are finiteness statements at every summand size. Their finite ranges have not been searched.

**Proof.** Each prime of $Z_i$ contributes at least $1+e_i$ to $\tau$. At one of these primes $v_\ell(Z_i)$ is at least $\log Z_i/\log R_i$, the mean of the valuations with weights $\log\ell$. Use this prime in each of the three disjoint supports. This proves the two lower bounds. In particular the exact right power contributes $(1+u)^{k_3}$ even when $C$ has large prime divisors of multiplicity one.

For $\ell\mid Z_i$, take the other two terms $Z_j,Z_h$. They are distinct coprime $\ell$-units. The equality gives $Z_i\mid Z_j^2-Z_h^2$, including when $Z_i=H$. Express $(Z_j/Z_h)^2$ using their $n=k_j+k_h\ge2$ rational prime divisors. Its coefficients have absolute value at most $2L/\log2$, where $L=\log H$. The first, unrestricted inequality of Yu's estimate in Bugeaud's Theorem 1.3 gives
$$
 v_\ell(Z_i)\ \le\ v_\ell((Z_j/Z_h)^2-1)
 < c^n\ell\,T^n\log\max(3,2L/\log2).
$$
Here $c\ge2$ is effective and absolute in degree one, since each generator has modified height at most $T$. This inequality applies also at $2$ and at primes dividing the exponents. [Yu's logarithmic forms](https://doi.org/10.1515/FORUM.2007.009) · [Bugeaud, Theorem 1.3, first inequality](https://arxiv.org/pdf/2209.00275#page=4)

Take $c_0\ge1$ in Stewart–Yu's $L\le c_0 R^{1/3}(\log R)^3$ for this same sum. Then $\log\max(3,2L/\log2)\le J T$ with $J=4+\log(3+2c_0/\log2)$. Since $1+v_\ell(Z_i)\le2v_\ell(Z_i)$, we obtain $1+v_\ell(Z_i)\le\ell(KT)^{n+1}$ for $K=\max(c,2J)$. Multiplying over the actual primes gives $\prod\ell=R$ and $\sum_i k_i(1+k-k_i)=E$. Pastén gives the second upper bound directly for the divisor count of this same coprime sum. Dividing the first upper bound by $R T^E$ proves the effective cutoff. All constants in it come from degree-one estimates, with the support dependence displayed in $E$. [Stewart–Yu, Theorem 1](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf#page=2) · [Pastén, Theorem 1.11 and Proposition 15.1](https://arxiv.org/pdf/1705.09251#page=9)

When both summands exceed or equal $\sqrt H$, put $V_0=\prod_i(1+e_i)^{k_i-1}$. The lower bound in (5) gives the height inequality
$$
 L^3\le \frac{4\,\tau(Z_1Z_2Z_3)}{V_0}
               \log R_1\log R_2\log R_3 . \tag{6}
$$
In particular, if $0<\gamma<1$, $T\ge K$, $4E\log T\le\gamma\log R$ and $V_0\ge R^\gamma$, then $L\le (4/27)^{1/3}R^{1/3-\gamma/6}\log R$. Indeed (5) gives $\tau\le R^{1+\gamma/2}$, and the three radical logarithms have sum $\log R$. This improves the Stewart–Yu exponent for **$\log H$** on the stated family.

### The complementary height range

On an actual equality with all three bases squarefree, $\tau=V$ and $\log R_i=(\log Z_i)/e_i$. Substituting the **exact** divisor count into (6) cancels all prime counts and yields
$$
 L^2\le4(1+1/r)(1+1/s)(1+1/u)\log Z_1\log Z_2.
$$
This follows already from $\log Z_1,\log Z_2\ge L/2$. Any gain for such an equality has to use the upper bounds in (5) or another arithmetic input.

The earlier fixed-exponent bound $L_r(R_3)$ and gap bound $U(R_3,\delta)$ depend on the primes of the right base. If $H/3\le\min(Z_1,Z_2)\le H/2$, the greatest admissible gap exponent is $\log(H/\min(Z_1,Z_2))/L\le\log3/L$. At unbounded heights this leaves no fixed positive $\delta$. The small-prime share bound (1) also retains the support of $C$ in $K_S$. [Perfect-power gap bounds](PerfectPowerGap.md#bounding-the-height-from-the-right-base)

These numerical restrictions can coexist with unbounded $L/\log R$. At stage $j>30$ choose three distinct odd primes $r,s,u>j$. Keeping them fixed, take $C=2q$ for an arbitrarily large odd prime $q$, and $H=C^u$. Choose different odd primes $A,B$ outside $C$ with
$$
 3/5-1/j<A^r/H<3/5,\qquad 2/5-1/j<B^s/H<2/5.
$$
For each root the interval has fixed positive relative width at this stage, so the prime number theorem supplies the choices as $q$ grows. Take $q$ large enough that $L>jrs$, both outside primes exceed $r^2+s^2$, and $L=u\log(2q)$ lies below both fixed-exponent bounds (2) of the gap note, which grow at least as a positive power of $2q$ for each fixed left label. Then (1) has zero small-prime share on both sides, and (4) holds by taking $q$ still larger. All bases are squarefree, hence $\tau=V=(1+r)(1+s)(1+u)^2$ is fixed at each stage. Take $R>V$ to satisfy both upper bounds in (5). Moreover $\log R=(1/r+1/s+1/u)L+O(1/r+1/s)$, so $L/\log R\to\infty$. Eventually $H\ge2^{80}$ and $R^{105}<H^{71}$ while $H^6>2^{96}R^7$. The positive sums approach $H$ in relative size from below. Their strict inequality $A^r+B^s<H$ limits this control to the numerical implications.

No implication from the equality to either lower threshold for $V$ is established. To conclude from (6) in the balanced case, one still needs control of the divisor count relative to $V_0$ and the three radical logarithms strong enough to bound $L$ linearly in $\log R$ with the required coefficient. The absolute estimate $H^6\le2^{96}R^7$ remains open. Lean checks the three difference-of-squares divisibilities, the weighted product lower bound, the multiplication of local bounds and the cutoff deduction. The logarithmic estimates enter through the cited theorems. [Height target](FullConjecture.md#a-height-estimate-that-would-suffice) · [Lean lemmas](../lean/ThreePowers.lean)
