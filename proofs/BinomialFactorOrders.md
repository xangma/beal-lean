# Orders from a binomial factor ratio

[Open question](../research/results/support.md#orders-from-binomial-factor-ratios-at-the-selected-base) · [Conditional mass theorem](../research/results/binomial.md#mass-of-order-primes-from-a-binomial-factor-root) · [Height estimates](LeastBasePrime.md)

## Statement at every height

Take any primitive positive sum of three nonunit powers, in particular a least counterexample. Write the terms as $N=U^a,V^k,Z^m$ with independently reduced labels ($4$ or odd primes) and $m>k$ prime. There is no ordering of $a$ relative to $k,m$. For largest term $H=N,V^k,Z^m$ respectively we have
$$
 V^k-\varepsilon N=\delta Z^m,\qquad
 (\varepsilon,\delta)=(+,-),(+,+),(-,+).
$$
Take $\alpha^k=\varepsilon N$, a primitive $k$th root $\zeta$ and
$$
 K=\mathbb Q(\zeta,\alpha),\quad F_i=V-\zeta^i\alpha,\quad
 R=F_0/F_1.
$$
Choose $\alpha$ real for odd $k$. For $k=4$ take $\zeta=i$ and $\arg\alpha=0$ or $\pi/4$ according to the sign of $\varepsilon$. This fixes the comparison without choosing any primes. The qualifications for other choices are below.

**Theorem.** The fractional ideal $(R)$ is an $m$th power exactly when $\gcd(k,Z)=1$. On that branch the two further tests for $R$ itself to be an $m$th power are an ordinary ideal class and an ordinary unit residue, specified below.

**Suppose in addition** $R=t^m$ with $t\in K$. For $\ell\mid U$ write $d_\ell=a v_\ell(U)$ and let $f_\ell$ be the residue degree in $K$. Put
$$
 N_o=\prod_{\substack{\ell\mid U\\\exists\,\mathfrak l\mid\ell:\,\operatorname{ord}(\bar t_{\mathfrak l})=m}}\ell^{d_\ell}.
$$
Then
$$
 \boxed{\quad N_o\ \ge\ H^{\,1-4k^2/m}.\quad}                         \tag{1}
$$
Every prime counted satisfies
$$
 \ell\nmid km,\qquad m\mid\ell^{f_\ell}-1,\qquad f_\ell\le k,\qquad
 \operatorname{rad}(k)\mid d_\ell.                                   \tag{2}
$$
In particular $m>4k^2$ forces such an actual prime on $U$. This uses full multiplicities and includes a possibly small $N$. It holds for any selection of the term, including one attaining the least largest base prime $P_*$. It remains open whether the genuine powers force the extra root hypothesis whenever the ideal test passes.

## Ideal and element tests

The Galois group acts faithfully on root indices by $j\mapsto u j+b$ modulo $k$, where $u$ describes the action on $\zeta$. Over $B=\mathbb Q(\zeta)$ the group consists of translations. For prime $k$, either all translations occur or $\alpha\in B$. The latter implies that $\varepsilon N$ is a rational $k$th power by taking the norm to $\mathbb Q$ and using $\gcd(k,k-1)=1$. Our real root is then rational. For $k=4$, $N$ cannot be square, by the [fourth power and second square theorem](FourthPowerAndSquare.md) since the third label $m$ is at least five. Hence all translations occur. Otherwise $\alpha^2\in\mathbb Q(i)$, but the square of $x+iy$ with $x,y\in\mathbb Q$ is rational only if $xy=0$, forcing $N$ to be square.

There is no nonidentity $m$th root of unity in $K$. Otherwise $m-1=[B(\zeta_m):B]$ divides $k$, leaving only $(k,m)=(4,5)$. Then $K=B(\zeta_5)$ would be abelian, whereas complex conjugation inverts an order-four translation.

Normalize $v_{\mathfrak l}(\ell)=1$ over any rational $\ell$, multiplying by the ramification index $e$ for the integral ideal valuation. The product of the $F_i$ is $\delta Z^m$. Their differences are $\alpha$ times differences of roots of unity. Thus above each $\ell\mid Z$, $\ell\nmid k$, exactly one factor has valuation $m v_\ell(Z)$, the others zero. This includes $\ell=m$. All factors are units away from $Z$.

For $\ell\mid\gcd(k,Z)$ put $D=m v_\ell(Z)$. Both $V,\alpha$ are units.

* For prime $k=\ell$ every pairwise difference has valuation $1/(k-1)$, by the cyclotomic product. Since $D>k/(k-1)$, one factor has greater valuation and the others have exactly $1/(k-1)$. The high valuation is $D-1$. Whenever the high index is 0 or 1, the ideal valuation of $R$ is $\pm e(D-k/(k-1))$, indivisible by $m$ since $e/(k-1)$ divides $k$. Otherwise it is zero. Full translations realize every high index above this same rational prime. In the rational-root case the high index is 0 since $V\equiv\alpha\bmod k$.
* For $k=4,\ell=2$ adjacent differences have valuation $1/2$ and opposite differences valuation 1. Since $D\ge5$ one index has valuation above 1. Its opposite has valuation 1, its neighbors $1/2$, and its own valuation is $D-2$. For high index 0 or 1 the ideal valuation of $R$ is $\pm e(D-5/2)$, which can be divisible by $m=5$. But high indices 2 and 3 also occur and give $\pm e/2$, indivisible by every $m\ge5$ since $e$ divides 8.

When the valuation test passes, form $I$ by dividing each ideal valuation of $R$ by $m$. First $[I]\in\mathrm{Cl}(K)[m]$ must vanish. If $I=(\gamma)$, write $R/\gamma^m$ as a root of unity times powers of fundamental units. The exponents modulo $m$ are independent of the generator, and must all vanish. These conditions suffice since powering by $m$ permutes the torsion. The unit rank is $[K:\mathbb Q]/2-1$ since $\zeta$ is nonreal. No localization is needed. The field is determined by $k,\varepsilon$ and the depths of $N$ reduced modulo $k$, and can vary. Even $m\nmid h_K$ removes only the ideal class. [Dirichlet's unit theorem, Theorem 15.12](https://math.mit.edu/classes/18.785/2025/LectureNotes15.pdf#page=8) · [Cubic predecessor](CubicNormFactor.md#the-complete-obstruction) · [Quadratic unit residues](IntrinsicFactorMultipliers.md#ordinary-units-and-the-exact-finite-list-criterion)

With full translations one can equivalently test $F_0\in\mathbb Q(\alpha)^{\times m}$. Indeed if $R$ has a root, all $F_i$ have the same class modulo $K^{\times m}$ and their product is an $m$th power. Since $m\nmid k$ each class vanishes. Norm down and use $[K:\mathbb Q(\alpha)]\mid\varphi(k)$ to extract in the smaller field. Conversely translate a root of $F_0$ and divide. This equivalence still requires an element test.

## Where a residue order can occur

Assume $R=t^m$. At every place over $\ell\mid U$, $t$ is a unit and
$$
 v_{\mathfrak l}(R-1)=d_\ell/k+v_{\mathfrak l}(1-\zeta),               \tag{3}
$$
by $R-1=(\zeta-1)\alpha/F_1$. The last valuation is zero except at the prime of $k$, where it is $1/\varphi(k)$. The reduction of $t$ is either 1 or of order $m$. The latter requires $\ell\ne m$ and $m\mid\ell^{f_\ell}-1$.

The cyclic residue group of field automorphisms is the decomposition group modulo inertia. A lift of its generator acts by an affine map. For prime $k$ a nontranslation has a fixed point and order dividing $k-1$, and a translation has order dividing $k$. Modulo four a nontranslation squares to the identity. This proves $f_\ell\le k$ even at ramified primes. If $\ell\mid k$, the cyclotomic subfield is totally ramified by the shifted cyclotomic polynomial. Thus inertia surjects onto the linear parts, in particular containing an affine inversion. The residue quotient is generated by images of translations in the decomposition group. Conjugation by this inversion negates each shift, so those images have order dividing two. Hence $f_k=1$ for prime $k$, while $f_2\le2$ for $k=4$. Neither allows order $m$. [Decomposition and inertia, Corollary 7.11 and Proposition 7.12](https://math.mit.edu/classes/18.785/2025/LectureNotes7.pdf#page=4)

For $\ell\nmid k$, $B$ is unramified at $\ell$ since $X^k-1$ is separable there. If $\gcd(k,d_\ell)=1$, the value $d_\ell/k$ of $\alpha$ forces ramification index divisible by $k$, so all translations are in inertia. Write $\sigma$ for the shift $j\mapsto j+1$. Then
$$
 \left(\prod_{j=0}^{k-1}\sigma^j t\right)^m
    =\prod_{j=0}^{k-1} F_j/F_{j+1}=1.
$$
The product of the roots is therefore 1 in $K$. Reduction gives $\bar t^k=1$ and hence $\bar t=1$. This proves the final restriction in (2), since $k$ is a prime power.

For $\ell\mid U$ absent from $N_o$ every reduction is 1. At $\ell\ne m$ the depth of $t-1$ is exactly (3). At $\ell=m$ the ramification index divides $k$ because $B$ is unramified. For $m>k+1$, $v_{\mathfrak l}(t-1)\ge1/e>1/(m-1)$, so the linear term in the binomial expansion of $t^m-1$ has strictly least valuation. Consequently
$$
 d_m\ge k+1,\qquad v_{\mathfrak l}(t-1)=d_m/k-1
                \ge d_m/[k(k+1)].                                    \tag{4}
$$
For $k=4,m=5$ the linear term can tie if $e=4$. We use no equality of valuations then, since (1) is automatic. At a prime of $V$ one has instead $R-\zeta^{-1}=V(1-\zeta^{-1})/F_1$. In particular if $m\mid V$ then the root reduces to the unique $m$th root of $\zeta^{-1}$ in the residue field. Dividing by its lift in $\mu_k$, the same expansion forces $v_m(V)\ge2$ (here $m$ is unramified since $m\nmid kN$). No congruence from a prime of $V$ is counted on $U$.

For clarity, at every $\ell\mid kU$ with $\ell\ne m$ and $\gcd(k,Z)=1$, $R$ is automatically a local $m$th power. Its reduction is 1, so simple lifting applies. Over $m$, remove a uniformizer raised to the integral ideal valuation, a multiple of $m$ when the ideal test passes. The resulting unit $b$ is an $m$th power exactly when $x^m\equiv b\bmod\mathfrak m^{2e+1}$ has a solution. Indeed a unit solution to that congruence has derivative of ideal valuation $e$ for the $m$th power polynomial, so Hensel lifting applies. This also tests $m\mid Z$ and the possible tie above, without inferring global extraction from local tests.

## Product formula including a small selected term

Write $h=\log H$, $n=\log N$, $o=\log N_o$ and $L=\log2$. Use the absolute logarithmic height $\mathrm h$ with finite weight $ef/[K:\mathbb Q]$ for the normalized valuation times $\log\ell$, counting every embedding with weight $1/[K:\mathbb Q]$. We use $\mathrm h(x)=\mathrm h(1/x)$, so each positive depth or small absolute value contributes to a lower bound. [Product formula, Theorem 13.21](https://math.mit.edu/classes/18.785/2025/LectureNotes13.pdf#page=7)

The integral representatives $F_0,F_1$ have archimedean magnitudes at most $2H^{1/k}$. Thus
$$
 \mathrm h(t)=\mathrm h(R)/m\le (h/k+L)/m.
$$
The product formula on $t-1$ alone already gives for $m>k+1$
$$
 (n-o)/k-\mathbf1_{m\mid U}\log m\le L+(h/k+L)/m                       \tag{5}
$$
by the exact depths above. This need not force any order when $N$ is small.

Let $c$ be complex conjugation. Our choice gives $|F_0|\ne|F_1|$ since the two roots have different real parts. Hence $u=t c(t)-1\ne0$. At each place over a prime dividing $N/N_o$ both $t$ and $c(t)$ have the preceding bounds for depth at 1. Thus the finite contribution to $\mathrm h(1/u)$ is at least $(n-o)/[k(k+1)]$.

At least $1/k$ of the embeddings of $K$ commute with $c$. Indeed all conjugates of $c$ have linear part $-1$ on the root indices, with at most $k$ shifts. At the commuting embeddings $\tau$ one has $\tau(u)=|\tau R|^{2/m}-1$. Put $x=N^{1/k}/V$. If $h-n>(2k+1)L$, then $H\le2\max(V^k,N)$ gives $x\le(2N/H)^{1/k}<1/4$. We have
$$
 \frac{1-x}{1+x}\le|\tau R|\le\frac{1+x}{1-x},\qquad
 \big|\,|\tau R|^{2/m}-1\big|\le4x.
$$
The power $2/m$ moves each positive real value towards 1. This gives a lower bound $(h-n-(2k+1)L)_+/k^2$ from the infinite places, valid also when the positive part vanishes. In particular we never require that $t$ itself be near 1 at a real or complex embedding.

Combining the contributions with $\mathrm h(u)\le L+2\mathrm h(t)$ yields
$$
 \frac{n-o}{k(k+1)}+\frac{(h-n-(2k+1)L)_+}{k^2}
 \le (1+2/m)L+\frac{2h}{mk}.
$$
Multiplying by $k(k+1)$ and using $(1+2/m)k(k+1)+2k+1\le 3k^2$ for $k\ge3,m\ge5$ gives
$$
 h-o\le\frac{2(k+1)}m h+3k^2 L.
$$
Since the actual nonunit $Z$ gives $h\ge m L$ and $2(k+1)\le k^2$, this proves (1). For $(k,m)=(4,5)$ the last two bounds hold trivially without (4). The argument uses no fixed support, size ratio or least-height descent.

**Choice of root.** With full translations the assertions hold for any orientation. Translate the pair to one with different real parts and use that all primes over a given rational prime are counted together. Such a translate exists since equality of real parts for adjacent roots would require them to be complex conjugates, which cannot hold for every adjacent pair. In the remaining split case of odd prime $k$, write $\alpha=\zeta^i A$ with $A$ rational. If $k\mid Z$ the high index is $-i$, so the valuation obstruction applies exactly when $-i=0,1\bmod k$. If $2i+1=0\bmod k$, the two factors are conjugate in every embedding, and the argument with $u$ fails for that pair. In that orientation (2)–(5) still apply whenever the root exists, but we do not infer (1). The choice $i=0$ in the theorem avoids both qualifications.

## What this buys for the height

Now choose $P_*$ as the least of the three largest base primes, achieved on $U$, and $\rho=\log\operatorname{rad}(UVZ)/h$. The [signed estimates](LeastBasePrime.md#the-cost-of-the-other-exponent) give
$$
 d=\log\operatorname{rad}U\le P_*\log4,\qquad
 h\le2d/\rho\ \text{or}\ k<4/\rho,\qquad \log h\le56m^3 k^4d.
$$
Outside the stated large-prime test, equal companion labels directly use $m=k$ in these inequalities. The only larger reduced label excluded by the prime assumption on $m$ is $m=4$ with $k=3$, also bounded directly.

On the root branch, if $N_o\le H^\theta$ for a fixed $0\le\theta<1$, (1) gives $m(1-\theta)\le4k^2$. In particular
$$
 \log\log H\le 2^{33}(1-\theta)^{-3}\rho^{-10} P_* .                    \tag{6}
$$
Indeed $\log h\le3584(1-\theta)^{-3}k^{10}d$ before the radical split. This includes no eligible prime ($\theta=0$) and small $N$ ($N\le H^\theta$). One can use the full product on all primes satisfying the necessary conditions (2) in place of $N_o$ in this upper hypothesis. For example, when $k$ is odd and every $d_\ell$ is prime to $k$, this product is one.

Otherwise an order prime gives at most the following direct size estimate. Either $m\mid\ell-1$ or $m$ divides the geometric sum with $f_\ell$ terms. Thus $m\le 2P_*^{k-1}$. The signed comparison then gives $\log h\le448k^4P_*^{3(k-1)}d$. For example a uniform fallback on the root branch, also absorbing $N_o=1$, is
$$
 \log\log H\le 2^{33}\rho^{-10} P_*^{12/\rho-2}.
$$
The residue degree can enter the power of $P_*$, and even $f_\ell=1$ would still allow $m^3$ of order $P_*^3$ in this substitution. No fixed positive lower bound on $\rho$ is assumed. The [difference ratio of three extracted roots](GlobalRootHeight.md) now gives the linear rate on this branch even when order primes carry almost all the height.

On the other branches the ratio need not have an available root. Simply adjoining it loses precisely the degree in the finite calculation. If $R\notin K^{\times m}$, any root $t$ has degree $m$ over $K$, since otherwise its norm and Bézout would give a root in $K$. At $\ell\mid U$ it is a unit at all places and $N_{K(t)/K}(t-1)=R-1$. The contribution above this entire support to $\mathrm h(1/(t-1))$ is therefore
$$
 \frac1m\left(\frac nk+\sum_{\ell\mid\gcd(k,U)}
                   \frac{\log\ell}{\varphi(k)}\right).
$$
This fits the height budget even before the added $L$ in (5). Away from $m$, precisely one local root reduces to 1 at each base-field place, by simple lifting. Its depth only receives weight $1/m$ relative to that place. The norm computation also handles $m$ itself. This explains the limitation of that replacement for the first product formula.

The order theorem requires the global element test, as did the [earlier comparison using two quadratic roots](CommonEvenOrderPrimes.md#which-roots-the-equality-supplies). Failing an ideal or unit test obstructs this argument and says nothing negative about the actual existence of an order prime. Neither unconditional order primes for large labels nor the unrestricted linear double-log bound have been established. Even (6) permits growing base primes and isolated solutions.

## Verification

[Lean](../lean/BinomialFactorOrders.lean) checks the affine commutator, the characteristic depth inequality after the valuation calculation, the real error estimate, the combination of the two contributions, the order mass and the exponent substitution. The field, ideal, unit and height arguments are written proofs. The second replay checks the earlier algebraic cost estimates used in the comparison.

```sh
lake env lean lean/BinomialFactorOrders.lean
lake env lean lean/LeastBasePrime.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```
