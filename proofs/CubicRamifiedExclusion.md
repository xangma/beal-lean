# Excluding all cube sizes when the exponent divides the selected base

[Research record](../research/results/cubic-units.md#ramified-cubic-unit-exclusions) · [Class certificates](../scripts/verify_cubic_ramified.gp) · [Moving family](CubicUnitFamily.md)

## Statement

Take integers $b\ge8$, $b\equiv2\bmod6$, $P=b^3-1$ cube-free, $\theta=\sqrt[3]P>0$ and $F=\mathbb Q(\theta)$. Let $m\ge73$ be a prime divisor of $P$ with $m\nmid h_F$. Then there are **no** pairwise coprime positive $N,V,Z$ satisfying
$$
 V^3-\varepsilon N=\delta Z^m,\qquad
 N=P^a d^3,\quad a\ge2,\quad 3\nmid a,\quad 1\le d\le P^{am/144}
$$
for integer $a,d$ and either sign in each position. No size condition on $V$ is imposed. In particular the theorem excludes $N=(P^s t^3)^r$ for $r>2$, $s,t\ge1$, $3\nmid sr$ and $t\le P^{sm/144}$, including $N=P^r$ for $3\nmid r$.

The [PARI/GP replay](../scripts/verify_cubic_ramified.gp) certifies these examples. Its last column is a multiple of the class number by [the quotient version of bnfcertify](https://pari.math.u-bordeaux.fr/dochtml/ref/General_number_fields.html#bnfcertify). None is divisible by the corresponding $m$.

| $b$ | $P$ | $m$ | Certified multiple |
|---:|---:|---:|---:|
| 8 | 511 | 73 | 108 |
| 14 | 2743 | 211 | 747 |
| 20 | 7999 | 421 | 1170 |
| 32 | 32767 | 151 | 5400 |
| 38 | 54871 | 1483 | 6327 |
| 44 | 85183 | 283 | 10044 |
| 50 | 124999 | 2551 | 1989 |
| 56 | 175615 | 103 | 23490 |

## The exponent prime forces the trivial class

Use the [unit calculation](CubicUnitFamily.md#one-generator-for-varying-exponents), with $K=F(\zeta)$, $\sigma\theta=\zeta\theta$, $\sigma\zeta=\zeta$ and $\zeta$ a primitive cube root of unity. The interval for $m$ and large lower bound on $b$ in the moving-family theorem are unnecessary here. Indeed $P\equiv7\bmod9$ still rules out $3\mid Z$. The ideal of $f=V-\varepsilon d\theta^a$ is an $m$th power by the same product calculation. Its ideal root is principal since $m\nmid h_F$.

Put $g=b-\theta$, $B=\sigma g/g$ and $A=\sigma f/f$. The unit $g$ of norm one generates the units modulo $m$th powers. To see nontriviality, at a place over $m$ put $s_m=v_m(P)\in\{1,2\}$ with $v_m(m)=1$. The ramification index is three and inertia contains $\sigma$. An $m$th root of $g$ in $F$ would produce an $m$th root of $B$ reducing to one. Its $m$th power would differ from one to depth at least $1+1/3$, whereas $v_m(B-1)=s_m/3$. The rank-one unit calculation now gives
$$
 f=g^i c^m,\qquad u=c/\sigma c,\qquad u^m=B^i/A,\qquad |i|\le(m-1)/2 .
$$
Inertia gives $u\equiv1$ above $m$. If $i\ne0$, then $v_m(B^i/A-1)=s_m/3$ since $v_m(A-1)\ge as_m/3$. This is again impossible. Thus $i=0$.

## Combining finite and infinite places

Write $L=\log\theta$, $X=(\log N)/3=aL+\log d$, $H=\max(X,\log V)$. We have $mh(u)\le H+\log2$. At each place over $p\mid P$ put $s_p=v_p(P)$ with $v_p(p)=1$. Since $u$ reduces to one by inertia and $u^m=1/A$, its depth at one is at least $as_p/3$ for $p\ne m$. At $m$ it is at least
$$
 \max(1/3,as_m/3-1)\ge as_m/12.
$$
Here $u\ne1$ since $\sigma f\ne f$. Let $\kappa$ be complex conjugation and $W=u\kappa(u)-1$. This is nonzero since $|f|\ne|\sigma f|$. The finite depths persist for $W$ since $\kappa$ permutes places over each prime. Together they contribute at least $aL/4$ to $h(1/W)$.

As in the [product formula for a global root](BinomialFactorOrders.md#product-formula-including-a-small-selected-term), the identity and its conjugate have total weight $1/3$. For $H-X>\log4$, the ratio $|f/\sigma f|$ lies between $(1-z)/(1+z)$ and its reciprocal for $z=e^{X-H}$. Raising it to $2/m$ moves it toward one, so $|W|\le4z$. For smaller $H-X$ use zero contribution. Hence
$$
 aL/4+(H-X-\log4)_+/3\le h(W)\le 2(H+\log2)/m+\log2 .
$$
The function $2H/m-(H-X-\log4)_+/3$ attains its maximum at $X+\log4$. As $X\le(1+m/48)aL$, this forces
$$
 (1/4-2/m-1/24)aL\le (1+6/m)\log2 .
$$
This fails already at $m=73$, $a=2$, $P=511$: in fact the left side is at least $(1/4-2/73-1/24)(2/3)\log511>0.751$ while the right side is below $0.751$. Both bounds improve or stay fixed as the parameters increase. The [rational checks](../scripts/verify_cubic_family.py) verify this strict comparison. The argument does not treat arbitrarily large cube multipliers $d$ or replace the class hypothesis.
