# A cubic exponent cutoff in terms of the selected base

[Research record](../research/results/cubic-units.md#cubic-exponent-from-the-base-radical) · [Rational checks](../scripts/verify_cubic_unit_lattice.py) · [Two-generator bound](CubicUnitLattice.md)

## Result

Take positive pairwise coprime $N,V,Z>1$ with $N$ **not a cube**, $m\ge5$ prime and
$$
 V^3-\varepsilon N=\delta Z^m,\qquad \varepsilon,\delta\in\{1,-1\}.
$$
Separate the primes of $N$ according to whether their multiplicities are divisible by three.
$$
 D=\prod_{q\mid N,\ 3\nmid v_q(N)}q,\qquad J=\prod_{q\mid N,\ 3\mid v_q(N)}q,\qquad
 S=1+\log(DJ).
$$
Here and below the first product is over primes, and empty products are one. With no class number restriction and allowing **$3\mid Z$**, we have
$$
                 \boxed{m\le10^{35}D J^2 S^4.}                          \tag{1}
$$
In particular if $N=U^a$, $3\nmid a$ and $U>1$ is cube-free, the bound is $10^{35}\operatorname{rad}(U)(1+\log\operatorname{rad} U)^4$ independently of $a$. The same specialization holds whenever no multiplicity on $U$ is divisible by three. For arbitrary noncubic $U$ and $3\nmid a$ it gives at most $10^{35}(\operatorname{rad}U)^2(1+\log\operatorname{rad}U)^4$. The constant is large. This is an exponent bound, with no direct exclusion for small signatures.

## Arithmetic of the cubic field

Keep $F,R,H,X,\epsilon$ from the [lattice argument](CubicUnitLattice.md) and set $f=V-\varepsilon\sqrt[3]N$, $W=f^3/(\delta Z^m)$. For the class number $h_F$ we use
$$
 R\ge0.2,\qquad h_FR\le |\Delta_F|^{1/2}(\log^*|\Delta_F|)^2
                    \le100D(1+\log D)^2 ,                               \tag{2}
$$
by [Bérczes et al., Lemma 3.1](https://arxiv.org/pdf/2310.09704#page=7), with $\log^*x=\max(1,\log x)$. Indeed removing cube factors gives $\theta^3=ab^2$ with coprime squarefree $a,b$ and $ab=D$. The integral lattice with basis $1,\theta,\theta^2/b$ has discriminant $-27D^2$ by the polynomial discriminant and change of basis. Thus $|\Delta_F|\le27D^2$. Cases $m\mid h_F$ and $m<\max_{q\mid N}q$ already satisfy (1). Henceforth exclude both cases.

At primes above $Z$ away from 3 the valuations of $W$ are divisible by $m$ and nonzero, by the [unique vanishing conjugate](CubicNormFactor.md#the-complete-obstruction). There is no other finite support away from 3. If $3\mid Z$, then $3\nmid N$ and $\varepsilon N\equiv V^3\bmod9$. Thus the local algebra at 3 is $\mathbb Q_3\times\mathbb Q_3(\zeta_3)$ by the same cubic calculation. Write $Q,J_3$ for these primes, of residue degree one. A norm-one element supported over 3 has ideal $(Q/J_3)^k$ for some integer $k$. Let $n_3$ be the order of $Q/J_3$ in the class group. A generator $\pi$ of $(Q/J_3)^{n_3}$ has norm one after adjusting its sign, and $n_3\mid h_F$. All such elements are products of powers of $\epsilon,\pi$.

When $3\nmid Z$ use ordinary norm-one units alone. When $3\mid Z$ include $\pi$. In either case
$$
 W=\epsilon^i\pi^j y^m,\qquad \mathrm N y=1,                            \tag{3}
$$
omitting all $\pi$ terms in the first case. Indeed off the allowed primes $(W)$ is an $m$th ideal power. The fractional ideal root is principal modulo the allowed primes, since the corresponding class group is a quotient of the ordinary class group of order prime to $m$. When there are no allowed primes its generator can be given norm one by sign. When $3\mid Z$, apply the same construction to $f$ off 3, obtaining $f=u c^m$ for a unit $u$ outside 3. Then $W=(u^3/\mathrm N u)(c^3/\mathrm N c)^m$, proving (3) without needing a norm-one generator of the localized ideal.

## A small product of heights

Suppose $Z$ has some divisor prime to 3 greater than one. Then $y$ has a nonzero finite valuation away from 3, so the two or three generators in (3) are independent. Put $w=H/m>1/6$. To the element $\epsilon^r\pi^s y^l$ attach the vector
$$
 \left(R(r-il/m)+(\log\pi)(s-jl/m),\
              n_3\log3\,(s-jl/m),\ wl\right).
$$
In the ordinary case omit the second coordinate and the term involving $\log\pi$. The real value of $\pi$ is positive. For a norm-one element supported above 3, its height is exactly one third of the sum of the absolute real logarithm and the absolute $Q$-order times $\log3$, by the two complex conjugates and the opposite finite orders. Thus multiplying the exponents by $m$ and using (3) bounds the height by one third of the sum of the absolute nonfinal coordinates plus $4|wl|$, since $h(W)\le2(H+\log2)\le4H$.

Every nonzero vector has length at least $1/6$, by inspecting coordinates in reverse order. The determinant is at most $2 R h_F H/m$. Apply the [basis and coefficient bounds](CubicUnitLattice.md#a-basis-in-at-most-three-dimensions) with $W$ represented by $(0,\ldots,0,mw)$. For the new basis elements $z_i$ with vectors $b_i$ put $A_i=20\|b_i\|$ and $B=\max(3,\max_i |c_i|)$ where $W=\prod z_i^{c_i}$. Then
$$
 A_i\ge\max(3,h(z_i)),\qquad
 \prod A_i\le 40000 R h_F H/m,\qquad B\le5m.                            \tag{4}
$$

If $Z$ is a power of three, use the rank-two lattice of norm-one units outside 3 directly, with coordinates $(\log z,\operatorname{ord}_Q(z)\log3)$. Its determinant is $Rn_3\log3$, and the shortest length is at least $0.2$. The vector for $W$ has length at most $3h(W)\le12H$. The orthogonal lengths of the selected basis are at least $0.2/\sqrt2$. Back substitution therefore gives
$$
 A_i\ge\max(3,h(z_i)),\qquad
 \prod A_i\le 2000 R h_F,\qquad B\le300H.                                \tag{5}
$$
This avoids any dependence among the bases in the logarithmic estimates.

## Keeping the cost of ramified primes small

Write $T=10+\log m$ in (4), $T=10+\log(6H)$ in (5), so $\log B\le T$. For each $q\mid N$ choose a place of $F$ above $q$ of least residue degree $f_q$, with ramification index $e_q$. All $z_i$ are units there, since $N$ is prime to $Z$ and their only possible additional support is over 3 when $3\mid Z$. Define $u_q=1$ for $q\mid D$ and $u_q=q^2$ for $q\mid J$. We claim
$$
 v_q(W-1)\le10^{22} u_q T\prod A_i ,                                   \tag{6}
$$
normalizing $v_q(q)=1$.

If every $|c_i|\le2$ then $h(W-1)\le2\sum A_i+\log2$ directly gives (6) and (7) below by the local height inequality with weight at least $1/3$. Hence we can take $\max |c_i|\ge3$.

For odd $q$ use [Yu, Theorem 1, (1.6), (1.9) and (1.22)–(1.24)](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf#page=8). Let $k=2$ or $3$ be the number of basis elements. Their independence makes the height product in that theorem exactly $\prod h(z_i)$. The ground field has degree three. The auxiliary prime in Yu's notation is 2, so the extra hypothesis (1.5) for residue characteristic 2 does not arise here.

Write $\delta_Y$ for the index in Yu’s (1.6). Its subgroup is generated by signs and reductions of elements obtained by extracting $2^r$-th roots of products of the $z_i$, allowing a sign. Every such element in $F$ has rational norm $\pm1$ and is a local unit, by taking powers. The torsion used in the index is just the signs. Consequently
$$
                         q^{f_q}/\delta_Y\le9u_q.
$$
Indeed if $q\mid D$ the place is totally ramified, so reductions have cube equal to $1$ or $-1$. The subgroup has order at most six. If $q\mid J$ and $f_q=1$ the full group already suffices. Otherwise the cubic degree forces one inert place with $f_q=3$. Its residue norm to $\mathbb F_q$ maps the subgroup into the signs, giving order at most $2(q^2+q+1)$. Multiply these bounds by $q^{f_q}/(q^{f_q}-1)$.

For clarity, put $L=f_q\log q>1$. In [Yu's tables (1.28) and (1.30)](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf#page=9) use $a^{(1)}\le14$ and $c^{(1)}\le3000$ for odd primes. The first maximum in (1.9) is at most $9u_q$, the last at most $10L$. Dropping divisors other than $L$ bounds $C_1^*$ by
$$
 4\cdot3000\cdot14^3\cdot27\cdot256\cdot3^5\cdot2\cdot9u_q\cdot10 .
$$
As $L\le3\log m$, the factor $\max(\log B,L)$ is at most $3T$. The theorem bounds integral order, which dominates $v_q$. This proves (6) for odd primes.

For $q=2$ use [Gherga–Siksek, Theorem 5.4, quoting Yu's earlier bound](https://msp.org/ant/2025/19-4/ant-v19-n4-s.pdf#page=69). The local left side there is the integral order times $f_q\log2$. With $e_q,f_q\le3$, the resulting coefficient on $\log B\prod A_i$ in the bound on $v_2$ is at most $132^8\cdot16\cdot3\cdot2\cdot27\cdot8/(\log2)^2<10^{22}$, by (24) and the following definitions.

At the real embedding, [Gherga–Siksek, Theorem 5.5, quoting Matveev](https://msp.org/ant/2025/19-4/ant-v19-n4-s.pdf#page=70) gives
$$
                        H-X\le10^{22} T\prod A_i .                      \tag{7}
$$
In detail $H-X\le4+\log^+|1-W|^{-1}$ by $W=(1-z)^3/(1-z^3)$ with $|z|=\exp(X-H)$ when $H-X>4$. We have $W\ne1$ by $f^3-\delta Z^m=-3V\varepsilon\sqrt[3]N f$. The modified heights in (25) are at most $2A_i$. The coefficient before the heights and logarithmic term is at most $6\cdot30^7\cdot4^{5.5}\cdot3^5\cdot3$, and $\log(ek)+\log B\le2T$.

## Summing without a share assumption

At every chosen place $v_q(W-1)=v_q(3)+v_q(N)/3$ by the same identity. Thus (6) and (7) imply
$$
 H\le 10^{22}T\prod A_i\left(1+\sum_{q\mid N}u_q\log q\right)
 \le10^{22}T\prod A_i\,J^2 S .
$$
In case (4) cancel $H$ to obtain $m/(10+\log m)\le 4\cdot10^{26}Rh_F J^2 S$. In case (5) first bound $6H/(10+\log(6H))$ and use monotonicity and $m\le6H$. In either case (2) gives
$$
                   m\le10^{32} D J^2 S^3(10+\log m).
$$
If $t=10+\log m$, then $t-\log t\le10+32\log10+5S$. Since $128S-\log(128S)$ exceeds this at $S=1$ and grows faster, $t<128S$. This proves (1).

The cost now depends on the distinct primes of $N$, including those carrying cube factors. For a fixed base the cutoff is effective even with arbitrary multiplicities on that support. There is no corresponding absolute bound here if the support grows. The [checks](../scripts/verify_cubic_unit_lattice.py) test the constants, lattice construction and residue orders on finite examples. The field and logarithmic arguments are written proofs.
