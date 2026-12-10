# The unit factor and the sizes of all three powers

Fix coprime positive cube-free $a,b$ other than $(1,1)$. Write $ax^3+by^3=Z^p$ with $x,y$ signed nonzero integers, $\gcd(ax,by)=1$, $Z>1$, $3\nmid Z$ and $p\ge5$ prime. Put $X=a|x|^3$, $Y=b|y|^3$, $D=Z^p$, $H=\max(X,Y,D)$ and $m=\min(X,Y,D)$. These are the absolute terms of the original positive equality in any placement.

**Theorem.** A computable $C=C(a,b)\ge1$ satisfies
\[
             \log(H/m)\ \le\ C\,\frac{\log H}{p}\log(2p).                 \tag{1}
\]
Consequently $m\le H^{1-\delta}$, for any specified $0<\delta<1$, forces $p\le 8(C/\delta)^2$. All base primes and multiplicities may vary. The estimate uses the genuine $p$th power and the signed cubic expressions. It applies in particular to independently labelled nonunit powers $X=A^r$, $Y=B^s$, including cube and fourth-power companions. For a fixed pair and fixed $\delta$, the effective exponent cutoff gives finitely many heights by the fixed-signature theorem. The resulting maximum height is ineffective. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

## The conjugate quotient and its height

Take $\theta=\sqrt[3]{a^2b}>0$, $\zeta=e^{2\pi i/3}$, $K=\mathbb Q(\theta)$ and $M=K(\zeta)$. The positive cube-free coefficients are coprime and some prime valuation of $a^2b$ is indivisible by three. Thus $M$ is an $S_3$ splitting field of degree six. Set $u=ax$, $v=\theta y$ and $\alpha_j=u+\zeta^j v$. The real conjugate $\alpha_0$ is positive since $\alpha_0|\alpha_1|^2=a^2D$. Write $R=\alpha_1/\alpha_2$, which has complex absolute value one.

For every $q\mid Z$, including $q=2$ or $q=p$ when applicable, $q\nmid3abxy$. The splitting field is unramified there. At each prime of $M$ over $q$, precisely one $\alpha_j$ has positive order, equal to $p v_q(Z)$. Indeed their product is $a^2D$ and their pairwise differences are units there. The places split into three nonempty blocks, one for each $j$, of total residue degree two apiece. This follows by Galois symmetry and the sum of the residue degrees being six. At a coefficient prime dividing $a$, the three conjugate ideals have the same valuation because the conjugate coefficient ideals in $M$ all have cube $(a)^2$ and fractional ideals have unique factorization. The primes of $b$, and 3 when outside $ab$, have zero valuations. This is the ordinary ideal factorization on the $3\nmid Z$ branch. [Ideal calculation](CubicNormFactor.md#the-complete-obstruction)

Use the absolute logarithmic Weil height $h$, with $h^*=\max(1,h)$. The finite contribution to $h(R)$ is exactly $p\log Z/3$. At infinity the six embeddings run through all ordered pairs of distinct conjugates. Summing their positive log ratios gives $2|\log(\alpha_0/|\alpha_1|)|$. Hence, with $T=|\alpha_1|^3/a^2$,
\[
     3h(R)=p\log Z+|\log(D/T)|\ \le\ \log(8H).                           \tag{2}
\]
If $D\le T$ the expression is $\log T$, and $|\alpha_1|\le |u|+|v|\le2a^{2/3}H^{1/3}$. If $D>T$, then $D/T=\alpha_0/|\alpha_1|\le2$ from $\alpha_0+\zeta\alpha_1+\zeta^2\alpha_2=0$. The nonzero finite height also gives $R^6\ne1$.

For $p>h_K$, the computable ordinary class number, the existing factorization gives
\[
 \frac{\alpha_0^3}{a^2D}=\epsilon^k\gamma^p,\qquad
 R^3=E^k G^p,\qquad E=\epsilon_1/\epsilon_2,\quad G=\gamma_1/\gamma_2.    \tag{3}
\]
Here $\epsilon>1$ is an ordinary fundamental norm-one unit and the subscripts denote the same two complex embeddings. Choose the generator $\gamma$ to center $|k|\le(p-1)/2$, by multiplying it by a power of $\epsilon$. The element $\gamma$ may be fractional. At the finite places (3) gives $h_{\rm fin}(G)=\log Z$ exactly. The ordinary unit contributes nothing there. By the product and power rules for heights, $p h(G)\le3h(R)+|k|h(E)$. Setting $L=(\log H)/p\ge\log2$, we obtain
\[
                   h^*(G)\le A_0 L,\qquad A_0=2+\frac{h(E)}{2\log2}.           \tag{4}
\]
Indeed $\log(8H)\le2\log H$ as $H\ge2^p$. This controls the height of the changing root for every unit residue. [Norm-one unit and its ambiguity](CubicNormFactor.md#the-complete-obstruction)

## Three archimedean distances

Take principal complex logarithms. Choose the integer $j$ making $\Lambda=2k\log E+2p\log G-2j\log(-1)$ purely imaginary with $|\Lambda|\le\pi$. Then $|2j|\le2|k|+2p+1\le4p$. Its exponential is $R^6\ne1$. Bugeaud's Theorem 1.1, (1.2), applied to these three logarithms gives an effective $c\ge1$ such that
\[
 \log|\Lambda|\ge-c\,h^*(E)h^*(G)\log(4p).
\]
One can take the maximum of the theorem's $c_1(d)^3$ and 1 for $d\le6$. The coefficient of a logarithm may vanish, and the coefficient of the moving $\log G$ is nonzero. All algebraic numbers lie in $M$. [Bugeaud, Theorem 1.1](https://arxiv.org/pdf/2209.00275#page=2) · [Matveev's explicit logarithmic form estimate](https://www.mathnet.ru/eng/im314)

Since $|1-e^\Lambda|\ge2|\Lambda|/\pi$, the factorization of $R^6-\xi^6$ for $|\xi|=1$, $\xi^6=1$, gives $|R-\xi|\ge |R^6-1|/6$. With $C_0=2c h^*(E)A_0$, every such distance is at least
\[
                     b_0=(3\pi)^{-1}\exp[-C_0L\log(2p)].
\]
Three of them give the exact terms at the **same** point.
\[
 \frac{X}{T}=\frac{|1-\zeta R|^3}{3\sqrt3},\qquad
 \frac{Y}{T}=\frac{|1-R|^3}{3\sqrt3},\qquad \frac{D}{T}=|R+\zeta|.        \tag{5}
\]
Indeed $\alpha_2-\zeta\alpha_1=(1-\zeta)u$, $\alpha_1-\alpha_2=(\zeta-\zeta^2)v$ and $\alpha_0=-\zeta\alpha_1-\zeta^2\alpha_2$. Absolute values allow either sign of each companion. Thus $H\le2T$ and $m\ge T b_0^3/(3\sqrt3)$. For (1) it suffices to take
\[
 C=h_K+3C_0+\frac{\log(6\sqrt3(3\pi)^3)}{\log2\,\log10}.
\]
For $p\le h_K$ use $\log(H/m)\le\log H$. If $m\le H^{1-\delta}$ then $\delta p\le C\log(2p)\le2C\sqrt{2p}$, which proves the stated cutoff.

## Where the two companion powers enter

At every rational prime $q$ their exact equations are $v_q(a)+3v_q(x)=r v_q(A)$ and $v_q(b)+3v_q(y)=s v_q(B)$. A cube-labelled term has coefficient 1. Away from $3abZ$ the two differences $1-\zeta R$ and $1-R$ have orders precisely $v_q(x)$ and $v_q(y)$ at every place over $q$. At $q\mid Z$ both numerators are units and the two differences have the same order $-v_{\mathfrak q}(\alpha_2)$, independent of the companion labels. In particular the extra power depths leave the moving finite-height contribution in (2) intact.

There is also an exact obstruction to using a rational Lucas or Lehmer pair for these differences. At any one divisor of $Z$, the finite valuations of $\xi\alpha_i/\alpha_j$, with $i\ne j$ and $\xi\in\mu_6$, distinguish its ordered positive and negative blocks. The six permutations therefore give six distinct conjugates. Its field is $M$. The ratio $w$ of any two putative $p$th roots of these factors, including a common scaling, with $w^p=\xi\alpha_i/\alpha_j$ consequently has degree at least six. A Lucas or Lehmer pair would have both $(s+t)^2$ and $st$ nonzero rational integers, giving $w+w^{-1}=(s+t)^2/(st)-2\in\mathbb Q$ for $w=s/t$. This would give degree at most two. Even a primitive divisor for another sequence would still need an order incompatible with the actual power on its coordinate. [Bilu–Hanrot–Voutier, definitions and Theorem 1.4](https://doi.org/10.1515/crll.2001.080)

The previous comparison at $(145,74239)$ has $v_{47}(ax^3+by^3)=1$ and cannot supply (3). [Prior local control](FixedCompanionCubes.md#a-nonaxis-rational-comparison)

The remaining parameter for the exponent cutoff is the logarithmic deficit $\log(H/m)/\log H$. On the middle third, $m\ge H/3$ and $H\ge2^p$ make (1) compatible with every sufficiently large $p$. Both companion powers can occur in this region with fixed $a,b$ and $3\nmid (ax^3+by^3)$. For noncubic labels choose $i,j\ge0$ with $3i+1\equiv0\bmod r$ and $3j+1\equiv0\bmod s$ on the corresponding sides. For a cube label its coefficient must be 1 and the corresponding index can be zero. Take $x=a^i\ell^{rh}$ for a prime $\ell\nmid6ab$, and $y=b^j V^s$ with $V$ coprime to $a\ell$. When $3\nmid ab$ require $3\mid V$. In a fixed progression meeting these conditions choose $V$ nearest to
\[
 (2a^{1+3i}/(3b^{1+3j}))^{1/(3s)}\ell^{rh/s}.
\]
As $h\to\infty$, $X/Y\to3/2$, the companions are coprime genuine powers, and their sum is prime to 3. The limiting $u/v=\sqrt[3]{3/2}$ is irrational. A finite real $u/v$ yielding $R\in\mu_6$ would equal $(\zeta-\zeta^2R)/(R-1)\in\mathbb Q(\zeta)\cap\mathbb R=\mathbb Q$. Thus even the six individual distances stay bounded away from zero in this control. The construction imposes two global powers. A contradiction for balanced three-power equalities would require an additional implication from the designated global power and the two power depths together. The general $P(a,b)$, the separate $3\mid Z$ branch, the pair $(1,1)$ and unrestricted coefficient pairs remain outside the cutoff.

## Verification

The exact check uses $3^4-7^2=2^5$, with $(a,b)=(3,49)$. It retains the target and one admissible companion, and the other has exponent two. The earlier certificate gives $\eta=\epsilon_0^2\gamma^5$ with a nonzero unit class. The replay checks that identity and the irreducible sextic for $R$ with primitive leading coefficient $2^{10}$, as predicted by its finite height. [Arithmetic replay](../scripts/verify_cubic_unit_heights.py) · [Prior unit certificate](CubicNormFactor.md#checks-with-genuine-global-norm-powers)

Run `uv run --with sympy==1.14.0 python -B verify_cubic_unit_heights.py` and `lake env lean ThreePowers.lean`. Lean checks `Beal.cubic_unit_three_forms`, `Beal.cubic_unit_centered_height` and `Beal.cubic_unit_deficit_cutoff`. They respectively verify the cleared identities in (5), the centered height inequality given its height inputs, and the scalar exponent cutoff. The complete file passed on Lean 4.36.0 with SHA-256 `5aa6ca25add1ddd0a571ead3431463dc883fa994e9b165ec2922b92f66946298`. The number-field valuations, the application of logarithmic forms and the control construction have written proofs. [Lean declarations](../lean/ThreePowers.lean)
