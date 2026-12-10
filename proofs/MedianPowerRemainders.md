# Large primes in the square and cube remainders

Let $X+Y=H$ be positive and primitive with all terms greater than one. Let $Q$ be the median of their largest prime divisors. Exactly one term $N$ has a prime above $Q$. Write $D_1,D_2$ for the others. For $d=2,3$ put

$$
 E_d=\prod_{\ell>Q,\ d\nmid v_\ell(N)}\ell,\qquad J=\gcd(E_2,E_3),\qquad M_2=E_2/J,\quad M_3=E_3/J.
$$

All supports are disjoint between the three terms and $Q\ge3$. In a three-power equality the terms and their bases have the same prime divisors. The valuations here are on the **terms**. Write $L=\log\log H$ and use natural logarithms throughout.

**Separate height estimates.** At every height, in every placement, one may take $C=400$ in the inequality

$$
 L\le CQ+\min\left\{\tfrac12\log E_2+2\log(2+\log E_2),\quad
                         2\log E_3+6\log(2+\log E_3)\right\}.                 \tag{1}
$$

This uses only primitive addition. Since $\log(2+x)\le\log2+x/2$ for $x\ge0$, it gives $L\le402Q+5\log J+5\min(\log M_2,\log M_3)$. In particular $L\le(402+5b)(Q+\log J)$ whenever either exclusive product satisfies $\log M_d\le b(Q+\log J)$ for a fixed $b\ge0$. The other product, the number of its prime factors and all original labels can grow. The unrestricted replacement by $J$ remains open.

## The signed cubic binomial

Choose either smooth term $D_i$ and let $D_j$ be the other. Write $N=c_0x^3$, $D_i=c_i y^3$ with positive cube-free coefficients. Primitivity gives $\gcd(x,y)=1$, and the signed binomial $\pm c_0 x^3\pm c_i y^3=D_j>1$ has value prime to both coefficients. Let $t=\omega(D_j)$, $P=\max(3,P(D_j))$, $A_0=\max(3,c_0,c_i)$ and $\vartheta(Q)=\sum_{q\le Q}\log q$ over primes. At large primes only $c_0$ contributes, to exponent at most two. Thus $\log A_0\le \log3+2\vartheta(Q)+2\log E_3$. Proposition 3 of Bugeaud–Győry applies at degree three even if the binomial form is reducible or one input is 1. Its height is $\log\log\max(N,D_i)$, and $H\le2\max(N,D_i)$. Consequently

$$
 L<\log2+3c_7\{t\log(3t)+3\log P+t\log\log P+\log A_0\}\ll Q+\log E_3.
$$

Here $c_7$ is effective and absolute, $P\le Q$ and $t\le\pi(Q)$. We use $\pi(Q)\log Q<2Q$, which also gives $\vartheta(Q)<2Q$. This proposition begins at degree three. [Bugeaud–Győry, Proposition 3](https://irma.math.unistra.fr/~bugeaud/travaux/BuKa1.pdf#page=4) · [Rosser–Schoenfeld, Corollary 1](https://doi.org/10.1215/ijm/1255631807)

## The square-root unit equation and its cubic version

Use the original signs $Z_0+Z_i+Z_j=0$, with $|Z_0|=N$, $|Z_i|=D_i$ and $|Z_j|=D_j$. For $d=2$ take $w^2=-Z_0/Z_i$ and $K=\mathbb Q(w)$. Then $(1-w)/2$ and $(1+w)/2$ sum to one and their product is $-Z_j/(4Z_i)$. Outside the primes over $2D_1D_2$, $w$ is integral and that product is a unit. Both elements are units there, including at every large prime ramifying in $K$.

The same calculation over a splitting field gives the coefficient of $\log E_3$ in (1). For either $d$ put $w^d=-Z_0/Z_i$, take a primitive $d$-th root $\xi$ and set $K=\mathbb Q(\xi,w)$. The two units are

$$
 \alpha=\frac{1-w}{1-\xi^{-1}},\qquad \beta=\frac{-\xi^{-1}(1-\xi w)}{1-\xi^{-1}},\qquad \alpha+\beta=1.
$$

Indeed $\prod_{j'=0}^{d-1}(1-\xi^{j'}w)=1-w^d=-Z_j/Z_i\ne0$. At places outside $dD_1D_2$ all factors are integral and the product is a unit. The denominator has support over $d$. Take $S$ to consist of all infinite places and all primes of $K$ over $dD_1D_2$. With the absolute logarithmic Weil height, $d h(w)=\log\max(N,D_i)$ by primitivity. Recover $w=1-(1-\xi^{-1})\alpha$, so $h(w)\le h(\alpha)+2\log2$. Thus $\log H\le d h(\alpha)+(2d+1)\log2$. These formulas apply for either choice of the root and either smooth term.

**Field discriminants.** Let $\operatorname{sf}$ denote the squarefree part of a positive integer. For $d=2$ the signed squarefree radicand is $t_0=\operatorname{sgn}(-Z_0/Z_i)\operatorname{sf}(N)\operatorname{sf}(D_i)$. If $t_0=1$ the field is rational. Otherwise the field discriminant is $t_0$ for $t_0\equiv1\pmod4$, and $4t_0$ otherwise. This covers both real embeddings, the single complex place in the imaginary case, and the full cost at 2. In every case $|\Delta_K|\le 4e^{\vartheta(Q)}E_2$, because the small-prime factors of the two squarefree parts are disjoint.

For $d=3$ the splitting field has degree two for a rational cube radicand and six otherwise, since an irreducible rational cubic $T^3-a$ has a real root of degree three. The field contains $\xi$ and has one or three complex places respectively. At a rational prime $q\ne3$, the cyclotomic base is unramified. Over the maximal unramified local extension every unit has a cube root by Hensel's lemma. Hence the inertia order is $3/\gcd(3,v_q(-Z_0/Z_i))$. The tame discriminant exponent in this Galois field is $[K:\mathbb Q](1-1/e_q)\le4$. At 3 the discriminant exponent is at most 12 by the general local different bound $[K:\mathbb Q](1+v_3(\operatorname{lcm}(1,\ldots,[K:\mathbb Q])))$. Thus $|\Delta_K|\le3^{12}e^{4\vartheta(Q)}E_3^4$. This also covers a rational cube radicand. [Bérczes et al., Lemmas 3.5 and 3.7](https://arxiv.org/pdf/2310.09704#page=8)

**Regulator, places and effective constants.** Put $b=2$ or $6$ respectively and denote the displayed upper bound on $|\Delta_K|$ by $D$. Then $s=|S|\le s_0=b(1+\pi(Q))$ and $P_S=\max_{\mathfrak q\in S_f}N\mathfrak q\le Q^b$. Each rational prime contributes at most $b$ prime ideals, including ramified ones, and each log norm is at most $b\log Q$. For the ordinary class number and regulator, $h_K R_K\le\sqrt{|\Delta_K|}(\log^*|\Delta_K|)^{[K:\mathbb Q]-1}$, with $\log^*x=\max(1,\log x)$. The regulator is 1 for $\mathbb Q$ and imaginary quadratic fields. For real quadratic fields this estimate includes the fundamental unit. The $S$-regulator satisfies $R_S\le h_K R_K\prod_{\mathfrak q\in S_f}\log N\mathfrak q$, so

$$
 R_S\le T=\sqrt D\,(\log^* D)^{b-1}(b\log Q)^{b\pi(Q)}.
$$

Apply the Győry–Yu unit-equation estimate in the normalization of Győry’s Theorem A. Its coefficient-height parameter is 1 since both coefficients are 1. In the original 2006 formulation one can instead take 4 to meet its $\pi/[K:\mathbb Q]$ convention. The 2020 correction concerns a missing sign in the later paper’s Proposition 5 and preserves its results. Theorem A gives

$$
 h(\alpha)<(16b s_0)^{2(s_0+3)} Q^b(1+\log^*T)T.
$$

Since $s_0\log(2s_0)\ll Q$, taking logarithms and recovering $H$ gives $L\le\tfrac12\log D+b\log(2+\log D)+O(Q)$. Indeed $\log T=\frac12\log D+(b-1)\log\log^*D+O(Q)$ and $\log(1+\log^*T)\le\log(2+\log D)+O(Q)$. For the numerical constant in (1), put $x=\log E_d$ and $a=1,4$ for $d=2,3$ respectively. Then $\log D\le13Q+a x$, $s_0+3\le21Q/\log Q$, $\log(16b s_0)\le8\log Q$ and $b\pi(Q)\log(b\log Q)\le24Q$. Here $Q\ge3$ gives $6\log Q\le Q^2$ and $1728\le Q^7$. The elementary bounds $12\log3<15$ and $43Q+7\le e^{2Q}$ follow at 3 from the exponential series, with the latter inequality increasing in margin thereafter. Using $43Q+7\le e^{2Q}$ gives $\log T\le41Q+(a/2)x+(b-1)\log(2+x)\le43Q+7x$, and hence $\log(1+\log^*T)\le2Q+\log(2+x)$. The height $\log H$ is less than eight times the displayed envelope. Adding the logarithms costs at most $(336+6+41+2+1)Q+(a/2)x+b\log(2+x)$, which proves (1). [Győry–Yu, Theorem 1](https://doi.org/10.4064/aa123-1-2) · [Győry, Theorem A and Lemma 1](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3) · [Corrigendum](https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs) · [Bérczes et al., Lemma 3.1](https://arxiv.org/pdf/2310.09704#page=7)

## What the three actual roots change

Return to $N=V^m$ and $D_i=U_i^{a_i}$ in a genuine equality. For $m=3$ or $4$, respectively $E_3=1$ or $E_2=1$, and (1) gives $L\ll Q$ outright. A fixed bound on $m$ also gives $L\ll_m Q$ from the earlier theorem. For every remaining reduced label $m\ge5$, multiplication by $m$ permutes the residues modulo six. The primes of $M_2$ have $v_\ell(V)\equiv3\pmod6$, while those of $M_3$ have $v_\ell(V)\equiv2,4\pmod6$. At primes of $J$ that multiplicity is coprime to six. This holds also for $\ell=m$, for repeated labels, and if the chosen base has additional powers. In particular $J M_2^3 M_3^2\mid V$. [Earlier bound at the actual label](MedianBasePrime.md#recovering-the-height-in-every-placement)

There is a field obstruction to combining the two height tests. Let $k$ contain the sixth roots of the signed smooth terms and their genuine integer roots. Concretely take $k=\mathbb Q(\zeta_{12},\sqrt[6]{q}:q\le Q\text{ prime or }q\mid J)$. This field is unramified at the primes of $M_2M_3$, since every defining radical there is a unit of degree prime to the residue characteristic. Including the primes of $J$ allows twists supported on them. Both orderings of the above square and cubic radicals lie in

$$
 \mathcal L=k(\sqrt[6]{N})=k(\sqrt[6]{V}).
$$

The equality of these fields uses $N=V^m$ and $\gcd(m,6)=1$ by Bézout. Either smooth base $U_i$, and every integer root supplied by its power presentation, has only primes $\le Q$. Its sixth root is therefore already in $k$. This comparison field is used only to test ramification.

Suppose $M_2,M_3>1$. At every prime of $k$ over $\ell\mid M_2M_3$, the inertia order in $\mathcal L/k$ is $6/\gcd(6,v_\ell(N))$. Indeed $k$ is unramified there, and over the maximal unramified extension the unit part is a sixth power. Adjoining a sixth root of a uniformizer to the power $v_\ell(N)$ has the asserted ramification index. The orders are two over $M_2$ and three over $M_3$. The extension is cyclic of degree dividing six, so these inertia groups generate the whole group of order six. In its quadratic quotient every prime of $M_2$ ramifies, and in its cubic quotient every prime of $M_3$ ramifies.

In particular, for **any** number field $F\subseteq\mathcal L$ with $F\not\subseteq k$, either $M_2$ or $M_3$ divides $|\Delta_F|$. Apply the preceding computation to $Fk/k$. If $F$ were unramified above a given rational prime throughout, compositing with the unramified $k$ there would preserve unramifiedness. Thus a subfield unramified at all the exclusive primes can retain only data already in $k$. Changing the signs, taking the other smooth denominator or using the three original rational roots leaves this obstruction intact for these auxiliary radicals. It gives no lower bound for an actual regulator or point height.

The earlier fixed-positive-radical-exponent theorem also gives the requested rate whenever $\operatorname{rad}(ABC)\ge H^\gamma$ with fixed $\gamma>0$. On any hypothetical sequence with $L/(Q+\log J)\to\infty$, (1) gives

$$
 \liminf\frac{\log M_2}{L}\ge2,\qquad \liminf\frac{\log M_3}{L}\ge\tfrac12 .
$$

On any subsequence with bounded corresponding quotient, the secondary logarithm is $o(L)$. An unbounded quotient tending to infinity already satisfies the estimate. These are two disjoint products on the same rough base. Their contributions to $N$ with multiplicity are at least $M_2^{3m}$ and $M_3^{2m}$. A violating sequence would also have $Q,m\to\infty$ and $\log\operatorname{rad}(ABC)/\log H\to0$ by the earlier median-prime theorem. A sufficient missing implication would bound the smaller exclusive product by $(e^Q J)^{O(1)}$, or one could bound the height directly when both exclusive products grow. The field calculation provides neither implication. [Earlier remaining range](MedianBasePrime.md#a-linear-bound-at-positive-radical-exponent)

## An additive control for the exclusive primes

For any two reduced labels $r,s$, any proposed prime $m\ge5$, and **any** disjoint finite nonempty sets $S_2,S_3$ of primes above 3, there are infinitely many primitive positive sums with $Q=3$ as follows. The two smooth terms are genuine $r$-th and $s$-th powers, and their positive difference $N$ is locally an $m$-th power at every prescribed prime. At each $q\in S_2$ its depth is $3m\bmod 6m$, and at each $q\in S_3$ it is $2m\bmod6m$. Both exclusive products can therefore contain arbitrarily assigned primes in an exact sum. The construction certifies a failure of the global $m$-th power.

Take one extra prime $q_0>3$ outside the two sets and put $S'=S_2\cup S_3\cup\{q_0\}$. Let $a>b$ be the two numbers $2^r,3^s$ sorted by size. Set $t_0=\operatorname{lcm}_{q\in S'}q(q-1)$. Then $a^{t_0},b^{t_0}\equiv1\pmod{q^2}$ and $c_q=v_q(a^{t_0}-b^{t_0})$ is finite. Choose $d_q\ge c_q$ in the indicated residue classes modulo $6m$, and $d_{q_0}\equiv6\pmod{6m}$. For $t=t_0\prod_{q\in S'}q^{d_q-c_q}$, odd-prime lifting of the exponent gives $v_q(a^t-b^t)=d_q$. This follows by expanding a $q$-th power to raise the depth by one, while raising to any exponent prime to $q$ preserves it.

Write $g_q=(a^t-b^t)/q^{d_q}$. Choose $v>0$ with $v\equiv g_q^{-1}\pmod{q^2}$ for every $q\in S'$ by CRT. The geometric sum $(a^{tv}-b^{tv})/(a^t-b^t)$ is $v\bmod q^2$, so $N=a^{tv}-b^{tv}$ satisfies $N/q^{d_q}\equiv1\pmod{q^2}$. At the prescribed primes $m\mid d_q$. Units congruent to one modulo $q^2$ are $m$-th powers by Hensel if $q\ne m$. At $q=m$ the polynomial $((1+qT)^q-1)/q^2$ reduces to $T\bmod q$, giving the same unit assertion. At $q_0$ the depth is divisible by six and indivisible by $m$, which certifies failure of the third global power. The positive progression for $v$ gives unbounded heights. For $m\nmid rs t_0$, one may impose $v\equiv1\pmod m$ as well, so neither smooth term is an $m$-th power. Extra powers of other degrees are allowed. The construction makes no assertion about $J$ at untested primes or about a genuine three-power counterexample.

The [exact arithmetic replay](../scripts/verify_median_power_remainders.py) checks the signed models, the inertia calculation and a CRT certificate including the place $q=m$. The universal bounds and the control for arbitrary prescribed sets are written proofs.
