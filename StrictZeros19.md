# A finite zero-free condition for the exponent-19 class quotient

**Every nontrivial quadratic character $\chi$ of the ordinary $S$-class group $C_E$ forces a zero of $L(s,\chi)$ with $5/8<\operatorname{Re}s<1$ and $|\operatorname{Im}s|<110$.** This implication is unconditional. In particular, zero-freeness in this rectangle for characters of the quotient $Q$ suffices for $q=0$. Combined with the dyadic Prym calculation, this zero-free condition excludes the primitive Beal branch at exponent 19. Establishing the condition unconditionally remains open. [Dyadic exclusion](JointPoints19.md#a-dyadic-tangent-test-on-the-pointed-prym) [Principal-ideal certificate and definition of $Q$](StrictClasses19.md)

## Lower bound for the signed prime sum

Put $a=\log 13000$, $b=1/8$, and $Z=a-1/3$. Let $f$ be the convolution of four centered interval indicators of widths $a,a,1,1$, divided by $Z$. Thus $f$ is the convolution of the two triangles $(a-|x|)_+$ and $(1-|x|)_+$ divided by $Z$. In particular $f(0)=1$. It is nonnegative, even and decreasing for $x\ge0$ because the convolution of two centered interval indicators is decreasing there, and each triangle is a superposition of such indicators. Its Fourier transform is nonnegative since the widths occur in equal pairs. Use $F(x)=f(x)/\cosh(bx)$.

The principal-ideal certificate gives $\chi(P)=1$ at every prime of norm at most 4,314, and the primes above $2,3,5,19$ split by definition. For all other primes we use the lower sign $-1$ at odd powers and $+1$ at even powers. Only $NP^j\le\lfloor 13000e\rfloor=35337$ contribute. The verifier enumerates splitting types using the compact equation modulo each unramified rational prime. At repeated factors it takes the least contribution among all compatible types. Outward rounding gives

$$
S_\chi=\sum_{P,j\ge1}\frac{\chi(P)^j\log NP}{(NP)^{j/2}}F(j\log NP)
\ \ge\ \frac{172453221641}{5000000000}.
$$

The exceptional splitting types come from the maximal-order computation. [Local decomposition](CubicTower19.md#maximal-orders-and-primes-above-the-support) · [Prime-sum and integral verifier](verify_strict_zeros19.py)

## Locating a negative zero contribution

For a nontrivial ordinary unramified character, Weil’s explicit formula gives $\sum_\rho\Phi(\rho)=B(F)-2S_\chi$, with $\Phi(s)=\int_{\mathbb R}F(x)e^{(s-1/2)x}\,dx$. Writing $D=|\Delta_E|$, the archimedean and discriminant contribution is

$$
B(F)=\log D-54(\gamma+\log(8\pi))-3\pi+
\int_0^\infty (1-F(x))w(x)\,dx,\qquad
w(x)=\frac{54}{2\sinh(x/2)}+\frac{6}{2\cosh(x/2)}.
$$

For a rigorous upper bound, take $h=1/128$. The first triangle is 1-Lipschitz and the second has integral one. Hence $1-F(x)\le x/Z+b^2x^2/2$ for $x\ge0$, using $1-1/\cosh(t)\le t^2/2$. On $[0,h]$, $xw(x)\le54+3h$. On each subsequent interval $[x,x+h]$ through 16, the integrand is at most $(1-F(x+h))w(x)$ by monotonicity. The remaining tail is bounded by $120e^{-8}/(1-e^{-16})$. The verifier evaluates $f$ by the fourth finite difference of the truncated cubic $x_+^3/6$. These bounds give $2S_\chi-B(F)>6.379$. [Belabas, Diaz y Diaz and Friedman, equations (3) and (4)](https://www.math.u-bordeaux.fr/~kbelabas/research/OnBach.pdf)

On both boundaries of $|\operatorname{Re}s-1/2|\le b$, $\operatorname{Re}\Phi(s)$ equals the Fourier transform of $f$ and is nonnegative. Integration by parts gives uniform decay at infinite height on this strip. The harmonic minimum principle therefore gives $\operatorname{Re}\Phi(s)\ge0$ throughout the strip.

## Bounding the high zeros

For $0\le\beta\le1$, $\operatorname{Re}\Phi(\beta+i\gamma)$ is the cosine transform of $f(x)u(x)$ with $u(x)=\cosh((\beta-1/2)x)/\cosh(bx)$. On complex disks of radius four centered in $[-a-1,a+1]$, $|u|\le D_*=\cosh((a+5)/2)/\cos(4b)$. Cauchy’s estimate bounds $|u^{(j)}|$ by $D_*j!/4^j$. Differentiating distinct box factors, starting with the two widest, bounds the total variations of the distributional derivatives of $f$ of orders zero through four by $(a^2,2a,4,8,16)/Z$. The product rule and four integrations by parts then bound $|\operatorname{Re}\Phi(\beta+i\gamma)|$ by $C/|\gamma|^4$, with $C<3681.6$.

For each integer $j\ge110$, the zeros in the right half of the critical strip with heights in $[j,j+1]$ lie in the unit disk about $5/4+i(j+1/2)$. Thorner and Zaman’s bound gives at most $4\log D+8+108\log(j+4)$ zeros there, counting multiplicities. Quadratic character symmetry gives a factor of at most four for both halves and both signs of the height. For $t\in[j-1,j]$ we have $j+4\le2t$. Summing the bounds by integration from $H=109$ gives

$$
\sum_{|\operatorname{Im}\rho|\ge110}|\operatorname{Re}\Phi(\rho)|
\le \frac{4C}{3H^3}
\bigl(4\log D+8+108(\log(2H)+1/3)\bigr)<6.151.
$$

Since $6.151<6.379$, some zero below height 110 has a negative contribution. It lies outside the central strip. The functional equation supplies a zero to the right of $5/8$ at the same absolute height. [Thorner and Zaman, Lemma 2.5](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf)

Run `uv run --python 3.12 verify_strict_zeros19.py` to reproduce both strict inequalities.
