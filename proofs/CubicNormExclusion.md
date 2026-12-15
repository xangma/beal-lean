# Excluding all cube sizes in a family with a moving prime exponent

[Research record](../research/results/cubes.md#all-large-primes-in-the-moving-cubic-family) · [Rational checks](../scripts/verify_cubic_norm_exclusion.py) · [Earlier finite estimate](CubicUnitFamily.md) · [Earlier fixed-field comparison](CubicUnitHeights.md)

## The exclusion

Let $b\ge2^{48}$ be an integer congruent to $2$ modulo $6$ with $P=b^3-1$ cube-free. Write $\theta=\sqrt[3]P>0$ and $F=\mathbb Q(\theta)$. For **every** prime $m\ge\sqrt b$ not dividing the ordinary class number $h_F$, take integers $a\ge2$, $3\nmid a$, and $d\ge1$. Put $N=P^a d^3$.

There is **no** pairwise coprime triple of positive integers $N,V,Z$ with $V,Z>1$ and either choice of each sign satisfying
$$
 V^3-\varepsilon N=\delta Z^m,\qquad d\le P^{a m^{1/8}}.                \tag{1}
$$
There is no upper cutoff on $V$, $m$ or $a$. In fact a solution would require
$$
 d>
 \begin{cases}
 P^{am/450} & m\le b^{2/3},\\
 P^{am/(1100(\log m)^4)} & m>b^{2/3}.
 \end{cases}                                                         \tag{2}
$$
Thus the Beal terms $N=(P^s t^3)^r$ with $r>2$, $s,t\ge1$ integers, $3\nmid sr$ and $t\le P^{s m^{1/8}}$ are excluded in every placement under these hypotheses. This includes $N=P^r$.

The [earlier count](CubicUnitFamily.md#number-of-exceptions-and-supply-of-bases) gives $h_F<b^{7/2}$, so at most six primes in the **entire half-line** $m\ge\sqrt b$ can be exceptions for any one $b$. It also gives lower density at least $1/6-1/64$ for the admissible $b$ among all positive integers. The theorem makes no assertion of solutions at those exceptions.

## Two lower bounds for the size

Set
$$
 L=\log\theta,\quad J=\log(b+\theta),\quad
 X=aL+\log d,\quad H=\max(X,\log V),\quad
 f=V-\varepsilon d\theta^a,\quad g=b-\theta.
$$
Here $L>33$ and $J-L<0.70$. The [unit calculation](CubicUnitFamily.md#one-generator-for-varying-exponents) gives
$$
 f=g^i c^m,\quad c\in F^\times,\quad |i|\le(m-1)/2,\qquad
 \mathrm N f=\delta Z^m,\quad \mathrm N g=1.
$$
For clarity, this step still works for $m>b^{2/3}$. We have $3\nmid Z$ by reduction modulo 9. Away from $3$ at a divisor of $Z$ exactly one conjugate of $f$ vanishes in reduction, by primitivity and the product. Thus $(f)$ is an $m$th ideal power, and $m\nmid h_F$ makes its ideal root principal. The norm-one unit $g$ generates the rank-one unit group modulo $m$th powers by the inertia argument there. For $m\nmid P$ the contradiction to an $m$th root is $L\le J/m+\log2$, and for $m\mid P$ it is a depth mismatch. Neither uses an upper bound on $m$.

Let $\sigma$ rotate $\theta$ by a primitive cube root of unity in the splitting field and put $u=c/\sigma c$. Then $u\ne1$, since the finite valuations of $f$ and $\sigma f$ differ over a prime of $Z$ whereas $g$ is a unit. At each $q\mid P$, $c$ is a unit. Inertia contains $\sigma$ at every place there since $v_q(P)=1$ or $2$ and $q\ge5$. The ramification index is three, so $v_q(1-u)\ge1/3$ with $v_q(q)=1$. We next account for the extra depth at $q^2\mid P$, allowing a loss when $q=m$. For $q\ne m$ this follows by raising $u$ to $m$ in
$$
 u^m=(\sigma g/g)^i f/(\sigma f)
$$
and reducing both ratios to depth $v_q(P)/3$. At $q=m$ the same equality forces $i=0$, since otherwise its right side differs from one to depth exactly $v_m(P)/3$ while the left side has depth at least $1+1/3$. In this case the depth of $1-u$ is $a v_m(P)/3+v_m(d)-1$, which can fall short by at most $1/3$ when $v_m(P)=2$. The loss then costs at most $J/3$ since $m^2\mid P$ implies $m<b+\theta$ (the factors $b-1,b^2+b+1$ are coprime).

Using absolute logarithmic height, the finite contributions to $h(1/(1-u))$ and the projective coordinates for the conjugate ratios now give
$$
 L-\mathbf1_{i=0}J/3
 \le h(1-u)
 \le (H+\log2)/m+\mathbf1_{i\ne0}J/2+\log2 .
$$
Consequently
$$
 H>0.45mJ,\qquad
 H>amL/9\quad\text{if }m\le b^{2/3}.                                 \tag{3}
$$
The first follows from $0.05J>0.70+(1+1/m)\log2$. The second is exactly the [finite Padé comparison](CubicUnitFamily.md#comparison-above-all-primes-of-the-base).

## A real comparison without choosing complex phases

Write $3i=t+mj$ with $|t|\le(m-1)/2$. Normalize by the exact norm at the real embedding of the cubic field. Set
$$
 W=\frac{f^3}{\delta Z^m}=g^t y^m,\qquad y=\frac{c^3g^j}{\delta Z},
 \qquad x=m/J .
$$
Both $W,y$ are positive at the real embedding. At a prime above any divisor of $Z$, $W$ has nonzero valuation, by the unique vanishing conjugate. Thus $g,y$ are multiplicatively independent. Since $W=(f/\sigma f)(f/\sigma^2 f)$,
$$
 h(g)\le h_1=2J/3,\qquad
 h(y)\le h_2=2(H+\log2)/m+J/3\le2.75H/m .                             \tag{4}
$$
Indeed $g$ is a unit with one conjugate below one and two of modulus at most $e^J$. Each factor of $W$ has height at most $H+\log2$ using integral coordinates. The last inequality uses (3).

We claim
$$
 X>0.07H,\qquad X>0.99H\quad\text{if }m>b^{2/3}.                       \tag{5}
$$
Suppose the relevant inequality fails and put $D=H-X$. Then $H=\log V$ and $D>10$. For $z=\varepsilon d\theta^a/V$,
$$
 W=(1-z)^3/(1-z^3),\qquad 0<|\log W|\le8e^{-D}.
$$
If $t=0$ then $|\log y|<1$ and $|1-y|\le3|\log W|/m$. At the real place $-\log|1-y|\le3(h(y)+\log2)$ by the height inequality. This gives $D\le 3(h_2+\log2)+\log24<0.01H$, a contradiction.

If $t\ne0$, the two real logarithms in $\log W$ have opposite contributions because $|\log g|=\log(b^2+b\theta+\theta^2)>1$. Invert the bases as necessary to write the absolute value as a difference with positive coefficients $|t|,m$ and both bases greater than one. Their field has degree three since $g$ generates $F$. The heights in (4) dominate both $1/3$ and the absolute real logarithms divided by three. Moreover
$$
 b'=\frac{|t|}{3h_2}+\frac{m}{3h_1}\le0.64x
$$
because $h_2\ge(0.9+1/3)J$. By [Laurent's two-logarithm inequality as stated by He, Pu, Shen and Togbé, Lemma 3.1](https://www.numdam.org/item/10.5802/jtnb.1055.pdf#page=9),
$$
 D\le\log8+17.9\cdot3^4 h_1h_2
 \max\{\log(0.64x)+0.38,10\}^2
 \le\log8+\frac{2660H}{x}(\log(0.64x)+0.38)^2 .
$$
We have $x\ge490000$ always and $x\ge125000000$ for $m>b^{2/3}$, using $J<\log(2b)$ and monotonicity of $b^\nu/\log(2b)$ for $\nu=1/2,2/3$ in this range. The coefficient of $H$ decreases from less than $0.923$ and $0.0074$ respectively. As $\log8<0.001H$, this proves (5).

For $m\le b^{2/3}$ we already obtain the first line of (2). Indeed $d\le P^{am/450}$ would imply
$$
 X/H<9/m+27/450,
$$
contradicting (5).

## Using the same two numbers at a ramified prime

Assume $m>b^{2/3}$. Let $q$ be the largest prime factor of $P$ and $\ell=\log q$. We have
$$
 q\ge59,\qquad 4<\ell<2J.
$$
Indeed $P$ has no prime factors 2 or 3 and the squared product of all primes from 5 to 53 is less than $2^{144}-1$. Also $q$ divides $b-1$ or $b^2+b+1$. There is a unique place over $q$ in $F$, with residue degree one by total ramification. At this place
$$
 v_q(W-1)=v_q(d)+a v_q(P)/3\ge a/3
$$
by $f^3-\delta Z^m=-3V\varepsilon d\theta^a f$. Both $g,y$ are units at this place. The decisive point is that **both reductions have order dividing three**. This follows from $\mathrm N g=\mathrm N y=1$ and total ramification, since the norm reduces to the cube. For $y$ the norm identity also follows directly from $y^m=Wg^{-t}$ and odd $m$.

Take first $t\ne0$. Apply [Bugeaud–Laurent, Théorème 3, with the order parameter defined on page 3](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4) to the difference of the powers of $g^{\operatorname{sgn}(t)}$ and $y^{-1}$ with positive exponents $|t|,m$. Multiplication by the unit $y^m$ recovers $W-1$. The field degree divided by the residue degree is three. The order parameter is at most three. Both height parameters in (4) exceed $\ell/3$. Thus
$$
 a\le 3\cdot24\cdot1.02\cdot3\cdot3^4 h_1h_2
 \frac{\max\{\log(0.64x)+\log\ell+0.4,\ 10\ell/3,\ 10\}^2}{\ell^4}.
$$
The first entry in the maximum is at most $\log m+1.1$ since $\ell<2J$. As $m>2^{32}$, dividing the entire maximum by $\ell^2$ gives at most $1.05(\log m)/16$. Using $L<J<1.54\log m$ and (4) gives
$$
 \boxed{aL/H<340(\log m)^4/m.}                                       \tag{6}
$$
For $t=0$, $y$ reduces to one by the order condition and $m>3$. Its depth is at least $1/3>1/(q-1)$, so the first binomial term dominates even if $m=q$. Thus
$$
 a/3\le v_q(y-1)+v_q(m)\le3(h_2+\log2)/\ell+1 .
$$
This gives $a<8H/m$ by (3) and (4), more than enough for (6).

If $d\le P^{am/(1100(\log m)^4)}$, then (6) gives
$$
 X/H<340(\log m)^4/m+1020/1100<0.95
$$
by monotonicity from $2^{32}$. This contradicts (5), proving the second line of (2). Finally $m/450>m^{1/8}$ for $m\ge2^{24}$ and $m^{7/8}/(\log m)^4$ is increasing from a value above $1100$ at $2^{32}$. This proves (1).

The real argument depends on a small generator for the cubic unit class. The finite argument additionally uses a common residue of the conjugates at a prime carrying the exponent $a$. Neither requirement has been supplied for arbitrary Beal bases. The [exact replay](../scripts/verify_cubic_norm_exclusion.py) checks the numerical implications, including the switches at $2^{24}$ and $2^{32}$, and the underlying cubic identities. The logarithmic estimates are external theorems.
