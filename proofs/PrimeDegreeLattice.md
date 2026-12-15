# A bound for the larger exponent in every reduced degree

[Exponent record](../research/results/binomial.md#prime-exponent-cutoff-in-reduced-degrees) · [Height record](../research/results/binomial.md#linear-degree-cost-for-the-triple-logarithm) · [Finite checks](../scripts/verify_prime_degree_lattice.py)

## Exponent bound

Let $N,V,Z>1$ be pairwise coprime integers with
$$
 V^k-\varepsilon N=\delta Z^m,\qquad \varepsilon,\delta\in\{1,-1\},
 \qquad k=4\ \text{or an odd prime},\qquad m>k\ \text{prime}.
$$
When $k=4$ require that $N$ be nonsquare. For a primitive three-power sum this follows from the [fourth power and square theorem](FourthPowerAndSquare.md), since a third term with label $m\ge5$ is impossible there. Otherwise $N$ can be arbitrary, even a $k$th power.

Write $d=\log\operatorname{rad}N$, $S=1+d$, $C=100k$ and, over primes dividing $N$, set
$$
 g_q=\gcd(k,v_q(N)),\qquad D=\prod_q q^{(k-g_q)/2},\qquad
 u_q=q^{g_q-1},\qquad L=\max_q u_q.
$$
Then
$$
 \boxed{m\le C^{50k} D L S^{k+1}},\qquad
 \log m\le300 k(d+\log k).                                           \tag{1}
$$
Indeed $DL\le(\operatorname{rad}N)^{k-1}$ by adding the two exponents at each prime. If every depth is coprime to $k$, $DL=(\operatorname{rad}N)^{(k-1)/2}$. Only the **largest** local cost enters. The [cubic estimate](CubicRadicalCutoff.md) has a much smaller constant in its range.

Put $H=k^{-1}\log\max(N,V^k)$, $X=k^{-1}\log N$. Then $kH\ge(m-1)\log2$ and $H\ge\log2$. Write $h$ for absolute logarithmic height. We construct a number field $F$ and a nontorsion $W$ of norm one. Write $w$ for the number of roots of unity in $F$, so $w\le2k^2$ by $\varphi(w)\le k$ and $\varphi(w)^2\ge w/2$ (factor prime by prime). We estimate $E=W^{2w}$.

## Two choices of the number

First suppose $N$ is not a $k$th power. Put
$$
 \alpha^k=\varepsilon N,\qquad F=\mathbb Q(\alpha),\qquad
 f=V-\alpha,\qquad W=f^k/(\delta Z^m).
$$
Some $g_q=1$ by the hypotheses, so the denominator of $v_q(\alpha)$ forces degree $k$. Thus $\mathrm N f=\delta Z^m$. The distances of the $k$ conjugates of $\alpha$ from $V$ cannot all coincide, as two distinct circles meet in at most two points. Hence $W$ is nontorsion. Writing it as a product of $k-1$ ratios of conjugates gives $h(W)\le(k-1)(H+\log2)\le2kH$. In each ratio the numerator and denominator are integral and bounded by $2e^H$ at every embedding.

If $N$ is a $k$th power then $k$ is odd. Write $A^k=\varepsilon N$ with $A$ an integer. For a primitive $k$th root $\zeta$ put
$$
 F=\mathbb Q(\zeta),\qquad W=(V-A\zeta)/(V-A\zeta^{-1}).
$$
Now $h(W)\le H+\log2$. The integer $|(V^k-A^k)/(V-A)|$ is at least $\max(V,|A|)^{k-1}/2>k$ by the geometric sum for $A>0$ and direct division for $A<0$. Its $k$-adic order is at most one by the binomial expansion when $k\mid V-A$, and zero otherwise. At a prime other than $k$ dividing this integer, the factors $V-A\zeta^i$ have disjoint support since $V,A$ are coprime. Conjugating gives a place where $W$ has positive order. In particular $W$ is nontorsion.

Both cases give, with $v_q(q)=1$ at any chosen place over $q\mid N$,
$$
 v_q(E-1)\ge v_q(N)/k,\qquad
 H-X\le\log(100kw)+\log^+|1-E|^{-1}.                               \tag{2}
$$
In the first case use $W=(1-z)^k/(1-z^k)$ for $z=\alpha/V$, in the second $W=(1-\zeta z)/(1-\zeta^{-1}z)$ for $z=A/V$. At finite places $v_q(z)=v_q(N)/k>0$. At infinity, if $H-X>\log(100kw)$, then $|z|=e^{X-H}<1/(100kw)$, whence $|1-W|\le4k|z|$ and $|1-E|\le 16kw|z|$ by binomial expansion.

## Field and ideal bounds

In the degree $k$ case an integral lattice has basis
$$
 \alpha^i\Big/\prod_{q\mid N}q^{\lfloor i v_q(N)/k\rfloor},\qquad 0\le i<k,
$$
since the $k$th powers are integers. In the discriminant of the power basis, of magnitude $k^k N^{k-1}$, dividing by the squared denominators leaves $k^k D^2$ since the fractional parts sum to $(k-g_q)/2$ at $q$. The field discriminant divides this. For the cyclotomic field use $|\Delta_F|=k^{k-2}$ and $D=1$. By [Bérczes et al., Lemma 3.1](https://arxiv.org/pdf/2310.09704#page=7), with regulator one in rank zero,
$$
 R_F\ge0.2,\qquad h_F R_F\le\sqrt{|\Delta_F|}\max(1,\log|\Delta_F|)^{[F:\mathbb Q]-1}
 \le C^{3k}D S^{k-1}.                                               \tag{3}
$$
Here $h_F$ is the class number and $\log|\Delta_F|\le k(\log k+d)$. We may assume $m\nmid h_F$ and $m\ge q$ for every $q\mid N$, since otherwise (1) follows directly from (3) or $DL\ge q$.

In the cyclotomic case the fractional ideal of $W$ is an $m$th power. Away from $k$ this follows from disjoint support and the product $\delta Z^m$, and at $k$ complex conjugation fixes the unique place. Thus $W=u c^m$ with $u$ a unit since $m\nmid h_F$. The unit $u/\bar u$ is torsion by its absolute values. Since $\bar W=W^{-1}$,
$$
 E=z_1^m,\qquad z_1=(c/\bar c)^w,\qquad h(z_1)=2w h(W)/m .
$$
This already gives our required one-generator representation.

In the remaining case write $p$ for the prime dividing $k$. Let $\mathcal S$ consist of the places above $p$ if $p\mid Z$, and be empty otherwise. Away from $\mathcal S$ the ideal of $f$ is an $m$th power. Indeed above primes of $Z$ other than $p$, the conjugate factors have disjoint support in the splitting field. Descent preserves divisibility by $m$ as the extension over $F$ has degree at most $\varphi(k)<m$. Since the localized class group is a quotient of the class group we get
$$
 f=u c^m,\qquad W=U y^m,\qquad U=u^k/\mathrm N u,\quad y=c^k/\mathrm N c,
$$
with $u$ an $\mathcal S$-unit and $U,y$ of norm one. When $p\mid Z$, the polynomial $T^k-\varepsilon N$ has a root over $\mathbb Q_p$ by Hensel at $V$, since $m>2v_p(k)$. Dividing the variable by this root gives the factors of $T^k-1$. The local fields are $\mathbb Q_p,\mathbb Q_p(\zeta_p)$ for odd $k$, or $\mathbb Q_2,\mathbb Q_2,\mathbb Q_2(i)$ for $k=4$. All have residue degree one.

## A basis with controlled coefficients

Here is the geometric estimate in arbitrary rank $n$. In a Euclidean lattice $\Lambda$ take successive shortest independent vectors $v_i$ of lengths $\lambda_i$ (each shortest outside the preceding span). Then
$$
 \prod_i\lambda_i\le n^{n/2}\det\Lambda .
$$
Indeed use orthonormal axes adapted to these spans. The open box with side lengths $\lambda_i/\sqrt n$ has no two points differing by a nonzero lattice vector. For last nonzero coordinate $j$ the difference would have length less than $\lambda_j$. Project the box modulo the lattice to get the inequality.

In the intersection of the lattice with each successive span, lift a generator of the quotient by the preceding intersection. This quotient is infinite cyclic by saturation and the rank difference. Subtract earlier basis vectors in reverse order to make the Gram–Schmidt coefficients at most $1/2$ in absolute value. Write $b_i$ for the resulting basis and $r_i$ for its orthogonal lengths. Projection of $v_i$ has length at least $r_i$, so $r_i\le\lambda_i$. Comparing products gives
$$
 r_i\ge n^{-n/2}\lambda_i,\qquad
 \|b_i\|\le\sqrt n\,\lambda_i,\qquad
 \prod_i\|b_i\|\le n^n\det\Lambda .                                  \tag{4}
$$
Passing from orthogonal to basis coefficients increases the maximum by a factor at most $2^n$, by triangular back substitution. If final coordinates lie in $b\mathbb Z$ for $b>0$, the vector $(0,\ldots,0,mb)$ has basis coefficients bounded by $2^n n^{n/2}m$ whenever it belongs to the lattice. Indeed before the first $v_i$ with nonzero final coordinate its orthogonal coefficients vanish, and from that index on $\lambda_j\ge b$.

## Applying the basis

For degree $k$, use the group of norm-one $\mathcal S$-units modulo torsion. Map it by $\ell$ to the logs of the archimedean absolute values, doubled at complex places, and the integral orders in $\mathcal S$ multiplied by $\log p$. Omit one coordinate of each nonempty block, as each block sums to zero. Then $k h(v)\le\|\ell(v)\|_1$ since the full absolute sum is $2k h(v)$. With $s=|\mathcal S|$, $t=\max(0,s-1)$ this lattice has
$$
 r=r_1(F)+r_2(F)-1+t\le k,\qquad
 \det\ell\le 2R_F h_F(\log p)^t.
$$
Indeed the ordinary unit lattice has determinant $R_F$ before imposing the norm sign. The sum-zero order vectors giving principal divisors form a subgroup of index at most $h_F$, by mapping into the ideal class group. Lifting a basis gives a block triangular determinant, and restricting from norm $\pm1$ to norm one costs at most two in total. For the rank, an odd degree here gives one real embedding and $t\le1$, and a quartic gives at most two real embeddings and $t\le2$.

* If $Z$ has a prime divisor outside $p$, the number $y$ is independent of this group. Above such a prime $W$ has a nonzero order by disjointness of its conjugate factors in the splitting field. Represent $v y^j$ by
$$
 \left(\ell(v)-(j/m)\ell(U),\ jH/m\right).
$$
The determinant is multiplied by $H/m$ and $W$ is represented by $(0,\ldots,0,H)$. Raising $v y^j$ to $m$ gives $v^m U^{-j} W^j$, so the height is at most $3k$ times the Euclidean length by the bound on $h(W)$.
* If $Z$ is a power of $p$, use just $\ell$, since $W$ belongs to the group. Its vector has length at most $2k h(W)\le4k^2H$.

In both cases every nonzero lattice vector has length at least $C^{-6}$. For nonzero final index $j$ in the enlarged lattice use $H/m\ge(\log2)/(2k)$. Otherwise use [Blanksby–Montgomery, as stated in (2)](https://arxiv.org/pdf/1511.00607#page=2), giving $h(v)\ge1/(52k^2\log(6k))$ for nontorsion $v$, and the norm comparison above.

Take generators $z_i$ corresponding to (4), with $1\le n\le k+1$. They are multiplicatively independent. Raising to $2w$ kills the possible torsion in the representation of $W$. Put $A_i=C^8\|b_i\|$, and let $J=4kH$ in the pure $p$ case and $J=m$ otherwise. Write $T=10+\log J$. Then
$$
 E=\prod_i z_i^{c_i},\quad B=\max(3,\max_i|c_i|),\quad
 \log B\le C^4 T,\qquad A_i\ge\max(3,h(z_i)),
$$
$$
 \prod_i A_i\le C^{15k} R_F h_F
 \begin{cases}
  1 & \text{pure }p,\\
  H/m & \text{otherwise}.
 \end{cases}                                                        \tag{5}
$$
Indeed before multiplication by $2w$ the coefficient bound is $2^n n^{n/2}m$ in the enlarged lattice and $2^n n^{n/2} C^6\cdot4k^2 H$ in the pure case by (4). For the product use $2C^{8n} n^n(\log p)^t\le C^{15k}$. The one-generator cyclotomic case also meets (5) with $J=m$, $A_1=C^8 H/m$, using (3) and $H/m\ge(\log2)/(2k)$. In all cases $J\ge m$ and each generator is a local unit above every $q\mid N$.

## Local estimates

We show
$$
 v_q(E-1)\le C^{12k} u_q T\prod A_i\quad(q\mid N),\qquad
 \log^+|1-E|^{-1}\le C^{12k} T\prod A_i.                              \tag{6}
$$
If all $|c_i|\le2$, use $h(E-1)\le2\sum A_i+\log2$ and the local weight at least $1/k$ directly.

For odd $q$ in degree $k$ choose a place of least residue degree $f_q$, with ramification index $e_q$. At each place, $k/g_q$ divides the ramification index by the valuation of $\alpha$. Thus the sum of residue degrees is at most $g_q$. With multiple places we have $q^{f_q}\le u_q$. For a unique place we use [Yu, Theorem 1, (1.6), (1.9), (1.22)–(1.24)](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf#page=8). In his residue index $\delta_Y$, every generator before reduction has rational norm $\pm1$. This holds for torsion and for the extracted roots of products of our generators, since it holds after taking powers. These elements are local units for the same reason. The residue norm raised to $e_q$ is the reduction of the rational norm, by filtering the integers modulo $q$ by powers of the unique prime. Thus the subgroup has order at most
$$
 2e_q(q^{f_q}-1)/(q-1)\le4k u_q.
$$
In either case $q^{f_q}/\delta_Y\le8k u_q$.

Apply that theorem at odd $q$ with the independent generators from (5), so the height product is just the product of ordinary heights. The auxiliary prime is two and the restriction for residue characteristic two does not enter. Set $a=f_q\log q>1$, so $a\le k\log m$. In [the tables (1.28), (1.30)](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf#page=9) take $a^{(1)}\le14,c^{(1)}\le3000$. The maxima in (1.9) are at most $8k u_q$ and $C^2 a$ respectively. After dividing by $a$ and dropping the other denominators the coefficient on $u_q T\prod A_i$ is at most
$$
 (n+1)\cdot3000\cdot14^n n^n(n+1)^{n+1}k^{n+2}\log k
 \cdot8k C^2\cdot C^4\le C^{12k}.
$$
The integral order dominates $v_q$.

At two, and at all primes in the cyclotomic case, use [Gherga–Siksek, Theorem 5.4](https://msp.org/ant/2025/19-4/ant-v19-n4-s.pdf#page=69). Here $q^{f_q}\le2^k u_q$ since the cyclotomic degree is $k-1$ and then $g_q=k$. At infinity use [their Theorem 5.5](https://msp.org/ant/2025/19-4/ant-v19-n4-s.pdf#page=70) with modified heights at most $2A_i$. To spell out the constants, upper bounds for the finite and infinite coefficients after removing $u_q T\prod A_i$ and $T\prod A_i$ respectively are
$$
 \begin{aligned}
 &(44k)^{2n+2} n^3 \log(2nk)\log(2k) k^n 2^k C^4/(\log 2)^2,\\
 &6\cdot30^{n+4}(n+1)^6 k^{n+2}\log(ek)\,2^n\cdot2 C^4 .
 \end{aligned}
$$
The two powers of $\log2$ allow for the finite normalization and the denominator in the estimate. Both expressions are at most $C^{12k}$ using $n\le k+1$, $k\ge3$. In the single-generator case one can also include $1$ with parameter $3$ in these last two estimates, with the extra factor $3$ absorbed by the same bound. This proves (6).

## Eliminating the height

Since $X=\sum_{q\mid N} v_q(N)\log q/k$, (2) and (6) give
$$
 H\le C^{14k} L S T\prod A_i.
$$
In the enlarged lattice and the cyclotomic case cancel $H$ using (5). In the pure case multiply by $4k$ and use monotonicity of $x/(10+\log x)$ from $m$ to $4kH$. Substituting (3) in either case yields
$$
 m\le C^{35k} D L S^k(10+\log m).
$$
For $t'=10+\log m$ this gives $t'-\log t'\le10+35k\log C+2kS$. Since $\log t'\le t'/2$, we have $t'\le C^4 S$. This proves (1), using $\log C\le4(d+\log k)$ and $\log S\le d$ for its second inequality.

## Consequence for the triple logarithm

Take a positive primitive sum of three nonunit powers with exponents at least three. Pick **any** term $N$, independently reduce the labels of the other two to four or odd primes, and order them as $k\le m$. Write $H_0$ for the largest term and $\log_j$ for iterated natural logs. Then
$$
 \boxed{\log_3 H_0\le512 k(d+\log k).}                                 \tag{7}
$$
Indeed $\log m\le300 k(d+\log k)$ holds by (1) or trivially for $m=k$ and $m=4$. The [conjugate trace bound](TraceUnitHeight.md) gives $\log_2 H_0\le 2^{10}k^2 m(d+\log(km))$ in every placement. Taking logs proves (7), since for $b=d+\log k\ge1$ we have $\log(b+\log m)\le\log(301kb)$.

Write $\rho=\log\operatorname{rad}(NVZ)/\log H_0\in(0,1]$ and $P_*$ for the least of the largest prime factors of the three bases. We obtain
$$
 \log_3 H_0\le 2048\,\rho^{-1}\big(d+\log(4/\rho)\big),\qquad
 \boxed{\log_3 H_0\le4096\,\rho^{-1}\big(P_*+\log(4/\rho)\big).}        \tag{8}
$$
If $\log H_0\le2d/\rho$ the first estimate is immediate. Otherwise the two companions contribute more than half the log radical, but at most $2\log H_0/k$, so $k<4/\rho$ and (7) applies. For the second inequality choose $N$ attaining $P_*$ and use the [primorial estimate](LeastBasePrime.md) $d\le P_*\log 4$.

This replaces the earlier quadratic dependence on $k$ by a linear factor with an additive $\log k$ inside the parentheses. The conclusion still concerns **three** logarithms. For the [double logarithm question](../research/results/abc.md#least-largest-base-prime-at-positive-radical-exponent), a remaining difficulty is the factor $m$ in the trace estimate when the log radical concentrates on one companion.
