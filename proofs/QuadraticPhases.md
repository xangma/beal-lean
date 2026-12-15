# A quadratic root and two sets of cyclotomic factors

[Quadratic estimate](../research/results/traces.md#two-stage-height-for-quadratic-norm-one-powers) · [Quartic consequence](../research/results/traces.md#double-log-height-through-quartic-rank-two) · [Two cubes](../research/results/traces.md#double-log-height-for-both-cube-bases) · [Arithmetic checks](../scripts/verify_quadratic_phases.py)

## A bound for one quadratic root

Let $E$ be quadratic, $\bar x$ the nontrivial conjugate of $x\in E^\times$, $x\bar x=1$, and $m\ge5$ prime. Suppose $x^m\ne1$. Let $S_0$ be a finite set of rational primes containing every prime below a positive valuation of $1-x^m$. Put
$$
 D=\log(2m|\Delta_E|)+\sum_{q\in S_0}\log q,\qquad Y=h(x),\qquad J=\log(1+Y)
$$
with absolute logarithmic height. We claim
$$
                           \boxed{J\le 2^{13}D.}                       \tag{1}
$$
Only the numerator of $1-x^m$ has been restricted. In particular the term involving $m$ in this estimate is logarithmic.

Let $\xi$ be a primitive $m$th root of unity, $M=E(\xi)$, $n=(m-1)/2$. Partition the nonidentity roots into $C_+$ and $C_-$ by the quadratic character of their exponents modulo $m$. Write
$$
 P_\pm(X)=\prod_{\eta\in C_\pm}(X-\eta),\qquad
 Q=P_+/P_-,\qquad R_\pm=P_\pm/(X-1)^n.
$$
The coefficients lie in $F=E(\sqrt{(-1)^n m})$, of degree at most four, by the quadratic Gauss sum identity. Equivalently the character sum $g=\sum_{a=1}^{m-1}\chi(a)\xi^a$ transforms by the character, $\bar g=\chi(-1)g$ under complex conjugation, and $g\bar g=m$ by summing $\sum_{b\ne0}\xi^{(t-1)b}$ against $\chi(t)$.

At a place where $x$ approaches an $m$th root $\lambda$, compare $Q(x)$ to $Q(1)$ if $\lambda=1$. For $\lambda\in C_+$ compare $R_-(x)$ to $R_-(\lambda)$, and vice versa. In each case use a function $f$ with no zero or pole at $\lambda$. The second comparison alone would include every prime where $x$ reduces to one. We bound that part first.

## The common group

Let $T$ contain $m$ and the primes $q\in S_0$ different from $m$ where $x$ reduces to order $m$ at some place. At each such $q\ne m$ we have $m\mid q^2-1$ by the residue degree in $E$. Write $S$ for infinity and the places of $F$ over $T$, $s=|S|$. Then
$$
 s\le16D,\qquad s\log s\le40D,\qquad s\log m\le16D.                   \tag{2}
$$
Indeed for $t=|T|$ we have $s\le4(1+t)$, $(1+t)!\le\prod_{q\in T}q$ and $(1+t)\log(1+t)\le2D$ by pairing factors. Also $1+t\le4D$ and $(1+t)\log m\le2\log m+2\sum_{q\in T\setminus\{m\}}\log q$.

Let $B$ be the product over primes $q\ne m$ where $x$ reduces to one of $q^{2v_q(x-1)}$, taking $v_q(q)=1$. This defines a positive integer since $x\bar x=1$ gives the same depth at all places above each such $q$ and the ramification index is at most two. Then
$$
 Q(x)^2,\qquad B^n R_+(x)^2,\qquad B^n R_-(x)^2
                    \quad\text{are }S\text{-units in }F.                \tag{3}
$$
At a pole of $x$ the equal degrees cancel. At an integral place away from $T$, the roots of unity have distinct reductions, and none of the nonidentity roots can have the same reduction as $x$. Thus the only possible denominator is the power of $x-1$, exactly canceled by $B^n$.

Here is a common explicit estimate for $G$ in this group, $\beta\in M^\times$ with $\beta G\ne1$ and a place over infinity or $S_0$ where the absolute prime norm $P$ in $M$ satisfies $\log P\le4D$ (use $P=2$ at infinity). All absolute values extend the usual ones on $\mathbb Q$. Then
$$
 \log^+|1-\beta G|_v^{-1}
 \le e^{1000D}(1+h(\beta))(1+\log(1+h(G))).                          \tag{4}
$$
For details, $|\Delta_F|\le|\Delta_E|^2(4m)^2$ by the product of integral bases in the degree-four case, with the quadratic case immediate. Thus $\log|\Delta_F|\le6D$. By the [regulator and generator estimates](QuarticPairs.md#the-cost-of-the-logarithmic-form), $\log R_S\le3D+3\log(6D)+4D\le20D$ and the product $\Theta$ of fundamental $S$-unit heights satisfies
$$
 \log\Theta\le2s\log s+s\log4+20D\le130D .
$$
Use [Győry, Proposition 5](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=11) with the [corrected sign](https://publi.math.unideb.hu/paper/2418/), retaining the group from $F$ inside $M$. Put $b=[M:\mathbb Q]\le2m$, $r=s-1\ge1$ and $\log^*z=\max(1,\log z)$. For nontorsion $G$ the upper bound is at most
$$
 24s\log^*(br)(\log^* b)^2(16\mathrm e b)^{3r+5}
 \frac P{\log P}\Theta\,\max(1,h(\beta))\,\log^*(P h(G)).
$$
Dropping the local degree only weakens the estimate. By (2), $3r+5\le4s$ and $\log(16\mathrm e b)\le5+\log m$, the logarithm of the constant before $P/\log P$ is at most $500D$. This gives (4) using $\log^*(P h(G))\le1+4D+\log(1+h(G))$. For torsion $G$ the elementary local height bound $b(h(\beta)+\log2)$ suffices.

## The two comparisons

At any relevant place choose $\lambda\in\mu_m$ closest to $x$ in an extension. We may assume
$$
                            |x-\lambda|_v<1/(4m).
$$
Otherwise $\log^+|1-x^m|_v^{-1}\le m\log(4m)$ by factoring. For $\lambda\ne1$ the completion of $E$ at the given place contains $\lambda$. In fact distinct roots are separated by at least $1/m$ by the chord formula or the cyclotomic product. The unique closest root is fixed by the local Galois group. Hence $P\le q^2$ at finite places in this case. For $\lambda=1$ the coefficient and element lie in $F$, and we apply (4) **in $F$ itself** so $P\le q^4$ there. The same proof of (4) applies with $b=[F:\mathbb Q]$.

Set $f=Q,R_-$ or $R_+$ according to the rule above. Each of the $2n$ factors in $f(x)/f(\lambda)$ differs from one by at most $2m|x-\lambda|_v$ and has modulus at most two. Telescoping after squaring gives
$$
 \log^+|x-\lambda|_v^{-1}\le
 5m+\log^+|1-f(x)^2/f(\lambda)^2|_v^{-1}.                            \tag{5}
$$
If the last difference is zero, write $f=L_1/L_2$ with monic polynomials of degree $n$. Then $x$ is a root of the nonzero polynomial
$$
             L_1(X)^2 L_2(\lambda)^2-L_2(X)^2 L_1(\lambda)^2 .
$$
Its coefficients are integral in $M$, and their sum of absolute values at every embedding is at most $2^{4n+1}$. The [polynomial height bound](GlobalRootHeight.md#recovering-the-scale) gives $Y\le(4n+2)\log2$, already sufficient. Thus (5) may be used throughout. Also $h(f(\lambda))\le 2n\log2$ and $h(f(x))\le2n(Y+\log2)$.

First consider any prime in $B$. In case $|x-1|_v<1/(4m)$ use (4) and (5) with $G=Q(x)^2$, $\beta=Q(1)^{-2}$. Otherwise use $\log(4m)$ directly. Since $\log(1+h(G))\le J+3D$, either case gives $v_q(x-1)\log q\le e^{1020D}(1+J)$. The same bound applies to $\log^+|x-1|_v^{-1}$ whenever $\lambda=1$ over the other relevant places. Summing over at most $D/\log2$ primes yields
$$
                              \log B\le e^{1040D}(1+J).                \tag{6}
$$

Now for $\lambda\ne1$ take $G=B^n f(x)^2$ and $\beta=B^{-n}f(\lambda)^{-2}$. By (6),
$$
 h(\beta)\le e^{1050D}(1+J),\qquad
 h(G)\le e^{1050D}(1+Y).
$$
The factor $B$ costs just one coefficient height even if many primes divide it. Equations (4) and (5) give $\log^+|x-\lambda|_v^{-1}\le e^{2100D}(1+J)^2$ in the close case.

Finally $mY\le h(1-x^m)+\log2$. The height on the right can be summed using the inverse, with weights the local degrees divided by the field degree. Its support lies over infinity and $S_0$, and each local contribution before weighting is at most $m$ times the closest-root bound or $m\log(4m)$. Therefore
$$
                      1+Y\le e^{2200D}(1+J)^2.
$$
Taking logs and using $\log(1+J)\le2+J/4$ proves (1).

## The quartic cases through dimension two

Take the [quartic setting](QuarticPairs.md#statement)
$$
 V^4-\varepsilon N=\delta Z^m,\qquad N=U^a,\quad
 F_j=V-i^j\alpha,\qquad \alpha^4=\varepsilon N,\qquad K=\mathbb Q(i,\alpha)
$$
for a primitive sum of positive nonunit powers, $a$ reduced, $m\ge5$ prime. Write $H$ for the largest term, $d=\log\operatorname{rad}U$, $E=\mathbb Q(\alpha^2)$ and $r$ for the dimension of the span of the $[F_j]$ in $K^\times/K^{\times m}$. Then
$$
             \boxed{r\le2\quad\Longrightarrow\quad
                          \log\log H\le 2^{25}d.}                     \tag{7}
$$
For $r\le1$ the [previous bound](QuarticPairs.md) is stronger. For $r=2$ **no two factors agree in class**. Instead use
$$
 A=\frac{F_0F_2}{F_1F_3}=\frac{V^2-\alpha^2}{V^2+\alpha^2}.
$$

The product of the four factors kills the constant vector in the class map. The remaining space is the sum of the alternating line $(1,-1,1,-1)$ and the plane $(s,t,-s,-t)$. These are separated by the two eigenvalues of the shift by two. The plane is irreducible under the full dihedral action from [the quartic calculation](QuarticPairs.md#statement). Indeed reflection fixing indices zero and two splits the two coordinate axes, which a shift interchanges. Thus $r=2$ kills precisely the alternating line in this sum. Equivalently $A$ is an $m$th power precisely for $r=0,2$. This is an $m$th power already in $E$ by taking norms and using $[K:E]=4$ coprime to $m$. Write $x^m=A$ there. Then $x\bar x=1$ since the rational norm has odd $m$th power one.

Now $1-A=2\alpha^2/(V^2+\alpha^2)$, so $S_0$ in (1) may consist of just the primes of $2U$. Also $|\Delta_E|\le4\operatorname{rad}U$. The [reduced exponent bound](PrimeDegreeLattice.md#exponent-bound) gives $\log m\le1200(d+\log4)\le3600d$. Hence $D\le3606d$. Since $w=V^2/\alpha^2=(1+A)/(1-A)$, we have $2h(w)=\log\max(V^4,N)$ by squaring and coprimality. Thus
$$
                 \log H\le2m h(x)+3\log2\le4m(1+h(x)).
$$
Substitution of (1) proves (7) since $8192\cdot3606+3602<2^{25}$.

## When the quadratic root is missing

The following test specifies the remaining dimension-three case. Put $f=V^2-\alpha^2$ and $f'=V^2+\alpha^2$. Since $ff'=\delta Z^m$, $[A]=2[f]$ in the quadratic field.

* If $Z$ is even, then $V,N$ are odd and $\varepsilon N\equiv1\bmod8$ by the equation. Thus two splits in $E$ by the dyadic square criterion. At either place the two orders of $f,f'$ are $1,mv_2(Z)-1$ in some order since their sum is $2V^2$ and their product has order at least five. Hence $A$ has no root, so $r$ is one or three.
* If $Z$ is odd, $(f)=I^m$ for an integral ideal $I$ of $E$. Indeed a common divisor of the two factors above a prime of $Z$ would divide $2V^2$. The root exists precisely if $I$ is principal and, writing $I=(c)$, the unit $f/c^m$ is an $m$th power. For $\varepsilon=-1$ the unit test is automatic since imaginary quadratic fields have at most six roots of unity of orders dividing four or six and no nontorsion units. Thus for this sign and odd $Z$, $r=3$ requires an ideal class of exact order $m$. In particular (7) holds when $m$ does not divide the quadratic class number.
* If $A$ has no root, a single opposite coincidence distinguishes dimension one from three by the [opposite pair test](QuarticPairs.md#statement). For even $Z$ such a coincidence is impossible by its dyadic calculation, so then $r=3$.

For a further bound in dimension three see [the smaller trace field](QuarticTraceField.md). In particular the power equation alone has not supplied (7) with no restriction on $r$.

## Two cubes including a target divisible by three

For pairwise coprime signed integers $U,V,Z$ of absolute value greater than one with $V^3-U^3=Z^m$ and prime $m\ge5$, put $H=\max(|U|^3,|V|^3,|Z|^m)$. Then
$$
 \boxed{\log\log H\le2^{25}\min(\log\operatorname{rad}|U|,
                                      \log\operatorname{rad}|V|).}     \tag{8}
$$
No divisibility hypothesis at three is needed. Let $\zeta$ be a primitive cube root, $E=\mathbb Q(\zeta)$ and $A=(V-\zeta U)/(V-\zeta^2 U)$. The two factors have disjoint support away from three and are also coprime there to $V-U$. Their orders there are multiples of $m$. At three their orders agree because conjugation fixes the unique prime. Thus $(A)$ is an $m$th power of a fractional ideal even if $3\mid Z$. The [Eisenstein integers](SplitBinomialChords.md#statement) are principal and all six units are $m$th powers. Hence $A=x^m$ in $E$ and $x\bar x=1$.

Here $1-A$ has numerator supported over $3U$. With $d=\log\operatorname{rad}|U|$ the [exponent bound](PrimeDegreeLattice.md#exponent-bound) applied to absolute bases with signs gives $\log m\le900(d+\log3)\le2700d$ and $D\le2710d$. Since $V/U=(\zeta-A\zeta^2)/(1-A)$, we have $\log H\le3m h(x)+4\log2$. Use (1) and then interchange $U,V$, negating $Z$. This proves (8). Together with [the higher equal prime result](EqualExponentPhases.md), this covers two equal odd prime labels below the third prime. It makes no assertion of existence or of a complete exclusion of two-cube solutions.
