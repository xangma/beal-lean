# The surviving class at exponent 23

[Research record](../research/results/cubes.md#surviving-cubic-class-at-23) · [Exact residue checks](../scripts/verify_cubic_class_sieve.py) · [Infinite places](CubicPadeInfinity.md)

Set $P=2^{23}-1$. Suppose pairwise coprime positive $N,V,Z$ satisfy
$$
 V^3-\varepsilon N=\delta Z^{23},\qquad
 N=P^a T^{69},\quad a\ge2,\quad 3\nmid a,\quad 1\le T\le P^{a/200}.
$$
All parameters are integers and both signs are allowed. Then necessarily
$$
 \boxed{a\equiv1\bmod69,\quad \gcd(T,23\cdot277\cdot967\cdot1657)=1,\quad
 V\equiv-\varepsilon T^{23}P^{(a-1)/3}\pmod{529}.}                  \tag{1}
$$
Moreover $\delta=1$, $V^3>P^{201a/100}$, and in the [notation at infinity](CubicPadeInfinity.md#one-phase-determines-all-embeddings) the class is $i=1$ and the phase $t$ is nonzero. For $T=1$ this rules out all but one of the 46 residue classes of $a\bmod69$ not divisible by three. It gives a necessary condition in the surviving class, with no assertion of existence.

## Removing the trivial class

Use the [class calculation](CubicPade23.md#the-cubic-class) with $d=T^{23}$, $\theta=\sqrt[3]P$, $F=\mathbb Q(\theta)$, $\zeta$ a primitive cube root, $K=F(\zeta)$ and $\sigma\theta=\zeta\theta$, $\sigma\zeta=\zeta$. Thus
$$
 f=V-\varepsilon T^{23}\theta^a=g^i c^{23},\qquad
 g=1+\theta,\quad -11\le i\le11,\quad c\in F^\times,\quad u=c/\sigma c.
$$
Write $L=\log\theta$, $X=\log N/3$, $H=\log V$, $D=H-X$. We have $X\le1.345aL$. The [sharper finite comparison](CubicPade23Sharp.md) gives $H>2.01aL$, hence $\delta=1$ and $D>4$.

If $i=0$, then $u^{23}=f/\sigma f$, $23h(u)\le H+\log2$. At all places over $p\mid P$, inertia gives $u\equiv1$ and $v_p(1-u)\ge a/3$ as in the class calculation. Let $\kappa$ be complex conjugation. The element $U=u\kappa(u)-1$ is nonzero since $|f|\ne|\sigma f|$ by their different real cross terms. Its finite depths contribute at least $aL$ to $h(1/U)$, as conjugation permutes the places above each prime. At the identity and its complex conjugate,
$$
 |U|=\big||f/\sigma f|^{2/23}-1\big|\le4 e^{-D}.
$$
Indeed $|f/\sigma f|$ lies between $(1-e^{-D})/(1+e^{-D})$ and its reciprocal, and raising to $2/23$ moves the value toward one. These embeddings have total weight $1/3$. Therefore
$$
 aL+(D-\log4)/3\le h(U)\le 2(H+\log2)/23+\log2.
$$
This is impossible since $H=X+D$, $X\le1.345aL$, $1/3>2/23$ and $aL>10$. Hence $i\ne0$.

## Three split primes

Write $a=3s+r$, $r=1,2$. Work at $q=277,967,1657$, successively. Each is prime, $q\equiv1\bmod23$, and $x^3=P$ has three distinct roots modulo $q$. They give all reductions of $\theta$ by simple lifting. The values $1+x$ are nonzero. Put $\chi(y)=y^{(q-1)/23}\bmod q$. The three $\chi(1+x)$ are not all equal. Thus if $q\mid T$, all reductions of $f$ equal the unit $V$ and $f=g^i c^{23}$ forces $23\mid i$, already excluded.

Otherwise put $v=-\varepsilon V/(T^{23}P^s)\bmod q$. At all three roots we require
$$
 \chi(v+x^r)=0\quad\text{or}\quad
 \chi(v+x^r)=\chi(1+x)^i\chi(P)^{-s}.
$$
This follows by dividing $f$ by $-\varepsilon T^{23}P^s$. At a nonzero reduction $c$ is a local unit. Allowing zero explicitly retains the possibilities with $q\mid Z$.

The [replay](../scripts/verify_cubic_class_sieve.py) starts with all 529 pairs $(i,s)\bmod23$ for each $r$. It allows every $v$ independently at each prime, requiring a common $v$ for the three roots at that prime.

| $r$ | After 277 | After 967 | After 1657 | Final pairs |
|---|---:|---:|---:|---|
| 1 | 32 | 4 | 2 | $(0,15),(1,0)$ |
| 2 | 32 | 6 | 2 | $(0,7),(1,7)$ |

Since $i\ne0$, the survivors give $i=1$ and $a\equiv1$ or $23\bmod69$. If $23\mid a$, $N$ itself is a 23rd power. Moving the terms gives two signed 23rd powers summing to a cube. This contradicts [Darmon–Merel, Main Theorem 3](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf#page=2) with the modularity hypothesis supplied by [Breuil, Conrad, Diamond and Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1). The solution is primitive and nontrivial since $N>1$.

## The lift at 23 and the phase

The polynomial discriminant $-27P^2$ is prime to 23. Thus the local integral algebra modulo 529 is $(\mathbb Z/529)[Y]/(Y^3-P)$. Here $g$ is a unit by its norm, so $c$ is integral above 23. In this algebra $(1+Y)c^{23}$ is determined by the three coefficients of $c$ modulo 23 by binomial expansion. The replay checks all $23^3$ choices.

* No output is a scalar unit. Hence $23\nmid T$, for otherwise $f$ would be the unit $V$ modulo 529.
* Among outputs with coefficients of $Y,Y^2$ equal to $1,0$, the only scalar coefficient is 1. Since $s=(a-1)/3$ is divisible by 23, dividing $f$ by $-\varepsilon T^{23}P^s$ again gives $g$ times a 23rd power. This gives the last congruence in (1).

Finally $a\ge70$. If $t=0$, the [centered branch](CubicPadeInfinity.md#gain-when-t-is-zero) gives $H\le1.31X+72$. But $(2.01-1.31\cdot1.345)\,70\cdot5.314>72$, a contradiction. Thus a remaining candidate must have $t\ne0$. The three split tests cannot exclude $(r,i,s\bmod23)=(1,1,0)$, because $v=1$ always passes using the comparison element itself.
