# A double logarithm from opposite quartic factors

[Height record](../research/results/quartic.md#double-log-height-from-opposite-quartic-factors) · [Prime support record](../research/results/quartic.md#quadratic-unit-from-opposite-quartic-factors) · [Checks](../scripts/verify_quartic_pairs.py)

## Statement

Consider any primitive positive sum of three nonunit powers with reduced labels, in the form
$$
 V^4-\varepsilon N=\delta Z^m,\qquad N=U^a,\qquad m\ge5\text{ prime},
 \qquad H=\max(V^4,N,Z^m),\qquad d=\log\operatorname{rad}U.
$$
Use either sign in each position whenever the equation permits. Put $\alpha^4=\varepsilon N$, $K=\mathbb Q(i,\alpha)$ and $F_j=V-i^j\alpha$. Assume that **some two distinct factors have the same class modulo $K^{\times m}$**. Then
$$
                         \boxed{\log\log H\le 2^{16}d.}                 \tag{1}
$$
The [three-factor theorem](GlobalRootHeight.md) already proves (1) if three classes coincide. A new possibility here is two disjoint pairs with different classes. Equivalently the assumption of (1) is that the four classes span a space of dimension at most one over $\mathbb F_m$. We do not know how to deduce that assumption from the power equation.

The [fourth power and square theorem](FourthPowerAndSquare.md) excludes square $N$, so $K$ has degree eight with all shifts of the indices and both signs of the multiplier, by the [factor action](BinomialFactorOrders.md#ideal-and-element-tests). In particular $\mu_m(K)=\{1\}$. An adjacent coincidence gives all four by shifting, while an opposite coincidence gives both opposite pairs. In the latter case the product $\delta Z^m$ makes their classes negatives of one another. Conversely, on a one-dimensional span, the shift and its inverse act by the same scalar since they are conjugate by a reflection. Thus the square of the shift acts trivially, giving the opposite coincidences.

From now on suppose **exactly two distinct classes** occur as opposite pairs.

## The quadratic unit and its support

Write $w=V/\alpha$ and choose the unique roots in $K$
$$
 x^m=(w-1)/(w+1),\qquad y^m=(w-i)/(w+i).
$$
Set
$$
 D(t)=\frac{(1-t)^m}{1-t^m},\qquad
 G=\frac{D(x)}{D(y)}
   =i\,\frac{w+1}{w+i}\left(\frac{1-x}{1-y}\right)^m .                 \tag{2}
$$
The identity $D(1/t)=D(t)$ implies $D(x)\in E=\mathbb Q(\alpha^2)$ since the automorphisms fixing $\alpha^2$ send $x$ to itself or its inverse. A shift sends $D(x)$ to $D(y)$. Hence $G\in E$ has norm one. It is nontorsion, since torsion in $K$ is an $m$th power there, and (2) would make the adjacent ratio $F_2/F_3$ an $m$th power.

The case $2\mid Z$ cannot occur. At a place where $F_0$ has maximal dyadic order, $v_2(F_0)=m v_2(Z)-2$ and $v_2(F_2)=1$ by the [dyadic calculation](BinomialFactorOrders.md#ideal-and-element-tests). Their difference multiplied by the ramification index dividing eight is indivisible by $m$. Here and below $v_q(q)=1$.

For odd $q\mid N$, $q\ne m$, call $q$ mixed if exactly one of $x,y$ reduces to one at a place over $q$. The property is independent of the place by the signed permutations of $x,y$ under the Galois group. Let $T$ be the set of mixed primes. Then
$$
 \begin{gathered}
 q\in T\ \Longrightarrow\
 4\mid v_q(N),\qquad q\text{ splits in }E,\qquad q\equiv\pm1\bmod m,\\
 |v_q(G)|=m v_q(N)/4 \quad(q\in T).                                  \tag{3}
 \end{gathered}
$$
At all other primes $G$ has order zero.

Indeed at odd $q\nmid N$ the rational expressions $1-x^m=2/(w+1)$ and $1-y^m=2i/(w+i)$ have nonpositive valuation. If the valuation is negative the pole cancels in $D$, and if zero the corresponding numerator is a unit. At two, $2\mid Z$ has been excluded. When $2\mid V$ or $2\mid N$, both power ratios reduce to one. The residue degree at two is at most two by the [inertia calculation](BinomialFactorOrders.md#where-a-residue-order-can-occur), so both roots reduce to one. Their distances to one have the same valuation $1+v_2(N)/4$, giving cancellation in (2).

At $q\mid N$ odd the two powers reduce to one, with depth $v_q(N)/4$. For $q\ne m$ each root either reduces to one with that depth or reduces to order $m$. This gives the order in (3) and cancellation at nonmixed primes. At $q=m$ both roots reduce to one. If $m$ does not split in $E$ the norm of $G$ already forces order zero. Otherwise $\alpha^2$ lies in the base completion, so the ramification index is at most two since adjoining $i$ is unramified. Thus $v_m(1-x),v_m(1-y)\ge1/2>1/(m-1)$, so the first term in the binomial expansion is strictly dominant and both depths equal $v_m(N)/4-1$.

For mixed $q$ the norm one property and nonzero order require splitting in $E$. Every element of the decomposition group then sends each root to itself or its inverse. A lift of Frobenius on the root reducing to order $m$ gives $q\equiv\pm1\bmod m$. If $4\nmid v_q(N)$, ramification is forced by the valuation of $\alpha$. Inertia fixes $i$ and contains the shift by two as a nontrivial subgroup of the cyclic shifts. That shift inverts both roots, which cannot act trivially on a reduction of odd order $m$. This proves (3). In particular for $\varepsilon=-1$ the set $T$ is nonempty since the units of an imaginary quadratic field are torsion.

## An exponent estimate for two distinct classes

In this case
$$
                              \log m\le8d.                              \tag{4}
$$
More precisely let $N_o$ consist of the full prime powers of $N$ for which $x$ reduces to order $m$ at some place. Each such prime $q$ is odd, differs from $m$ and satisfies $4\mid v_q(N)$ by the same inertia argument as for (3). All mixed primes occur, since a shift interchanges the two roots up to inversion. Thus $N_o>1$ for $\varepsilon=-1$. For $\varepsilon=+1$ and $m\ge7$ we claim
$$
                         N_o\ge H^{1-3/m}/(2^{24}m^4).                \tag{4a}
$$
Use the absolute logarithmic height $h$ and put $Y=h(w)$. For either sign we have
$$
 4Y=\log\max(V^4,N)\ge\log H-\log2,\qquad
 \max(h(x),h(y))\le(Y+\log2)/m.
$$
For $\varepsilon=+1$, at each finite place over $N$ outside $N_o$ the depth of $1-x$ is at least $v_q(N)/4-v_q(m)$. Indeed at $q=m$ the ramification index divides four, so $m\ge7$ gives strict dominance of the linear term even without splitting. The finite contribution to $Y$ is therefore at most $(\log N_o)/4+h(1-x)+\log m$. At infinity $|w|$ is constant across embeddings. Half the embeddings have real $\alpha$, so also real $x$ by uniqueness. For $|w|>4$ these have $x>0$ and $|1-x|\le|1-x^m|\le4/|w|$. Thus the archimedean contribution is at most $2h(1-x)+\log4$. Combining,
$$
 Y\le(\log N_o)/4+3(Y+\log2)/m+5\log2+\log m ,
$$
which gives (4a).

Since $H\ge2^m$, the right side of (4a) exceeds one for $m\ge53$ by $2^{m-27}>m^4$ at 53 and monotonicity of the ratio thereafter. Thus for either sign and $m\ge53$ some prime of $U$ has multiplicity divisible by four, because $a$ must be odd. In particular the distinct-pair case is impossible for fourth-power-free $U$ in that range. Every prime counted in $N_o$ has $m<q^8$ by the residue field size. This proves (4) when $N_o>1$, and otherwise $m<53<2^8$ suffices.

## Comparing the two pairs

Let $v$ run over the places of $K$, with usual absolute values and weights $\lambda_v$ equal to local degrees divided by eight. Only infinity and primes of $N$ contribute to $Y$. At each such place write $W=|w|_v$. If $W>64m^2$, choose $\xi,\eta\in\mu_m$ in the completion so that
$$
 |x-\xi|_v,\ |y-\eta|_v\le4m/W.
$$
At infinity apply the principal logarithm to $x^m,y^m$, whose distances to one are at most $2/(W-1)$. At finite places Hensel at $x,y$ for $T^m-1$ applies since the errors are at most $1/W<|m|_v^2$, and division by $|m|_v$ costs at most $m$.

If $\xi=1$ or $\eta=1$, charge $\log W$ to $\log(4m)$ plus $\log^+|1-x|_v^{-1}$ or $\log^+|1-y|_v^{-1}$ respectively. Their total weighted contribution beyond the constant is at most $2(Y+\log2)/m+2\log2$.

For $\xi,\eta\ne1$ set
$$
 C_v=i\left(\frac{1-\xi}{1-\eta}\right)^m,\qquad M=K(\mu_m).
$$
The completion at $v$ contains $\mu_m$, so an extension of $v$ to $M$ has local degree one over $K_v$. In particular the prime norm has no extra factor in its logarithm. Moreover **$G\ne C_v$**. Otherwise (2) would make $F_2/F_3$ an $m$th power over $M$, hence over $K$ by taking norms as $[M:K]\mid m-1$. This contradicts the two distinct classes.

For $\xi\ne1$ one has $|1-\xi|_v\ge1/m$ by the cyclotomic product at finite places and the chord length at infinity. Thus $(1-x)/(1-\xi)$ and $(1-\eta)/(1-y)$ differ from one by at most $8m^2/W$, as does $(w+1)/(w+i)$. Each factor has absolute value at most two. Telescoping the product of $2m+1$ factors in (2) gives
$$
 \log W\le(2m+5)\log2+2\log m+\log^+|1-G/C_v|_v^{-1}.                \tag{5}
$$
Only this last term requires a logarithmic form.

## The cost of the logarithmic form

Use the group of $S$-units of $E$ with $S$ consisting of infinity and the places over $T$. By (3) this contains $G$. Write $s=|S|$, $r=s-1\ge1$, $t=|T|$, $b=[M:\mathbb Q]\le8m$. Then
$$
 s\le2(1+t)\le6d,\qquad s\log s\le10d,\qquad s\log m\le20d.          \tag{6}
$$
Indeed $(1+t)!\le\operatorname{rad}U$ implies $(1+t)\log(1+t)\le2d$ by pairing the factors. Also $1+t\le3d$ by $d\ge\max(1,t)\log2$. For the last inequality use (4) and $t\log m\le2d$ from $m\le q+1$ for each mixed prime. Counting every prime of $N$ in this last step would lose the linear estimate in $d$.

The quadratic discriminant has absolute value at most $4\operatorname{rad}U$. By the [regulator inequalities](GlobalRootHeight.md#explicit-height-of-the-difference-ratio) and the [fundamental unit bound](TraceUnitHeight.md#generators-from-the-smaller-field), we can choose generators modulo torsion of height product $\Theta$ with
$$
 \log R_S\le \tfrac32 d+\log(3d)+2d\le6d,\qquad
 \Theta\le(s!)^2 2^{s-1}R_S\le e^{40d}.
$$
Here $\sum_{S_f}\log N\mathfrak p\le2d$. The generators still generate this same subgroup in $M$.

Use [Győry, Proposition 5](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=11) with the [corrected sign](https://publi.math.unideb.hu/paper/2418/), as in the [smaller group argument](SmallTraceGroups.md#bounding-the-generator-cost). Put $\log^*z=\max(1,\log z)$, $A=\max(1,h(C_v))\le2m$ and let $P_v$ be two at infinity and the absolute prime norm in $M$ otherwise. We have $\log P_v\le8d$ by the local degree observation. With the weaker normalization obtained by dropping a local degree,
$$
 \log^+|1-G/C_v|_v^{-1}
 \le c\frac{P_v}{\log P_v}\Theta A\log^*(P_v h(G)),\quad
 c\le24s\log^*(br)(\log^* b)^2(16\mathrm e b)^{3r+5}.
$$
Here $\log c\le500d$. Indeed $3r+5\le4s$, $\log(16\mathrm e b)\le6+\log m$, and (6) bounds $4s(6+\log m)$ by $224d$. The log of the remaining factors is at most $\log24+2\log s+3\log b$. Using $h(G)\le4(Y+\log2)+2m\log2$ from (2) and the heights of $x,y$ (apply the definition of $D$ separately), we obtain
$$
 \log^+|1-G/C_v|_v^{-1}
 \le e^{600d}\big(24d+\log(1+Y)\big).
$$
For example $h(G)\le8m(1+Y)$, $\log(8m)\le11d$, and $1/\log2<2$.

Finally sum (5), the small $W$ bound and the charges for a phase equal to one. The sum of weights over the relevant places is at most $1+\omega(U)\le3d$. Thus
$$
 (1-2/m)Y\le4+3d\big(10m+e^{600d}(24d+\log(1+Y))\big).
$$
With $J=\log(1+Y)$ this gives $1+Y\le e^{650d}(1+J)$ by (4). Now $\log(1+J)\le1+J/2$, so $J\le1300d+2$. Since $\log H\le4Y+\log2$, this proves even $\log\log H\le 2^{11}d$ for the distinct-pair case. Together with the three-factor case it proves (1).

If $U$ minimizes the largest base prime $P_*$ and $\rho=\log\operatorname{rad}(UVZ)/\log H$, the [primorial estimate](LeastBasePrime.md) gives $\log\log H\le2^{17}P_*$ on this branch, independently of $\rho$. Without a quartic pair coincidence the two roots need not be in $K$. Their quotient construction then has no established quadratic field of definition. The rank-two and rank-three class cases remain outside this proof.
