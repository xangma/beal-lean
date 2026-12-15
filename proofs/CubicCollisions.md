# Short ratios at the cubic denominator

[Research record](../research/results/cubic-residues.md#short-ratios-at-the-cubic-denominator) · [Lean lattice proof](../lean/CubicCollisions.lean) · [Finite checks](../scripts/verify_cubic_collisions.py)

## The only short pair

Let $X,Y$ be distinct coprime positive integers, $H=X+Y$, $G=X^2+XY+Y^2=H^2-XY$. In $U=(\mathbb Z/G)^\times$ write $t=X/Y$, $\mu=\langle-1,t\rangle$. As in the [forward denominator](../proofs/FermatCubicDenominator.md#the-forward-denominator), $G$ is odd and coprime to $XYH$, $t^2+t+1=0$, $t\ne1$ since $0<|X-Y|<G$, and $H/Y=-t^2$. Thus $\mu=\{\pm1,\pm t,\pm t^{-1}\}$ has order six.

**Claim.** For units represented by $0<a,b<H$, $a/b\in\mu$ exactly when $a=b$ or $\{a,b\}=\{X,Y\}$.

Indeed $G\ge3H^2/4>2H$ since $H\ge3$, so the signs of 1 are settled. Swapping $a,b$ leaves just $t,-t$. The corresponding norms $a^2+ab+b^2$ and $a^2-ab+b^2$ are divisible by $G$. The first is below $4G$ and could by size alone be $G,2G,3G$. The second is below $H^2<2G$. Norm divisibility also forgets which root is used at each prime. Instead keep the two oriented lattices.

* For $t$, $G\mid aY-bX$. Each product is below $G$, so $aY=bX$. Coprimality gives $(a,b)=n(X,Y)$ with $n>0$. Since $a+b<2H$, $n=1$.
* For $-t$, $0<aY+bX<H^2<2G$, so divisibility forces $aY+bX=G$. A particular solution is $(Y,H)$. All solutions are $(Y+nX,H-nY)$ for integral $n$, by coprimality. The second upper bound forces $n\ge1$, violating the first.

Conversely $X/Y=t$. The strict cutoff matters since $H/Y\in\mu$. [Beal.CubicCollisions.oriented](../lean/CubicCollisions.lean) checks the two linear divisibility implications given a Bézout identity. The group reduction and applications below are written proofs.

## Counting all short monomials

Now take a hypothetical least-height primitive $X=A^r,Y=B^s,H=C^u=X+Y$ with nonunit bases and independent labels 4 or odd primes. No minimality is used. Write $S=\langle[A],[B],[C]\rangle\le U/\mu$, $M=|S|$, $E=\exp S$. Let $\mathcal B$ consist of all nonnegative integer triples with $A^iB^jC^k<H$. The bases are pairwise coprime. A prime on each base reads off its exponent from the product, even for a base with hidden powers. Hence distinct triples give distinct integers, and the only collision in $S$ is between $(r,0,0)$ and $(0,s,0)$. Equivalently the only nonzero relation vectors in $\mathcal B-\mathcal B$ are $\pm(r,-s,0)$. In particular the three individual orders are at least $1+\max\{j:D^j<H\}$ for each corresponding base $D$.

For a uniform bound put
$$
 N(r,s,u)=\#\{(i,j,k)\in\mathbb Z_{\ge0}^3:su i+ru j+rs k\le rsu\}-2 .
$$
Every point in this closed simplex except $(0,0,u)$ gives a short product by $A^r,B^s<H$, $C^u=H$. Subtract the one collision too. Thus
$$
 M\ge |\mathcal B|-1\ge N(r,s,u)\ge \lceil rsu/6\rceil .
$$
For the last inequality, the strict simplex is covered by the unit cubes based at its strict lattice points by rounding down. Its volume is $rsu/6$ and the closed simplex adds at least the three vertices on the axes. The count uses the actual labels including repeats, 3 and 4. It needs no extraction of roots on $\mu$.

There is also an **exponent** restriction. Put $L=\operatorname{lcm}(r,s,u)$ and $T=rsu/L$. The common class $[X]=[Y]=[H]$ gives a surjection to $S$ from
$$
 \mathbb Z^3/\langle(r,-s,0),(r,0,-u)\rangle .
$$
By Smith normal form this is one infinite cyclic factor plus torsion of size $\gcd(rs,ru,su)=T$ (the maximal minors). The infinite generator has image of order dividing $E$. Consequently $M\mid TE$ and $E\ge\lceil(|\mathcal B|-1)/T\rceil$. With distinct reduced labels $T=1$ and **$S$ is cyclic**. For labels $k,k,l$ with $k\ne l$, $T=k$, and for three equal $k$, $T=k^2$. Only the generated quotient is considered.

## What a prime can see

Write $q^a\parallel G$, $\mu_q$ for the image on this prime power and $m_q$ for the size of the generated subgroup modulo $\mu_q$. At 3 the depth is one when present, $|\mu_3|=2$ and $m_3=1$. At every other factor $q\equiv1\pmod6$, $|\mu_q|=6$ since $t$ has order three already modulo $q$ (otherwise $3=0$). The local group is cyclic since units at odd prime powers are cyclic. In particular
$$
 m_q\mid q^{a-1}(q-1)/6\quad(q\ne3).
$$
Reduction to $q$ loses at most a factor $q^{a-1}$ and only a $q$-power, by the reduction kernel and the unchanged size of $\mu_q$.

Put $J=\operatorname{lcm}_q m_q$, $F=(\prod_q|\mu_q|)/6$. The kernel of $U/\mu\to\prod_q U_{q^a}/\mu_q$ is $(\prod_q\mu_q)/\mu$ by CRT with the single global orientation. Its order is $F$ and exponent divides six. Thus
$$
 J\mid E\mid\gcd(6,F)J,\qquad
 M\mid F\prod_q m_q,\qquad
 |\mathcal B|-1\le\min\big(F\prod_q m_q,\ T\gcd(6,F)J\big).
$$
These are explicit exclusions even when no two labels agree. For instance with $w$ prime factors other than 3, some local order must be at least $((|\mathcal B|-1)/F)^{1/w}$. A single prime power gives the full bound there. For any prime $p\ge5$ dividing $M$, its full depth in $E$ occurs in some $m_q$. Either $q=p$ with $a\ge2$, or $6p^{v_p(E)}\mid q-1$ with that order factor visible modulo $q$. The lower bound on $M$ alone does not prescribe its prime divisors.

For two terms with equal label $k$, the ratio of their bases has **exact order $k$ in $S$**. Its $k$th power is trivial, and smaller positive powers of the two bases are short and cannot be the exceptional pair by coprimality and size on their own supports. For $k\ge5$ the [earlier detecting-prime argument](../proofs/FermatCubicDenominator.md#simultaneous-roots-at-the-cubic-denominator) already gives a prime away from $k$ detecting order $k$ (quotienting by six preserves it). For two cubes, at every $q\ne3$ dividing $G$ the ratio cubed has order 3 or 6, forcing $9\mid q-1$. For fourth powers paired across the equality the fourth power has order 6 at each such prime, forcing $24\mid q-1$, and at 3 it would be $-1$, impossible. For fourth powers on the two summands the fourth power has order 3 away from 3, which alone supplies no factor of 2 in the ratio order. The global quotient order four still applies.

## Split controls and scope

The following exact controls test localization. Both have $X=A^4,Y=B^4,H=X+Y$ with coprime nonunit bases. The third base $c$ satisfies **only** $c^u\equiv H\pmod G$. In each row $c^u>H$. The first two bases alone already give the displayed group, since $u$ is coprime to $\varphi(G)$ and $[H]=[X]$.

| $(A,B,H;c,u)$ | prime powers of $G$ | $m_q$ in order | $M,E$ | short two-base classes | $N(4,4,u)$ |
|---|---|---|---|---|---|
| $(4,5,881;237026,7)$ | $3,7,13,37,61$ | $1,1,2,6,5$ | $360,180$ | 14 | 43 |
| $(3,5,706;333213,5)$ | $49,13,19,37$ | $7,2,3,6$ | $504,252$ | 17 | 34 |

[Replay](../scripts/verify_cubic_collisions.py) enumerates products of the three cyclic images modulo the single $\mu$. In both rows even the formal simplex with the modular third base has exactly the one predicted collision after omitting the total vertex. Every local quotient is smaller than even the actual two-base count. In the second row the factor seven disappears modulo 7. This proves splitting for the group and collision tests. It does not refute a possible stronger prime witness using the missing integer third power.

The [short common root](../research/results/cubes.md#short-common-root-at-the-cubic-denominator) concerns transfer to another term. The [repeated-power test](../research/results/cubes.md#repeated-power-torsion-at-the-cubic-denominator) locates particular torsion. Here one excludes every extra short monomial relation and every proposed group or local order profile violating the displayed bounds, with no shared exponent required. No entire reduced signature is eliminated. A contradiction would still need to force a forbidden relation or order profile from the integer equality, or supply another global obstruction.
