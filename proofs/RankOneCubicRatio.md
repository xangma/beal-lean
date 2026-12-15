# Rank one for the cubic unit ratio

[Research record](../research/results/cubic-units.md#rank-one-exponent-of-the-cubic-unit-ratio) · [Cubic setup](CubicTraceUnit.md#what-the-trace-retains) · [Local inputs](CubicTraceUnit.md#exactly-where-the-companion-enters) · [Replay](../scripts/verify_rank_one_cubic_ratio.py)

## Bound independent of height

Use a primitive positive sum of three nonunit powers $N=U^a,V^3,Z^m$ with independent reduced labels and prime $m>3$. The height $H$ can be any of these three terms. Write $V^3-\varepsilon N=\delta Z^m$ as in the [signed normalization](GlobalRootHeight.md#statement). Take $\alpha$ the irrational real cube root of $\varepsilon N$, $\zeta$ primitive of order three, $K=\mathbb Q(\zeta,\alpha)$, $F_i=V-\zeta^i\alpha$ and assume
$$
 A=F_1/F_0\notin K^{\times m}.
$$
Let $x^m=A$, $J=K(x)$, $P=(1-x)^{-1}$, $u=P^m(1-A)$, $\xi$ primitive of order $m$, $M=K(\xi)$, $L=M(x)$, $n=[L:\mathbb Q]\le6m(m-1)$. This is Galois over $K$, and $[L:M]=m$ by prime-to-$m$ descent and the [degree argument](CubicTraceUnit.md). Let $\tau$ fix $M$ and send $x$ to $\xi x$. Define
$$
 r=\frac{x-\xi}{1-\xi x},\qquad
 \gamma=\frac{\tau(u)}{\tau^{-1}(u)}
 =\left(\frac{1-\xi^{-1}x}{1-\xi x}\right)^m=-r^m .
$$
Put $d=\log\operatorname{rad}U$, $B$ the largest prime of $U$, and use absolute logarithmic heights $h$.

**Theorem.** If $\gamma=\omega\eta^D$ with $\omega$ torsion, $\eta\in L^\times$ and $D\ge1$ integral, then
$$
 \boxed{D\le512 n^4 B^8},\qquad
 \log H\le3\log D+128n^4 B^8 h(\eta).
$$
Thus $\log D\ll d+\log m$ effectively, without requiring a regulator bound or stability under conjugation. The proof uses the small residue degree **in $K$** via a Frobenius lift, even when the local degree after adjoining $\xi$ is large.

## Exact finite multiplicities

Write $s_i=1-\xi^i x$ and $b_\ell=v_\ell(N)$ with valuations normalized by $v(\ell)=1$. The table lists the excess **integral** depth $c_\ell$ of the exceptional $s_i$ above the common depth of the others, at any place of $L$ over $\ell$. Zero means all depths agree. Let $e_3$ be the absolute ramification index of $K$ at 3.

| Prime | $c_\ell$ |
|---|---|
| $\ell\mid U$, $\ell\nmid3m$ | $b_\ell/\gcd(3,b_\ell)$ |
| $3\nmid Z$, at 3 | $e_3(1/2+b_3/3)$ |
| $3\mid Z$, at 3 | $0$ |
| $m\mid U$, at $m$ | $((m-1)b_m-3m)/\gcd(3,(m-1)b_m)$ |
| all remaining primes | $0$ |

Indeed $\prod s_i=1-A=(\zeta-1)\alpha/F_0$. For $\ell\ne m$ the $m$th roots of unity remain distinct. A pole of $x$ gives equal depths, and otherwise positive depth of $1-A$ singles out one factor with that depth. Away from $3m$ this happens exactly on $U$, with depth $b_\ell/3$. Adjoining $\zeta,\xi$ is unramified there and $\alpha$ gives ramification index $3/\gcd(3,b_\ell)$ by valuation and extraction of a cube root of a unit. The unit $A$ gives no further ramification. At 3 when $3\nmid Z$, $F_0$ is a unit, giving the displayed formula in the same way. Here $e_3=2$ or 6 since $K$ is the cubic splitting field containing $\mathbb Q(\zeta)$. When $3\mid Z$ all $F_i$ have depth at least $1/2$ since their pairwise differences have that depth and their product has depth at least $m$. Thus $v(1-A)\le0$.

At $m$ outside $U$ we again have $v(1-A)\le0$. For $m\mid U$ put $t=b_m/3$. Irrationality excludes $a=3$, so $b_m\ge4$ and $t>m/(m-1)$. In the completion of $K$, take $\exp(\log A/m)$. The logarithm has depth $t$ and $t-1>1/(m-1)$, so the exponential converges and gives a root at depth $t-1$ from 1. Its other translates are at depth $1/(m-1)$ since that is the depth of $1-\xi^i$ for $i\ne0$. The absolute index in $L$ is $(m-1)3/\gcd(3,(m-1)b_m)$. Indeed, after the totally ramified cyclotomic step over $\mathbb Q_m$ and unramified $\zeta$, adjoining $\alpha$ either requires ramification three by valuation or only extraction of a unit cube root. Multiplying the depth difference by this index proves the table.

At each prime with positive excess all exceptional indices occur as the place varies, by $\tau$. Thus $\gamma$ has integral depths $\pm m c_\ell$ on two branches and zero elsewhere. It is nontorsion since some prime divides $U$. In particular $h(\eta)\ge\log2/n$ from a nonzero finite depth. The exact valuation constraint is
$$
 D\mid m\gcd_{c_\ell>0}c_\ell.
$$
For instance $3\nmid UZ$ already gives $D\mid m e_3/2$. Large multiplicities elsewhere cannot simply be dropped.

In $L^\times/\mu(L)$, which is torsion-free, $D'=D/\gcd(D,m)$ divides the class of $s_{-1}/s_1$ by Bézout. Translating and chaining the step-two edges gives this divisibility for **every** $s_i/s_j$. Conversely these divisibilities imply the original $D$ test since $D\mid mD'$. For a candidate passing the finite test, one exact remaining check is to divide the fractional ideal of $s_{-1}/s_1$ by $D'$ in additive divisor notation, test principality and then divisibility of the remaining ordinary unit modulo torsion by $D'$. This is an equivalence, with no assumption that the unit is divisible.

## A local estimate with the base residue size

For each $\ell\mid U$ choose a place of $L$ with exceptional index zero. There $x$ is near 1. From
$$
 r-1=(1+\xi)(x-1)/(1-\xi x)
$$
and the table we have $v(1+\gamma)\ge v(r-1)\ge b_\ell/3$ for $\ell\ne m$, and $v(1+\gamma)\ge v(r-1)=b_m/3-m/(m-1)$ for $\ell=m$. Write $b=v(1+\gamma)>0$. Both $\gamma,\eta$ are local units.

Let $q$ be the size of the residue field **below this place in $K$**, so $q\le\ell^6$. Lift its Frobenius to an element $\sigma$ of the decomposition group of $L/K$. This uses only surjectivity onto the residue Galois group, valid also at ramified primes. Let $w=|\mu(L)|$, even with $w\le2n^2$ since $\varphi(w)\le n$ and $w\le2\varphi(w)^2$ by prime factorization. Set
$$
 z=(\eta^q/\sigma\eta)^w.
$$
Then $z\equiv1$ at the chosen place. It is nontorsion, since otherwise $q h(\eta)=h(\sigma\eta)=h(\eta)$, impossible. Take $c$ the least power of $\ell$ at least $2n$, so $c\le2n\ell$. We have $v(z^c-1)>1/(\ell-1)$. Starting at depth at least $1/n$, each $\ell$th power increases a depth $a$ to at least $\min(\ell a,1+a)$ by binomial expansion. Once strictly above that threshold, the linear term gives the exact increment one and prime-to-$\ell$ powers preserve depth.

Now $(z^c)^D=(\gamma^q/\sigma\gamma)^{wc}$. Since $\sigma$ preserves this place and $w$ is even, the right side differs from 1 by depth at least $b$, also for $\ell=2$. Consequently
$$
 b\le v_\ell(D)+v(z^c-1),\qquad
 v(z^c-1)\log\ell\le n\big(cw(q+1)h(\eta)+\log2\big).
$$
The last inequality uses the local contribution to the height of the inverse and the triangle inequality. Thus $b\log\ell\le v_\ell(D)\log\ell+9n^4\ell^7 h(\eta)$. In particular no residue order of size $\ell^{[L:\mathbb Q]}$ is charged. Summing over $\ell\mid U$ gives
$$
 \log N\le3\log D+64n^4 B^8 h(\eta).
$$
Indeed there are at most $B$ primes and the possible correction at $m\mid U$ is less than $4\log B$, absorbed using $h(\eta)\ge\log2/n$.

## The other size direction

Set $y=V/|\alpha|$. The previous bound suffices up to an absolute factor in height when $y$ is bounded. For $y\ge64$ use an embedding with $\alpha$ real. Then $A$ is nonreal and $|A-1|\le4/y$. Choose the conjugate $x=\exp((\log A)/m)$ using the principal logarithm, possible by $[L:M]=m$. This gives $|x-1|\le4|A-1|/m$ by the power series. Since $|1-\xi|\ge4/m$, one gets $|r-1|\le4|A-1|\le1/4$. Also $|x-\xi|\ne|1-\xi x|$ since $\xi$ and $x$ are nonreal. In this embedding $|\gamma|\ne1$.

Thus $t=\eta\bar\eta$ is positive and different from one, of degree at most $n^2$, and
$$
 |\log t|=2m|\log |r||/D\le64m/y .
$$
For $y\ge64m$ this gives $|t-1|\le128m/y$. Its nonzero absolute value is at least $\exp(-n^2(2h(\eta)+\log2))$ by the height of the inverse. Hence in all cases
$$
 \log^+ y\le\log(128m)+n^2(2h(\eta)+\log2).
$$
Using $H\le2N\max(1,y)^3$ proves the stated height estimate (use $n\ge m$, $\log(128m)\le 3m$ and $n h(\eta)\ge\log2$).

Finally $h(x)=h(A)/m$ and $h(A)\le(\log H)/3+3\log2$ by the [cubic parameter identity](CubicTraceUnit.md#what-the-trace-retains). Therefore
$$
 D h(\eta)=h(\gamma)=m h(r)\le 2h(A)+2m\log2\le\log H+4m\log2 .
$$
Combining yields $D\le6n\sqrt D+132n^4B^8$ using $\log D\le\sqrt D$. Absorb $6n\sqrt D\le D/2+18n^2$ to obtain the claimed bound.

## Rank-one decision

For any proposed generator this yields
$$
 \log\log H\le \log(1+h(\eta))+O(d+\log m)
$$
with effective absolute constants. Conversely $h(\eta)\le h(\gamma)\le\log H+4m\log2$. Thus a generator with $\log(1+h(\eta))\ll d+\log m$ would suffice, but its existence at that scale is equivalent up to absolute constants to the desired height estimate itself. Even maximal extraction in rank one can save only $O(d+\log m)$ additively in the logarithm of the generating height. This does not assume a stable cyclic group, bound higher-rank generators or supply the unrestricted missing-root estimate. The [general group estimate](SmallTraceGroups.md) uses a different argument. No genuine equality is excluded.

Run `python3 -B scripts/verify_rank_one_cubic_ratio.py` for finite checks of the arithmetic inputs. The proof is written, with no Lean formalization.
