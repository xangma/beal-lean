# A finite zero-free condition for the exponent-19 class quotient

**Every nontrivial strict character $\chi\in Q^\vee$ forces a zero $\rho=\beta+i\gamma$ of $L(s,\chi)$ with**

$$
\frac23<\beta<\frac{9999}{10000},\qquad \frac{\pi}{28}<|\gamma|<3.
$$

Zero-freeness in this remaining region is equivalent to $q=0$. The right edge $\beta\ge9999/10000$ is unconditionally zero-free for $1/10\le|\gamma|\le3$. The torus class-number proof gives $Q^\vee=0$, so there are no nontrivial strict characters to test in the interior. [Class-number proof](TorusClass19.md) A primitive solution of $A^3+B^5=C^{19}$ with $3\mid BC$ and $5\mid AC$ would force such a zero. [Dyadic exclusion](JointPoints19.md#a-dyadic-tangent-test-on-the-pointed-prym) · [Definition and algebraic count of strict characters](StrictClasses19.md) · [Interval-arithmetic verifier](../scripts/verify_strict_window19.py)

## The strict characters below height three

Let $f$ be the triangle $(10-|x|)_+$ convolved with four uniform probability densities on $[-1,1]$, then divided by $Z=136/15$ so that $f(0)=1$. Set $F(x)=f(x)/\cosh(x/6)$. Its support is $[-14,14]$. With $S_\chi$, $B(F)$ and $\Phi$ as in the explicit formula below, the prime and archimedean terms give $2S_\chi-B(F)>9.23$. The prime sum covers every prime power of norm at most $\lfloor e^{14}\rfloor=1{,}202{,}604$. [Explicit formula, equations (3) and (4)](https://www.math.u-bordeaux.fr/~kbelabas/pub/OnBach.pdf)

For $p>\sqrt{e^{14}}$ only degree-one primes contribute. At each place of $K$ above a split rational prime, their signs are the values of a linear functional on the singular vectors fixed by Frobenius. For fixed-point counts $0,1,3,9,27$, at most $0,1,2,6,16$ signs respectively can be negative. The verifier enumerates the fixed sets in the spread stabilizer, combines the two places and minimizes over the possible counts at repeated roots of the compact equation. Smaller primes use all compatible splitting types. Signs are positive above $2,3,5,19$ and at every prime ideal of norm at most 4,314. The same monotone integral bound as below applies because the normalized spline is $1/Z$-Lipschitz. [Frobenius sign formula](ClassGenerators19.md) · [Lean bounds on the representatives](../lean/MiddleIncidence19.lean) · [Principal ideals](StrictClasses19.md)

For $|\beta-1/2|\le1/6$, the harmonic minimum principle gives $\operatorname{Re}\Phi(\rho)\ge0$, since the boundary values are the nonnegative Fourier transform of $f$. For $|\gamma|\le\pi/28$, the integrand in the cosine transform of $F(x)\cosh((\beta-1/2)x)$ is nonnegative throughout the support.

For $|\gamma|\ge3$, the verifier proves $(1+\gamma^2)|\Phi(\rho)|<0.067$. To see how the oscillatory integral is enclosed, write $z=\beta-1/2+iu$. The bilateral Laplace transform of $f$ is

$$
H(z)=\frac1Z\left(\frac{2\sinh(5z)}{z}\right)^2
                \left(\frac{\sinh z}{z}\right)^4 .
$$

Fourier inversion of $1/\cosh(x/6)$ expresses $\Phi(\rho)$ as the convolution of $H$ in the imaginary direction with the probability density $3/\cosh(3\pi v)$. The transform of this density follows by substituting $y=e^{6\pi v}$ in its Fourier integral and applying Euler’s beta integral. Put $M=H(1/2)$ and $c=4\cosh^2(5/2)/Z$. Uniformly in $|\operatorname{Re}z|\le1/2$,

$$
|H(z)|\le\min\left(M,\ c\frac{(\sin^2 u+\sinh^2(1/2))^2}{|u|^6}\right).
$$

The first bound follows from $f\ge0$ and evenness. The second uses $|\sinh(x+iy)|^2=\sinh^2x+\sin^2y$. For $3\le|\gamma|\le10$ the verifier encloses both $\gamma$ and $v$ in intervals of width $1/128$. It bounds the contribution from $|v|>3$ by $(4M/\pi)e^{-9\pi}$. Above height 10 it splits the integral at $|v|=|\gamma|/3$ and uses $|\sin u|\le1$. The resulting two upper bounds after multiplying by $1+\gamma^2$ decrease with $|\gamma|$.

The logarithmic derivative at 2 gives
$$
\sum_\rho\operatorname{Re}\frac1{2-\rho}
=\tfrac12\log|\Delta_E|+3(-\gamma_0-\log\pi)
 +24(1-\gamma_0-\log(2\pi))+L'(2,\chi)/L(2,\chi)<86,
$$
where $\gamma_0$ is Euler’s constant. The known positive prime signs through $N=4314$ contribute nonpositively to $L'/L$. The rest contribute at most $54(1+\log N)/N$, by comparing $\sum_{n>N}\log n/n^2$ with its integral. For $|\gamma|\ge3$, $\operatorname{Re}(2-\rho)^{-1}\ge(1+\gamma^2)^{-1}$. Multiplying the two interval bounds gives a total absolute contribution below 5.66 from the high zeros. The deficit exceeds 9.23, so some low nonreal zero contributes negatively outside the central strip. The functional equation gives one to the right of $2/3$. [Thorner and Zaman, Lemma 2.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf)

### The zero-free right edge

Let $h=1/1550$, $\sigma=1+h$, and $1/10\le|t|\le3$. Combine the negative real logarithmic derivatives of $\zeta_E(\sigma)$, $L(\sigma+it,\chi)$ and $\zeta_E(\sigma+2it)$ with coefficients $3,4,1$. At a prime power the trigonometric factor is $2(1+y)^2$ with $y=\chi(P)^j\cos(jt\log NP)$. The first two powers of the six split-character primes of norm four alone give at least $12\log(4)\,4r^2(9/32)$, where $r=4^{-\sigma}$. Indeed, for $u=\cos(t\log4)$ their contribution is $12\log(4)[r(1+u)^2+4r^2u^4]$, and $(1+u)^2+u^4\ge(1+u+u^2)^2/2\ge9/32$.

Write $G(t)=3(\operatorname{Re}\psi((\sigma+it)/2)-\log\pi)+24(\operatorname{Re}\psi(\sigma+it)-\log(2\pi))$, where $\psi=\Gamma'/\Gamma$. Its series shows $\operatorname{Re}\psi(x+iy)$ increases with $|y|$ for $x>0$. A zero $\beta+it$ contributes $4/(\sigma-\beta)$ to the three logarithmic derivative formulas. Dropping all other zero terms gives
$$
\frac4{\sigma-\beta}-\frac3h
\le 4\log|\Delta_E|+3G(0)+4G(3)+G(6)+4/\sigma+25h-12\log(4)\,4r^2(9/32)
<717.83 .
$$
Here $25h$ bounds the real part of the shifted pole at $1$. For $\beta\ge9999/10000$ the left side is at least $4/(h+1/10000)-3/h>717.96$, proving the exclusion. [Logarithmic derivative identity](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf)

### Limit of a full-strip positivity test at this cutoff

For the unconditional criterion of Belabas, Diaz y Diaz and Friedman, a normalized positive-definite test $g$ satisfies $|g(x)|\le1$. Even with every prime sign positive, a test supported in $[-14,14]$ has prime side at most $4\sum_{NP^j\le e^{14}}\log(NP)/(1+NP^j)$. The verifier bounds this sum by $62.16$, below the constant term $\log|\Delta_E|-54(\gamma_0+\log(4\pi))-6>75.43$. Both remaining archimedean integrals are nonnegative. Thus this criterion cannot prove generation through the present cutoff for any choice of its test function. [Belabas, Diaz y Diaz and Friedman, Theorem 5.1](https://www.math.u-bordeaux.fr/~kbelabas/pub/OnBach.pdf)

Run `uv run --python 3.12 verify_strict_window19.py` to reproduce the strict-character bounds.

## The larger family of ordinary class characters

Every nontrivial quadratic character of the ordinary $S$-class group $C_E$ forces a zero with $5/8<\operatorname{Re}s<1$ and $|\operatorname{Im}s|<110$. This calculation uses only the certified principal ideals and applies even when the two incidence norms are unrestricted.

### Lower bound for the signed prime sum

Put $a=\log 13000$, $b=1/8$, and $Z=a-1/3$. Let $f$ be the convolution of four centered interval indicators of widths $a,a,1,1$, divided by $Z$. Thus $f$ is the convolution of the two triangles $(a-|x|)_+$ and $(1-|x|)_+$ divided by $Z$. In particular $f(0)=1$. It is nonnegative, even and decreasing for $x\ge0$ because the convolution of two centered interval indicators is decreasing there, and each triangle is a superposition of such indicators. Its Fourier transform is nonnegative since the widths occur in equal pairs. Use $F(x)=f(x)/\cosh(bx)$.

The principal-ideal certificate gives $\chi(P)=1$ at every prime of norm at most 4,314, and the primes above $2,3,5,19$ split by definition. For all other primes we use the lower sign $-1$ at odd powers and $+1$ at even powers. Only $NP^j\le\lfloor 13000e\rfloor=35337$ contribute. The verifier enumerates splitting types using the compact equation modulo each unramified rational prime. At repeated factors it takes the least contribution among all compatible types. Outward rounding gives

$$
S_\chi=\sum_{P,j\ge1}\frac{\chi(P)^j\log NP}{(NP)^{j/2}}F(j\log NP)
\ \ge\ \frac{172453221641}{5000000000}.
$$

The exceptional splitting types come from the maximal-order computation. [Local decomposition](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Prime-sum and integral verifier](../scripts/verify_strict_zeros19.py)

### Locating a negative zero contribution

For a nontrivial ordinary unramified character, Weil’s explicit formula gives $\sum_\rho\Phi(\rho)=B(F)-2S_\chi$, with $\Phi(s)=\int_{\mathbb R}F(x)e^{(s-1/2)x}\,dx$. Writing $D=|\Delta_E|$, the archimedean and discriminant contribution is

$$
B(F)=\log D-54(\gamma+\log(8\pi))-3\pi+
\int_0^\infty (1-F(x))w(x)\,dx,\qquad
w(x)=\frac{54}{2\sinh(x/2)}+\frac{6}{2\cosh(x/2)}.
$$

For a rigorous upper bound, take $h=1/128$. The first triangle is 1-Lipschitz and the second has integral one. Hence $1-F(x)\le x/Z+b^2x^2/2$ for $x\ge0$, using $1-1/\cosh(t)\le t^2/2$. On $[0,h]$, $xw(x)\le54+3h$. On each subsequent interval $[x,x+h]$ through 16, the integrand is at most $(1-F(x+h))w(x)$ by monotonicity. The remaining tail is bounded by $120e^{-8}/(1-e^{-16})$. The verifier evaluates $f$ by the fourth finite difference of the truncated cubic $x_+^3/6$. These bounds give $2S_\chi-B(F)>6.379$. [Belabas, Diaz y Diaz and Friedman, equations (3) and (4)](https://www.math.u-bordeaux.fr/~kbelabas/research/OnBach.pdf)

On both boundaries of $|\operatorname{Re}s-1/2|\le b$, $\operatorname{Re}\Phi(s)$ equals the Fourier transform of $f$ and is nonnegative. Integration by parts gives uniform decay at infinite height on this strip. The harmonic minimum principle therefore gives $\operatorname{Re}\Phi(s)\ge0$ throughout the strip.

### Bounding the high zeros

For $0\le\beta\le1$, $\operatorname{Re}\Phi(\beta+i\gamma)$ is the cosine transform of $f(x)u(x)$ with $u(x)=\cosh((\beta-1/2)x)/\cosh(bx)$. On complex disks of radius four centered in $[-a-1,a+1]$, $|u|\le D_*=\cosh((a+5)/2)/\cos(4b)$. Cauchy’s estimate bounds $|u^{(j)}|$ by $D_*j!/4^j$. Differentiating distinct box factors, starting with the two widest, bounds the total variations of the distributional derivatives of $f$ of orders zero through four by $(a^2,2a,4,8,16)/Z$. The product rule and four integrations by parts then bound $|\operatorname{Re}\Phi(\beta+i\gamma)|$ by $C/|\gamma|^4$, with $C<3681.6$.

For each integer $j\ge110$, the zeros in the right half of the critical strip with heights in $[j,j+1]$ lie in the unit disk about $5/4+i(j+1/2)$. Thorner and Zaman’s bound gives at most $4\log D+8+108\log(j+4)$ zeros there, counting multiplicities. Quadratic character symmetry gives a factor of at most four for both halves and both signs of the height. For $t\in[j-1,j]$ we have $j+4\le2t$. Summing the bounds by integration from $H=109$ gives

$$
\sum_{|\operatorname{Im}\rho|\ge110}|\operatorname{Re}\Phi(\rho)|
\le \frac{4C}{3H^3}
\bigl(4\log D+8+108(\log(2H)+1/3)\bigr)<6.151.
$$

Since $6.151<6.379$, some zero below height 110 has a negative contribution. It lies outside the central strip. The functional equation supplies a zero to the right of $5/8$ at the same absolute height. [Thorner and Zaman, Lemma 2.5](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf)

Run `uv run --python 3.12 verify_strict_zeros19.py` to reproduce both strict inequalities.
