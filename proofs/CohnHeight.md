# What the height proposal requires on Nitaj's cubic

Let $H=\max(|a|,|b|,|c|)$ for a primitive signed sum $a+b=c$, and let $R=\operatorname{rad}(|abc|)$. A least primitive Beal counterexample would have $H\ge 2^{80}$ and $R^{105}<H^{71}$. The proposed estimate $H^6\le 2^{96}R^7$ on coprime positive sums with at least two exact powers of exponent at least three and all prime multiplicities at least three would exclude it. The following test uses an infinite family in this wider domain. [Full-conjecture reduction](FullConjecture.md)

**Necessary prime product.** On $E:U^3+V^3=9W^3$ take origin $O=(1:-1:0)$ and $P=(919:-271:438)$. Write $H_n,R_n$ for the height and radical at the $n$-th Cohn doubling of Nitaj's sum, starting at $n=0$. Let $Q_n$ be the product of the primes $\ell\ge5$ satisfying both conditions below.

* $P\bmod\ell$ has order $2^{n+1}$ or $3\cdot2^{n+1}$ in $E(\mathbb F_\ell)$.
* $[\#E(\mathbb F_\ell)]P\ne O\bmod\ell^2$ on the smooth cubic.

For every $n\ge0$,

$$
 H_{n+1}^6\le 2^{96}R_{n+1}^7
       \quad\Longrightarrow\quad H_n^{13}\le 2^{192} Q_n^7.                 \tag{1}
$$

More generally $H_{n+1}\le K R_{n+1}^{\kappa}$ with $K,\kappa>0$ forces $Q_n\ge K^{-2/\kappa}H_n^{8/\kappa-5}$. The exponent is positive for every $\kappa<8/5$, including every $\kappa<105/71$ in the full-conjecture comparison. The products have disjoint prime support. Thus proving any such estimate even infinitely often on this orbit would prove infinitude of elliptic non-Wieferich primes for this point, with their reduction orders restricted as above. If the set of such primes were finite, every sufficiently late iterate would violate the proposed wider inequality.

Silverman's theorem for $j=0$ obtains infinitely many elliptic non-Wieferich primes assuming $abc$. An ordinary primitive-divisor theorem supplies no lower bound for the product of divisors having multiplicity exactly one at these indices. [Silverman, Theorem 2](https://doi.org/10.1016/0022-314X(88)90019-4) · [Kühn–Müller, §1](https://arxiv.org/abs/1210.6543) · [Verzobio, §1](https://msp.org/pjm/2023/325-2/pjm-v325-n2-p07-s.pdf)

## Primitive normalization and the size of the new factors

Start with $a=9W^3,\ b=-V^3,\ c=U^3$ at $P$. For $a+b=c$ the signed rule is

$$
 (a',b',c')=(a(b+c)^3,-b(a+c)^3,c(a-b)^3)/\delta^3,\qquad
 \delta=\gcd(3,a-b).
$$

The raw forms $b+c,a+c,a-b$ have pairwise gcd $\delta$, since each pair gives linear combinations $3a,3b$. A prime dividing an old coordinate can occur only in its own form, where the gcd divides two. After dividing the forms by $\delta$, the outputs are primitive. More generally their radical is $R\operatorname{rad}(|(b+c)(a+c)(a-b)|/\delta^3)/2$ for every nondegenerate primitive input. The divisor two accounts for the unique even old coordinate and its even form. [Cohn's recurrence](https://pub.math.leidenuniv.nl/~smitbde/edu/bachsem/3-powerful_abc-triple.pdf) · [Normalization at two and three](PrimitiveCubicPoint.md)

On this orbit $3\mid a,\ 8\mid a$ persist. Hence $\delta=1$, all forms are units at three, and $v_2(b+c)=1$ because $b+c=a+2b$ with $b$ odd. Set $J_n=|(b+c)(a+c)(a-b)|/2$. We have exactly

$$
 \gcd(J_n,6abc)=1,\qquad R_{n+1}=R_n\operatorname{rad}(J_n).
$$

Every odd prime in $J_n$ enters a single cube root and retains its multiplicity at all later stages. The valuations $v_3(|a|)=5$ and $v_{73}(|a|)=3$ persist from the seed. Consequently $|a|$ is never a perfect power, while $|b|,|c|$ are cubes and all three terms remain cube-full. Taking absolute values and putting the largest on the right gives a positive primitive sum each time. [Nitaj](https://doi.org/10.1112/blms/27.4.317)

Write its positive summands as $s,s+d$. They are unequal since equality and primitivity would give $1+1=2$. A permutation of the signed zero-sum coordinates permutes the three absolute outputs. Thus $H_n=2s+d$,

$$
 H_{n+1}=(s+d)(3s+d)^3\ge H_n^4,\qquad
 2J_n=(3s+2d)(3s+d)d\le 2H_n^3 .
$$

In particular the orbit grows without bound and every doubled height exceeds $2^{80}$. Cube-fullness gives $R_n^3\le |abc|\le H_n^3$. Put $Q=\prod_{\ell\parallel J_n}\ell$, the primes of multiplicity one. Prime by prime, $\operatorname{rad}(J_n)^2\mid J_n Q$, whence $R_{n+1}^2\le H_n^5 Q$. Squaring the proposed estimate at $n+1$ gives $H_n^{48}\le 2^{192}H_n^{35}Q^7$. For a general $K,\kappa>0$, the same argument gives $H_n^4\le K(H_n^5 Q)^{\kappa/2}$ whenever the estimate holds at the next height.

## Which primes occur once

In cubic coordinates the recursion is

$$
 (U',V',W')=\big(U(U^3+2V^3),-V(2U^3+V^3),W(U^3-V^3)\big).
$$

This point lies on the cubic and on the tangent $U^2 U'+V^2 V'=9W^2 W'$. It is the third intersection. On the open set with $UVW\ne0$, equality with the input would require $U^3+2V^3=U^3-V^3$. Thus $P_n=[(-2)^n]P$, and height growth proves $P$ has infinite order. On the Weierstrass model $y^2=x^3-34992$, the substitution $x=108W/(U+V),\ y=324(U-V)/(U+V)$ gives $P=(73,595)$. [Tangent, radical and height inequalities in Lean](../lean/Beal.lean)

At every $\ell\ge5$ the cubic is smooth. Its three coordinate lines cut out the nine distinct flexes, exactly $E[3]$ for the chosen origin. Indeed the tangent at each such geometric point has triple contact. The three cube-root equations on the lines are étale over $\mathbb Z_\ell$, so a rational flex in the special fibre lifts uniquely both in its coordinate line and in $E[3]$. The same characterization by a zero coordinate holds modulo $\ell^2$, using the two unit coordinates of a point reducing to a flex.

Therefore $\ell\mid J_n$ precisely when $P_{n+1}$ is a flex modulo $\ell$ and $P_n$ is not. Equivalently the order of $P\bmod\ell$ divides $3\cdot2^{n+1}$ and does not divide $3\cdot2^n$. For such $\ell$, the old coordinates are units. Consequently $\ell\parallel J_n$ precisely when the coordinate of $P_{n+1}$ that vanishes modulo $\ell$ remains nonzero modulo $\ell^2$. This says $[3\cdot2^{n+1}]P\ne O\bmod\ell^2$.

For these same primes $N_\ell=\#E(\mathbb F_\ell)$ is even. For $\ell\ge7$ Hasse gives $N_\ell<2\ell$, hence $\ell\nmid N_\ell$. At five the cube map is bijective and $N_5=6$. The kernel of reduction from $\mathbb Z/\ell^2$ to $\mathbb F_\ell$ on a smooth elliptic curve has order $\ell$. The order of $P$ thus stays the same or gains a factor $\ell$. Both $N_\ell$ and $3\cdot2^{n+1}$ contain its old order and are prime to $\ell$. Either kills the lift precisely when its order stays the same. This proves $Q=Q_n$ and (1).

There is an unconditional estimate for the whole orbit. Each $J_i>1$ supplies a fresh prime $\ell$ with $2^{i+1}\mid N_\ell$. Hasse gives $\ell\ge(\sqrt{2^{i+1}}-1)^2\ge2^{i-1}$ for $i\ge1$. Multiplying these distinct primes gives

$$
 R_n\ge R_0\,2^{(n-1)(n-2)/2}\quad(n\ge2),\qquad R_0=109083462.
$$

Since $H_i^4\le H_{i+1}<4H_i^4$, $\log H_n$ grows on the scale $4^n$. This proves a lower bound on $\log R_n$ of order $(\log\log H_n)^2$. The proposed estimate requires growth on the scale $\log H_n$.

## Exact checks and scope

Write $x(mP)=A_m/d_m^2$ in lowest terms and remove the factors two and three from $d_m$ to give $D_m$. Then $D_{3\cdot2^{n+1}}/D_{3\cdot2^n}=J_n$. Indeed, for each $\ell\ge5$, $v_\ell(d_m)$ is the depth at which $mP$ reduces to $O$, by the formal parameter $-x/y$. The coordinate-line description of $E[3]$ lifts uniquely modulo every $\ell^k$, as above. Thus for $m=3\cdot2^n$ this depth is the valuation of $U_nV_nW_n$. The Cohn factors give the stated ratio. The checker also computes $3P,6P,12P$ by the rational Weierstrass group law and verifies the two ratios independently.

At the first and second doublings the bit lengths $(H,R)$ are $(119,116)$ and $(474,470)$. The second satisfies $2^{541}\le 2^{96}R^7/H^6<2^{542}$. The checker verifies all six linear-factor factorizations with primality witnesses, reconstructs each primitive triple and compares the integers. A separate screen reconstructs all 241 rows of de Smit's archived high-quality table. Each of the 21 rows with $H\ge2^{80}$ has an explicit prime of valuation one or two. Run `python3 -B verify_cohn_height.py` for the orbit or pass the downloaded archive with `--quality-table`. [Checker](../scripts/verify_cohn_height.py) · [De Smit's archived table](https://numberdb.org/files/T62/abc-quality.html)

The finite checks give no counterexample to the proposed wider estimate. The missing input already on this one family is a large product of simple new prime factors, subject to both reduction conditions in (1). The two-cube construction supplies no reduction of an arbitrary least Beal counterexample to this curve.
