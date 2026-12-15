# Simultaneous approximation at one base

[Open height rate](../research/results/support.md#simultaneous-binomial-approximation-at-the-selected-base) · [Determinant result](../research/results/binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations) · [Previous bounds](LeastBasePrime.md)

## Decision

Take any primitive positive sum of three nonunit powers, including one of least height. The labels are independently $4$ or odd primes. Write $H$ for the largest term and $\rho$ for the log radical of the product divided by $\log H$. Choose $N=U^a$ attaining the least largest base prime $P_*$, and order the companions $V^k,Z^m$ by $k\le m$.

The following obstruction holds even for a nonminimizing choice. The signed congruences give **one simultaneous approximation with total precision between $T^k/\kappa$ and $kT^k/\kappa$ in the notation of (2)**. There is an exact separation inequality for any other fraction. In the diagonal binomial Padé test below, no positive degree gives a strict gain from this fraction or any signed monomial lift of the formal relation. Nor does the plane lattice area estimate for a new fraction suffice, even allowing prescribed factors shared with the numerator and denominator. The exact extra condition for this comparison is (6) below. This leaves open a better auxiliary approximation at the integer point or a different estimate.

To situate the test, put $d=\log\operatorname{rad}U$ and $h=\log H$. The [previous calculation](LeastBasePrime.md#the-cost-of-the-other-exponent) gives
$$
 \log m\le680 k^2d,\qquad \log h\le56m^3k^4d,\qquad d\le P_*\log4.
$$
Either $h\le2d/\rho$ or $k<4/\rho$. Thus $m=k$ is already covered for the double logarithm. For $m>k$ put $m=bk+j$, so $b\ge1$, $0<j<k$ and $\gcd(j,k)=1$. If $Z^j$ is a rational $k$th power then $Z$ is an integer $k$th power, and we may relabel $Z^m$ by $k$ as well. The difficult case allows $m$ to grow while $V^k$ supplies nearly all of the log radical. No lower bound on $\rho$ or separation of the summands is used.

## The actual roots and their precision

Put
$$
 Q=Z^b,\qquad w=Z^{j/k},\qquad T=\max(V,wQ),\qquad
 \sigma=\begin{cases}-1&H=N,\\+1&H\ne N.\end{cases}
$$
Then $V^k-\sigma Z^m$ equals $N$ for $H=N$ or $H=V^k$, and $-N$ for $H=Z^m$. In particular $H/2\le T^k\le H$ and $\log w\le(j/m)\log T$. The fraction $V/Q$ is reduced. We work with $k$th roots of $\sigma Z^j$, independently at the different places.

At $\ell\mid U$ let $d_\ell=a v_\ell(U)\ge3$, $c_\ell=v_\ell(k)$ and $e_\ell=d_\ell-c_\ell$. There is a root $\alpha_\ell$ satisfying
$$
 v_\ell(V-\alpha_\ell Q)=e_\ell.                                      \tag{1}
$$
Indeed $\sigma Z^m/V^k=1+\ell^{d_\ell}u$ with $u$ a unit. Set $\alpha_\ell=(V/Q)(1+\ell^{e_\ell}y)$. Divide $(1+\ell^{e_\ell}y)^k-1$ by $\ell^{d_\ell}$ and equate to $u$. The linear coefficient is a unit. For $\ell\nmid k$ or $\ell=k$ odd all higher coefficients vanish modulo $\ell$, as they do for $k=4,\ell=2,d_2\ge4$. Thus the nonzero simple root lifts one digit at a time. For $k=4,\ell=2,d_2=3$ the polynomial on the left is $y+3y^2+4y^3+2y^4$. The reduction $y+y^2=1$ has no binary solution and has simple roots over $\mathbb F_4$. The same lifting works in the unramified quadratic extension obtained by adjoining a root of $Y^2+Y+1$. In this case no rational dyadic fourth root exists since $\sigma Z^m/V^4\equiv9\bmod16$. Valuations still have integer values, normalized by $v_2(2)=1$, and determinants are rational integers. No factor of two in the local weight comes from this extension.

Let $t_\ell=\ell^{e_\ell}$, $\kappa=\prod_{\ell\mid U}\ell^{c_\ell}\mid k$. For $\sigma=+1$ take $t_\infty=T/|V-wQ|$. For $\sigma=-1$ set $t_\infty=1$ since there is no real root if $k$ is even and the negative root is far if $k$ is odd. All products over places below use just infinity and the primes of $U$. Then
$$
 T^k/\kappa\ \le\ \Pi:=\prod t_\nu=N t_\infty/\kappa
       \ \le\ kT^k/\kappa.                                             \tag{2}
$$
For the difference use the geometric sum between $T^{k-1}$ and $kT^{k-1}$. For the sum use $T^k\le N\le2T^k$. This includes both comparable terms and an arbitrarily small difference.

## The determinant with prescribed denominator

For a primitive integer pair $(u,v)$ with $uv\ne0$ write
$$
 M=\max(|u|,w|v|),\quad s_\ell=\ell^{v_\ell(u-\alpha_\ell v)},\qquad
 s_\infty=\max(1,M/|u-wv|)
$$
with $s_\infty=1$ instead for $\sigma=-1$. We have excluded the rational-root case. Put $S=\prod s_\nu$ and $I_n=\prod\min(t_\nu,s_\nu^{2n+1})$. Write
$$
 G(A,B)=\gcd(V,A)\gcd(Q,B).
$$
These factors are coprime to one another and to $U$, and divide $VB-QA$. If $Vv-Qu\ne0$, then
$$
 w G(u,v) I_0\le2TM.                                                  \tag{3}
$$
Indeed the finite overlap divides the nonzero determinant by (1). At infinity write it as $(V-wQ)v-Q(u-wv)$ when there is real improvement, using the ordinary triangle bound otherwise. In particular another fraction matching all precisions needs $M\ge wG(u,v)T^{k-1}/(2\kappa)$. A repeated denominator $v=Q$ gets the full factor $Q$ here.

For the diagonal construction define
$$
 g=\gcd(u^k,Z^j v^k)=\gcd(u^k,Z^j),\quad
 x=u^k/g,\quad y=\sigma Z^j v^k/g,\quad F=\max(|x|,|y|)=M^k/g.
$$
This retains the reduced height of the varying binomial argument even when $u$ absorbs some of the radicand. Use the [diagonal polynomials and identities](BinomialPowerGap.md#the-approximation-with-the-prescribed-denominator) with exponent $1/k$, homogenized as
$$
 P_n^*(x,y)=\sum_{i=0}^n\binom{2n-i}n\binom{n+1/k}i x^{n-i}(y-x)^i,
 \qquad Q_n^*=P_n^*\big|_{1/k\mapsto-1/k}.
$$
Let $L_n=k^n\prod_{\ell\mid k}\ell^{v_\ell(n!)}\le k^{2n}$. Both $L_n P_n^*,L_n Q_n^*$ have integer coefficients by the denominator calculation there. Put
$$
 A_n=uL_n P_n^*(x,y),\qquad B_n=vL_n Q_n^*(x,y),\qquad
 G_n=G(A_n,B_n),\qquad K=2^{k+8}k^2 .
$$
The index zero gives $(u,v)$. Consecutive pairs are independent since the adjacent polynomial determinant is a nonzero constant times $(y-x)^{2n+1}$. The Taylor and determinant identities are polynomial identities, also valid for negative arguments and at the finite places.

**Claim.** At every index with $VB_n-QA_n\ne0$,
$$
 wG_n I_n\ \le\ 2TM(KF)^n .                                          \tag{4}
$$
To check integrality of the order of contact, use
$$
 J(X,Y)=L_n\big(X P_n^*(X^k,Y^k)-Y Q_n^*(X^k,Y^k)\big)
        \ \in\ (X-Y)^{2n+1}\mathbb Z[X,Y].
$$
The binomial Taylor identity at $Y/X=1$ gives the divisibility over the rationals. Division by the monic factor preserves integrality. Thus $A_n-\alpha_\ell B_n=J(u,\alpha_\ell v)/g^n$ has valuation at least $(2n+1)v_\ell(u-\alpha_\ell v)$, since $\ell\nmid g$. This proof needs no binomial-series convergence assumption at 2 or a prime of $k$.

For $n\ge1$ each scaled homogeneous polynomial has sum of absolute coefficients at most $k^{2n}4^n3^{n+1}\le(36k^2)^n$, using $\binom{n+1}i$ as an upper bound for both generalized binomials. Hence $\max(|A_n|,w|B_n|)\le M(KF)^n$. The coefficient sum for $J/(X-Y)^{2n+1}$ is at most $2(36k^2)^n2^{kn+1}\le K^n$. Indeed set $X=1$ and multiply by $(1-Y)^{-2n-1}$ through degree $(k-2)n$. The sum of the multiplying coefficients is $\binom{kn+1}{2n+1}$. When $s_\infty>1$, evaluation at $u,wv$ gives
$$
 |A_n-w B_n|\le M(KF)^n s_\infty^{-2n-1}.
$$
The determinant proof of (3) now gives (4), including the case without real improvement.

## What the test needs

An index can yield a contradiction by this size and order estimate only if
$$
 I_n\le\min(kT^k/\kappa,S^{2n+1})                                    \tag{5}
$$
still leaves room for
$$
 I_n>\frac{2TM(KF)^n}{wG_n}.                                         \tag{6}
$$
At a single index (6) forces proportionality. Two consecutive successes are impossible. The overlap uses the **same** seed across the places. A large product of seed precisions can waste most of its benefit if it is on the wrong places.

Two necessary inequalities for (6) follow by using $T^k\ge\kappa I_n/k$ and the two parts of (5):
$$
 2M(KF)^n < (k/\kappa)wG_n T^{k-1},\qquad
 S^{(2n+1)(k-1)}>
 \frac{\kappa}{k}\left(\frac{2M(KF)^n}{wG_n}\right)^k.                \tag{7}
$$
There is an arithmetic cost to the second inequality. Let $E$ be the part of $|x-y|$ at primes outside $U$, counted with multiplicities. Then
$$
 S\le kF/E.                                                          \tag{8}
$$
Each finite precision divides $|x-y|$ by factoring $u^k-(\alpha_\ell v)^k$ and using $\ell\nmid g$. At the real place $|x-y|s_\infty\le kF$ follows from the difference of powers or the trivial $2F$. Thus a seed requiring large $S$ must have a small enough outside part $E$ and the right local branches. Equations (5)–(8) allow any size of $Z^j$ and any extra common factors $G_n$ with the given numerator and denominator.

### Using the given point

The given seed $(V,Q)$ has $M=T,\ F=T^k,\ E=1$. The index zero is proportional. The first step already gives the exact identity
$$
 VB_1-QA_1=2VQ(V^k-\sigma Z^m).
$$
It returns the original depth up to the displayed factors. For **all** $n\ge1$ and any seed with $M\ge T$ and $F\ge T^k$, (6) cannot hold. Indeed $wG_n\le wVQ\le T^2$ and $I_n\le kT^k$, whereas $(KF)^n\ge kT^k$. This credits even the full possible common factors with $V,Q$.

The same failure holds for every signed Laurent monomial in $U,V,Z$ that is a unit at the selected primes and solves the root condition by formal substitution of $V^k=\sigma Z^m$. The $U$-exponent must vanish. For $\pm V^r Z^t$ the $Z$-exponents give $mr+kt=j$, hence $r=1+kc$, $t=-b-mc$ for an integer $c$. The sign must give
$$
 \frac{(u/v)^k}{\sigma Z^j}=\left(\frac{V^k}{\sigma Z^m}\right)^{1+kc}.
$$
These include the fractions $(V/Q)(V^k/(\sigma Z^m))^c$ and their negatives when permitted. The reduced height on the right is $T^{k|1+kc|}$ by coprimality. Thus $F\ge T^k$ and $M\ge T$. Distinct monomial fractions already satisfy (3) at index zero. This classification uses only the formal substitution, leaving further relations on particular residues unrestricted.

Formally extracting an $l$th root of the binomial argument to use $l/k$ in place of $1/k$ cannot make its cleared height smaller than $T^k$ either. Indeed if $1\le l<k$ and $y/x$ is the $l$th power of a signed Laurent monomial as an identity in $V,Z$, then $l$ divides both $k(1+kc)$ and $m(1+kc)$, hence divides $1+kc$. Even granting the same precision cap (5), the reduced height $T^{k|1+kc|/l}$ already costs at least $T^k$ per degree in the same estimate. Extra perfect powers at particular points would need their own analysis.

Even for a new numerator, $Q\mid v$ gives $g=1$, $F\ge Z^m$, $M\ge wQ$ and $TM/(wG_n)\ge1$. Thus when $Z^m\ge H/2$, (6) fails for every $n\ge1$ with that denominator constraint, by (5) and $K>k$.

### Choosing a shorter fraction by area

Here is a second limitation, independent of monomial identities. Prescribe seed precisions at the selected places with product $S$ and a size allowance $M$. For this area calculation these are the guaranteed precisions and the allowed size. Any unexpected improvement at the actual lattice point is additional information.

At each finite place a precision $\ell^i$ amounts to $u\equiv\alpha_\ell v\bmod\ell^i$. In the exceptional quadratic case depth one has a rational residue and greater depth is impossible for primitive pairs, by the fourth-root calculation. Prescribe factors $d_1\mid V,\ d_2\mid Q$ dividing $u,v$ respectively, crediting their product $D=d_1d_2\mid G_n$ in every determinant. To secure $g\mid u^k$ require the additional factor $\prod_{\ell\mid g}\ell^{\lceil v_\ell(g)/k\rceil}$ on $u$. This factor is at least $\lambda=g^{1/k}$ and prime to $V$. We allow $g=1$ or any prescribed divisor of $Z^j$. Overlapping factors on opposite coordinates can preclude primitivity. In any case the two coordinate restrictions and the finite congruences give a lattice of covolume at least
$$
 \lambda D\prod_{\ell\mid U}s_\ell.
$$
Indeed each additional congruence is onto on the restricted lattice since the coordinate factors are coprime to $U$, and the moduli are pairwise coprime.

The box $|u|\le M,\ |v|\le M/w$ has area $4M^2/w$. At real precision $s_\infty>1$ even the relaxed strip $|u-wv|\le M/s_\infty$ inside this box has area at most $4M^2/(w s_\infty)$. The usual sufficient area test for a symmetric convex region asks for more than four times the covolume, so it must budget
$$
 M^2\ge w\lambda D S.                                               \tag{9}
$$
Indeed if half the region has area greater than the covolume, two points coincide modulo the lattice and their nonzero difference is in the region. This is a cost of that guarantee, which can overestimate the size of an individual lattice point. Grant even a primitive pair with the desired normalized precisions, nonzero coordinates and the prescribed $g$. For $n\ge1$ the budget in (9) gives
$$
 \left(\frac{M F^n}{wD}\right)^2
 \ge S^{kn+1}(wD/\lambda)^{kn-1}\ge S^{kn+1},
$$
since $\lambda\le w$. On the other hand (5) gives
$$
 I_n\le(k/\kappa)^{1/k}T S^{(2n+1)(1-1/k)}
      \le 2T S^{(kn+1)/2}.
$$
Here $k^{1/k}<2$ and
$$
 k(kn+1)-2(2n+1)(k-1)=(k-2)\big(n(k-2)-1\big)\ge0,
$$
with equality only for $k=3,n=1$. Thus the size allowance and guaranteed precisions alone cannot certify (6) with $D$, even dropping $K^n$. A new factor in $G_n/D$, a substantially better lattice point or savings in the cleared coefficient estimates would need separate justification. This argument allows credit for divisor constraints, including the entire prescribed denominator.

More precisely, now using the **actual** size and precisions of a primitive seed with $D\mid G_0$, write $B=M^2/(w\lambda D S)$ and $\lambda=g^{1/k}$. Substitution in (6) with the last bound from (5) requires
$$
 B^{(kn+1)/2} S^{(k-2)(n(k-2)-1)/(2k)}
 <
 \frac{(k/\kappa)^{1/k}}{2K^n}\frac{G_n}{D}
 \left(\frac{\lambda}{wD}\right)^{(kn-1)/2}.                         \tag{10}
$$
Thus when $G_n=D$, one needs a saving over the area budget even in the cubic tie, and a power saving in $S$ at every other degree.

## Scope and verification

The original powers supply (1)–(2) and the prescribed denominator. Neither the formal lifts nor the area estimate forces a second fraction good enough for (6). The variable $m$ still enters the previous double-log estimate cubically. In particular we have not proved or refuted $\log\log H\le C\rho^{-A}P_*$ for genuine equalities. The [earlier numerical control](LeastBasePrime.md#a-control-for-the-numerical-inequalities) misses the selected congruence, and [controls passing both summand congruences](SharedWholeTerms.md#what-simultaneous-congruences-allow) need not have the real precision of an equality. In fact once $0<|V^k-\sigma Z^m|<2N$ is required, divisibility by $N$ alone makes the absolute value exactly $N$. No relaxed example is used to decide that case.

[Lean](../lean/SimultaneousBinomial.lean) checks the dyadic identity, real determinant estimate, first step, full-size obstruction, logarithmic elimination in (7) and area costs. The local lifting, homogeneous polynomial estimates, arithmetic applications and lattice argument are written proofs. The earlier focused Lean check supplies the adjacent determinant implication. The inherited exact arithmetic check tests the Padé inputs at its documented finite degrees only.

```sh
lake env lean lean/SimultaneousBinomial.lean
{ printf 'import Mathlib.Tactic\nnamespace Beal\n'; sed -n '/^theorem pade_adjacent_separation /,/^$/p' lean/ThreePowers.lean; printf '#print axioms pade_adjacent_separation\nend Beal\n'; } | lake env lean --stdin
python3 -B scripts/verify_binomial_gap.py
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```
