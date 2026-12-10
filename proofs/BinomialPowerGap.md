# The gap below a power with base near an exact power

Let $r$ be $4$ or an odd prime, $h\ge2$ an integer, $C=h^r+1$, and $H=C^u$ for an integer $u\ge3$. For **every** integer $A\ge1$ with $A^r<H$, put $G=H-A^r$. Then
$$
G>10^{-15}H^{1/12},\qquad
r\ge11\ \Longrightarrow\ G>\sqrt H. \tag{1}
$$
For $r\ge11$, $u>r$ and $r\nmid u$, the stronger bound is $G>H^{1-3/r}/(1152r^2)$. These bounds apply to the largest $r$-th power strictly below $H$. They use no coprimality or assumption about $G$ being a power. In a primitive positive Beal equality they exclude the corresponding ranges of $B^s=G$, with $s$ unrestricted. The previous result left at most one exponent pair for fixed $A,C$ in the small-summand range. Here every pair in that range is excluded when $r\ge11$. [Previous exponent-gap estimate](ExponentGap.md#a-unique-exponent-pair-when-one-summand-is-small)

The following two-sided extension permits the distance from the nearby power to grow. For $r\ge11$, $u>r$, $t=h^r$, $d=|C-t|\ge1$, if
$$
\min(C,t)\ge (2r)^3d^4,
\qquad\text{then}\qquad G>\sqrt H. \tag{2}
$$
All prime divisors of the bases may vary. Even with $d=1$, taking $h$ divisible by any prescribed product of primes makes $C$ coprime to that product. The right exponent can vary independently of the left one. In particular Dirichlet supplies unbounded prime $u\equiv1\bmod r$ for each $r$.

## The approximation with the prescribed denominator

Write $u=kr+j$, $0\le j<r$, and $X=H^{1/r}$. If $j=0$, then $X$ is an integer and $G\ge X^{r-1}$. For $C=t+1$ and $u<r$, concavity gives $0<X-h^u\le (u/r)h^{u-r}<1$. The nearest lower power is exactly $(h^u)^r$, with gap $C^u-(C-1)^u\ge C^{u-1}$. If $2j=r=4$, the difference of two integer squares gives $G>\sqrt H$.

Now take $k\ge1$ and $0<j<r$. For $j=1$, $A/C^k$ approximates $C^{1/r}$, and primitivity makes this fraction reduced. For general $j$, put $\alpha=j/r$, $z=(C-t)/t$, $f(z)=(1+z)^\alpha$ and $q=h^jC^k$. Then $X=q f(z)$. We compare $f(z)$ with $A/q$, retaining $q$ even if it has a common factor with $A$. The power factorization gives
$$
G\ge X^{r-1}(X-A). \tag{3}
$$

For $n\ge0$ use the diagonal binomial Padé polynomials
$$
P_n(z)=\sum_{i=0}^n {2n-i\choose n}{n+\alpha\choose i}z^i,\qquad
Q_n(z)=\sum_{i=0}^n {2n-i\choose n}{n-\alpha\choose i}z^i.
$$
For $z>-1$, $z\ne0$, the remainder has the exact form
$$
Q_n(z)f(z)-P_n(z)
=\left|{n+\alpha\choose 2n+1}\right|z^{2n+1}(1+\xi)^{\alpha-n-1}
 \quad\text{for some $\xi$ strictly between $0$ and $z$}. \tag{4}
$$
To see this, interpolate $F(w)=(1+w)^{n+\alpha}$ with its first $n$ derivatives at $0,z$ by a polynomial of degree at most $2n+1$. Repeated Rolle gives its leading coefficient as $F^{(2n+1)}(\xi)/(2n+1)!$. That coefficient is also the sum of the two residues after dividing the interpolating polynomial by $w^{n+1}(w-z)^{n+1}$. At either pole the first $n+1$ Taylor coefficients are those of $F$. Expanding the denominators gives their sum as $(-1)^n z^{-2n-1}(f(z)(1+z)^n P_n(-z/(1+z))-P_n(z))$. Here $(1+z)^nP_n(-z/(1+z))=Q_n(z)$. Indeed the coefficient of $z^i$ divided by $\binom{2n-i}{n}$ is the coefficient of $v^i$ in $(1+v)^{2n}(1-v/(1+v))^{n+\alpha}$. This proves (4) for either sign of $z$.

In particular the remainder is nonzero. Its leading coefficient $b_n=|\binom{n+\alpha}{2n+1}|$ is positive and at most $(n!)^2/(2n+1)!\le4^{-n}$. The last inequality follows by summing the $2n+1$ binomial coefficients of order $2n$. Also $P_{n+1}Q_n-P_nQ_{n+1}$ has degree at most $2n+1$ and leading Taylor term $\binom{2n+2}{n+1}b_n z^{2n+1}$ by (4). It is exactly this monomial, so consecutive approximants cannot both coincide with $A/q$.

Set $\rho=r\prod_{\ell\mid r}\ell^{1/(\ell-1)}$ over prime divisors, $m=\min(C,t)$, and $d=|C-t|$. Scale both polynomials by
$$
t^n r^n\prod_{\ell\mid r}\ell^{v_\ell(n!)}\ \le\ (t\rho)^n
$$
to give integers $p_n,q_n$ at $z=(C-t)/t$. Indeed for $\ell\nmid r$, each block of $\ell^v$ terms in the arithmetic progression comprising the numerator of $\binom{n\pm j/r}{i}$ supplies a multiple of $\ell^v$ after clearing $r^i$. This pays for $v_\ell(i!)$. At $\ell\mid r$ the given multiplier pays for both $r^i$ and the remaining denominator. Since $0<\alpha<1$, the coefficients of $Q_n$ are nonnegative and at most $4^n\binom ni$. For $-1<z<0$ the transformation to $P_n$ above shows $Q_n(z)>0$ as well. In (4), $1+\xi\ge m/t$. Thus
$$
|q_n|\le U^n,\quad 0<|q_nf-p_n|\le(d/m) E^{-n},
\qquad U=4\rho(t+d),\quad E=\frac{4m}{\rho d^2}. \tag{5}
$$

If $E>1$, take the least $n\ge0$ such that $q(d/m)E^{-n}\le1/2$. For one index $i=n$ or $n+1$, $|Aq_i-q p_i|\ge1$. Hence $|q_i|(X-A)\ge1/2$. Even an exact match with the first approximant is covered by the cost of the next denominator. For any $\lambda\ge0$ with $U\le E^\lambda$, this gives
$$
G\ge\frac{X^{r-1}}{2U^2\max(1,2qd/m)^\lambda}. \tag{6}
$$
Indeed $U^{n+1}\le U^2\max(1,2qd/m)^\lambda$. Formulas (3)–(6) track all constants without estimating the reduced denominator of an approximant.

## Uniform bounds for moving exponents

First take $C=t+1$. We have $U=4\rho C$, $m=t$, $q\le X$ and $q/t\ge1$. For every prime $r\ge5$ put $R=3r/2$. Then $\rho=r\,r^{1/(r-1)}\le R$, since $(3/2)^{r-1}\ge r$ starting at $r=5$. Also $t\ge2^r\ge r^2$. Thus $R^4<8t^2$, giving $U\le 8Rt\le E^3$. For $r\ge11$ we have $2^r\ge3r^3/2$ by induction from 11. In particular $R^3\le3t$, so $U\le16Rt/3\le E^2$. Substituting $\lambda=3$ or $2$ in (6) gives, respectively,
$$
G>\frac{t}{1024R^2}H^{1-4/r}\quad(r=5,7),\qquad
G>\frac{1}{512R^2}H^{1-3/r}\quad(r\ge11).
$$
The first exceeds $10^{-6}H^{1/5}$. In the second, $H^{1/2-3/r}>2^{u(r/2-3)}\ge4^{r+1}>1152r^2$, using $u\ge r+1$. This proves the square-root exclusion.

For (2) we may take $R=2r$. Its hypothesis gives $t+d\le3m$, $E>1$ and $U\le12Rm\le E^2$. We have $1\le qd/m$, $q\le2X$. Hence (6) gives $G\ge H^{1-3/r}/(4608R^2d^2)$. Since $d^2\le\sqrt C$, $u(1/2-3/r)-1/2\ge2$ and $C^2\ge R^6>4608R^2$, this exceeds $\sqrt H$.

## Cubes and fourth powers at offset one

For $r=3,4$ we use Voutier's sharper integral Padé bounds at $\beta=(C/t)^{1/r}$. With his numerator exponent $1$, rational inputs $C,t$ in $\mathbb Q(i)$, and difference $1$, the normalization $\mathcal N_{1,r}=1$. Table 1 and Theorem 2.2(a) allow $\mathcal C_r=100$ and $D=13/5,26/5$ respectively (the tabulated logarithms for $\mathcal D_{2,r}$ are $0.953,1.635$). Put
$$
S=(\sqrt C+\sqrt t)^2,\quad E_0=S/D,\quad U_0=SD,\quad
\mu=1+\frac{\log U_0}{\log E_0},\quad
K=2(107.2)\big(244 E_0/t\big)^{\mu-1}.
$$
Lemmas 4.1–4.2 give integral pairs with denominators bounded by $107.2U_0^n$, positive nonzero linear-form remainders bounded by $(122/t)E_0^{-n}$, and nonzero consecutive determinants. The sign follows from (3.5) at $t/C<1$, where the hypergeometric factor has positive terms. In particular every approximant is below $\beta$. The determinant argument yields $|q'\beta-p'|>1/(K U_0(q')^{\mu-1})$ for any positive denominator $q'$. For a fraction strictly above $\beta$ the first index already separates, so the bound holds with $K$ alone. Explicitly take the first index with $q'(122/t)E_0^{-n}<1/2$. Its denominator is at most $107.2(244 E_0 q'/t)^{\mu-1}$ since $244 E_0/t>1$, and moving one index adds at most $U_0$. No reduced-denominator assumption enters. [Voutier, Lemmas 3.1, 4.1 and 4.2](https://arxiv.org/html/2111.01044#S4) · [Theorem 2.2 and Table 1](https://arxiv.org/pdf/2111.01044#page=21)

Here $E_0>1$, $S^{\mu-2}=D^\mu$ and $Q_0:=U_0/C<4D<21$. For $r=3$, $S>67/2$ and $(13/5)^{11}<(67/2)^3$ give $\mu<11/4$. For $r=4$, $S>64$ and $(26/5)^7<64^3$ give $\mu<7/2$. Since $4<S/t<9/2$, we have $1<244 E_0/t<423$ and $K<215\cdot423^{5/2}<10^9$.

For $j=1$, use $q'=hC^k\le X$, $p'=A$. Then $G>H^{1-\mu/r}/(K U_0)$. Since $11/12-\mu/r>0$ and $u\ge r+1$, division by $H^{1/12}$ gives a lower bound
$$
\frac{C^{(r+1)(11/12-2/r)-1}}{K Q_0 D^{\mu(r+1)/r}}
>\frac1{21\cdot10^9\cdot6^5}>10^{-15}.
$$
We used $C^{\mu-2}\le D^\mu$. For $j=r-1$, the fraction $C^{k+1}/(Ah)$ lies strictly above $\beta$ since $X=C^{k+1}/(h\beta)>A$. Now $C^{k+1}-Ah\beta=h\beta(X-A)$. Applying the one-sided bound gives $G>H^{1-\mu/r}/(2K h^\mu)$. As $u\ge2r-1$, division by $H^{1/12}$ gives at least
$$
\frac{C^{(2r-1)11/12-4}}{2K D^{2\mu}}
>\frac1{2\cdot10^9\cdot6^7}>10^{-15}.
$$
The elementary cases at the start cover every other residue for $r=3,4$. This completes (1).

For $u>r$, a putative $G\le\sqrt H$ has $A^r>H/2$ and hence $A/C>(C/2)^{1/r}>2^{1-1/r}$ at offset one. The earlier exclusion requiring $|\log C-v\log A|\le1/13000$ for some integer $v\ge1$ misses this whole range. [Earlier exponent-gap result](ExponentGap.md#a-unique-exponent-pair-when-one-summand-is-small)

The real logarithmic estimate used earlier has an exponent proportional to $(\log A)(\log C)$ in its lower bound on the relative gap. Near $X$, this product is asymptotic to $(\log H)(\log C)/r$, and $\log C/r>\log h$ at offset one. The recorded coefficient is at least $2600$ in the rounded bound $26M^2$ with $M\ge10$. It supplies no positive gap exponent here. The new estimate uses the specified denominator and the small ratio $|C-h^r|/h^r$. In (5) the upper estimate for the remainder ceases to decay when $4m\le\rho d^2$. Balanced summands, general right bases and $h=1$ remain outside the stated small-gap exclusion. [Earlier real estimate](ThreePowers.md#a-height-restriction-from-the-even-term)

The interpolation and arithmetic estimates are written proofs. Lean checks the determinant argument, the alternative when a fraction coincides, the exponential margins for $r\ge11$, and the transfers to the power gap and its square-root bound. The exact checker tests the polynomial coefficients, denominators and numerical inequalities used above. [Lean lemmas](../lean/ThreePowers.lean) · [Exact checks](../scripts/verify_binomial_gap.py)
