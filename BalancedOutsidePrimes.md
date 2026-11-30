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

Lean checks the exact outside valuation, cancellation in the two branches of the local estimate, the prime sum, its square-root specialization and the base-separation inequality. The logarithmic estimates, prime count and construction enter the written proof through the cited results. [Lean lemmas](ThreePowers.lean)
