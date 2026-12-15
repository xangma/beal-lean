# Euclidean splits at the actual base powers

[Open descent question](../research/results/lattices.md#forcing-a-smaller-euclidean-split) · [Exact two-power controls](../research/results/lattices.md#two-power-controls-for-euclidean-splits) · [Replay](../scripts/verify_euclidean_splits.py)

## Exact test

Suppose a least-height primitive positive counterexample exists across **all** signatures. Order its terms $X<Y<H=X+Y$. Write $X=A^r,Y=B^s,H=C^u$ with independent reduced labels (4 or an odd prime). Equality and primitivity give pairwise coprimality. Write
$$
 M(n)=\gcd_{\ell\mid n}v_\ell(n)\quad(n>1),\qquad M(1)=0
$$
where $\ell$ ranges over all prime divisors. The value at one is a rejection convention. By unique factorization, a nonunit power of exponent at least three is exactly an integer with $M\ge3$.

For each $T=B_i^e$ take $D=B_i^j$, $1\le j\le e$, $D<H$. Then $M(D)=jM(B_i)$, so a root or square can qualify through hidden powers. To allow every reduced relabelling, put $T=b^m$ with $m=M(T)$ and $M(b)=1$. The exact union of tested depths $D=b^k$ is
$$
 k=j m/e,\qquad e\mid m\text{ reduced},\quad 1\le j\le e,\quad b^k<H.
$$
If arbitrary presentations of exponent at least three are allowed, taking $e=m$ gives every depth. The controls below test even this larger set.

Take $W=Y$ for $T=X$, and $W=X$ otherwise. Put $a=\lfloor W/D\rfloor$, $R=W-aD$, $S=(a+1)D-W$. Then $0<R,S<D$ and $\gcd(R,S)=\gcd(W,D)=1$. On a summand, replacing $W$ by $H$ adds $T/D$ to the quotient and leaves both parts unchanged. On the height, $Y=(H/D-a-1)D+S$ exchanges the parts. These explain all orientations. For nested moduli the smaller residue is the reduction of the larger, and likewise for its complement. These relations are identities from addition and division.

A strict primitive descent by this rule exists **exactly** if at some allowed depth
$$
                  \min\{M(D),M(W-aD),M((a+1)D-W)\}\ge3.
$$
Indeed the parts sum to $D$ and are already coprime, with no normalization factor. Any successful split can be reduced to independent labels at a smaller height, contrary to minimality. Thus on the hypothetical least point **every** eligible $D$ must have a part equal to one or of maximal exponent at most two. Proving that this simultaneous failure is impossible is the missing implication. As a universal assertion about least counterexamples, forcing success would settle Beal by well-ordering.

* $D=H$ would just reproduce the input. A residue $\pm1\bmod D$ gives a unit part, including $1+1$ for $D=2$.
* If $D>X$ on $Y$ or $H$, the parts are $X,D-X$. Only the latter power is missing when $D$ qualifies. In particular $D=Y$ tests $Y-X$. For $X<Y<2X$, the test at $D=X$ also contains $Y-X$, paired with $2X-Y$, and cannot rescue failure at $Y$.
* For all other cases the two neighbouring errors above must be tested together. For example if $Y=aX+R$, the split at $X$ is $R,(a+1)X-Y$. The corresponding representatives from $H$ give no second power certificate. Even if one error is already a power, subtraction need not preserve this property.

This is a point-specific test. The [universal divisor theorem](../proofs/BaseRatioDescent.md) does not address the floor function. The [whole-base divisibilities](../proofs/WholeBaseLogarithms.md) concern the original differences. They do not themselves certify powers of both errors.

## Exact controls with a missing height or larger summand

Test the weaker inference that exact addition, primitivity and two genuine powers force a successful split on the available powers, even given a nonunit power on one side at **every** depth. It fails for either placement below. These are exact sums at the actual bases, without a prescribed bound on the moduli.

Fix arbitrary integers $p,q\ge3$. Choose distinct odd primes $l,m$ larger than $p,q$, with $m>l+1$. Put $w=1+l$. By CRT choose arbitrarily large $a>w^q+1$ with
$$
 a\equiv1\pmod{4w l^2},\qquad a\equiv1+m\pmod{m^2},
$$
and $v_d(a)=1$ at a fresh prime $d$ (prescribe $a\equiv d\bmod d^2$). Set $U=a^p$. Choose $b>3U$ satisfying
$$
 b\equiv w\pmod U,\qquad b\equiv1\pmod{4m^2},\qquad v_f(b)=1
$$
at a fresh prime $f$ outside the preceding moduli and $U$. The moduli are compatible since $a$ is odd and prime to $m$. Put $V=b^q$. Then $\gcd(U,V)=1$, $M(U)=p$, $M(V)=q$. Use both
$$
 U+V=H,\qquad U+(V-U)=V.
$$
In the first $v_2(H)=1$ since $U,V\equiv1\bmod4$. In the second $v_m(V-U)=1$ since $U\equiv1+pm\bmod m^2$ and $V\equiv1\bmod m^2$. The missing term thus has maximal exponent one in each sum.

At every $a^j$ for $1\le j\le p$, the parts are $w^q,a^j-w^q$ in both sums. The second has $l$-valuation one since $w^q\equiv1+ql\bmod l^2$. At every $b^j$ for $1\le j\le q$ below the height, the parts are $U,b^j-U$. The latter has $m$-valuation one. All parts exceed one. Thus even a genuine power on one side everywhere leaves the partner of maximal exponent one everywhere. The missing larger summand itself cannot be a power modulus.

## Exact controls with a missing smaller summand

Here we also rule out the weaker inference from two retained powers and nonunit parts, without assuming a power part at every depth. For arbitrary integers $p,q\ge3$ use
$$
 b=t^p+c,\quad H=b^q,\quad Y=t^{pq},\quad X=H-Y.
$$
We construct coprime positive $t,c$, with $t$ arbitrarily large after fixing $c$, so $1<X<Y$. The exact maximal exponents will be $1,pq,q$ respectively on $X,Y,H$. In particular the higher multiplicity on $Y$ is deliberate. This family does not prescribe two arbitrary exact maximal exponents independently.

For $0\le i<q$ put $f_i(z)=\sum_{k=0}^i\binom qk z^k$. Representatives for the smaller summand modulo $t^j$ and for $Y$ modulo $b^j$ are respectively
$$
 P_j=c^q f_{\lfloor(j-1)/p\rfloor}(t^p/c)\quad(1\le j\le pq),\qquad
 Q_j=(-c)^q f_{j-1}(-b/c)\quad(1\le j<q).
$$
These polynomial expressions follow by truncating the two binomial expansions. For fixed $c>1$ and large $t$, $P_j$ is positive of degree less than $j$ in $t$, and $Q_j$ has degree $j-1$ in $b$. Thus the split includes $P_j$ or $|Q_j|$ respectively, even for a negative representative. Both parts exceed one eventually, including at index zero where the absolute representative is $c^q$.

**Indices $1\le i<q$.** We can give each nonconstant truncation a prime of valuation one. Indeed
$$
 (1+z)f_i'(z)-q f_i(z)=-(q-i)\binom qi z^i.
$$
Choose a positive integer $K$ divisible by every previously used prime, 2 and all primes dividing $(q-i)\binom qi$. A prime $l\mid f_i(K)>1$ is fresh since $f_i(K)\equiv1\bmod K$. Its root $K\bmod l$ is simple by the identity and is neither zero nor $-1$ (at $-1$ the identity precludes vanishing). Choose a lift $z$ modulo $l^2$ with $v_l(f_i(z))=1$ by avoiding the unique lift giving zero. For the $P$ family prescribe $t=1,c=z^{-1}$ modulo $l^2$. For the $Q$ family use a separate fresh prime and lift with $t=1,c=(-1-z)^{-1}$ so $-b/c=z$ there. Use each prescription once per index occurring on that side. All corresponding absolute representatives have a prime of valuation one.

**Index zero and the three exponents.** Use distinct fresh primes $l>p$, $h>q$, $d>q$, $e$, $g$, all odd. Prescribe the following residues modulo the square of the indicated prime.

| Prime | $t$ | $c$ | Consequence |
|---|---|---|---|
| $l$ | $1+l$ | $1$ | $v_l(t^j-c^q)=1$ for $1\le j\le p$ |
| $h$ | $h$ | $1+h$ | $v_h(b-c^q)=1$ since $b-c^q\equiv(1-q)h\bmod h^2$ |
| $d$ | $1$ | $d$ | $v_d(X)=1$ by the first binomial term |
| $e$ | $e$ | $1$ | $v_e(t)=1$ |
| $g$ | $1$ | $g-1$ | $v_g(b)=1$ |

CRT first fixes a positive $c>1$. Choose $t$ in its classes, imposing $t\equiv1$ at every additional prime dividing $c$. Hence $\gcd(t,b)=1$. Taking $t$ sufficiently large gives the required order and nonunit parts. At index zero the complement of $c^q$ has valuation one by the first two rows, and at every other index the absolute representative has valuation one. This covers every depth on both powered terms. The missing small summand has no eligible power modulus.

## Scope

The [replay](../scripts/verify_euclidean_splits.py) uses exact integer arithmetic for $3\le p,q\le9$, all ordered choices, including composite exponents. It checks order, coprimality, valuation certificates for the maximal exponents, the simultaneous residues, nonunit parts and a valuation-one obstruction in each split. The proofs are uniform. The controls lack precisely one whole power and cannot refute the three-power implication or model minimality. To get descent one must still use the third global power together with the other two to force both neighbouring errors to be nonunit powers at the **same** eligible depth.
