# The infinite places of the cubic comparison at 23

[Record](research/records/infinite-places-of-the-cubic-comparison-at-23.json) · [Replay](verify_cubic_pade_infinity.py) · [Diagonal comparison](BinomialPowerGap.md#the-approximation-with-the-prescribed-denominator) · [Earlier phase product](CubicPhaseContact.md)

## Input and conclusion

Use the review proof `proofs/CubicPade23.md` at `3f095556f4941017100cc64580bf3c0641ea92e1` in the sibling height-review worktree. Here
$$
 P=2^{23}-1,\quad \theta=P^{1/3}>0,\quad N=P^a d^3,
 \quad V^3-\varepsilon N=\delta Z^{23}
$$
with $a\ge2$, $3\nmid a$, $d\ge1$, either sign on each side and pairwise coprime positive integers $N,V,Z$. Put $F=\mathbb Q(\theta)$, $K=F(\zeta)$, $\zeta=e^{2\pi\mathrm i/3}$, $\sigma\theta=\zeta\theta$, $\sigma\zeta=\zeta$. The review supplies
$$
 f=V-\varepsilon d\theta^a=g^i c^{23},\qquad
 g=1+\theta,\quad -11\le i\le11,\quad c\in F^\times,
$$
with $g$ nontrivial modulo 23rd powers in $F$. We take this class calculation as input. For the archimedean proof alone the displayed representation suffices, with nontriviality used for the obstruction below. Write
$$
 A=\sigma f/f,\quad B=\sigma g/g,\quad u=c/\sigma c,\quad
 X=\tfrac13\log N,\quad D=\log V-X,\quad H=\log V.
$$
Test $D\ge4$, so $f>0$. We prove the following bounds, using natural logarithms.

* On the simultaneous analytic branch defined below, $D\le0.31X+72$.
* For $i=0$ every phase satisfies $D\le22X+80$.
* For $i\ne0$ the other phases admit no gain for $H\ge500$ from the specific twisted one-ratio comparison below, even allowing the actual height of a reduced approximant. This leaves those phases open.

Indeed $u^{23}=B^i/A$. With $b=\log(1+\theta)<5.32$, integral projective coordinates give $h(B)\le b$. The ratio $A$ is a fractional linear function of $V/(\varepsilon d\theta^a)$ with coefficients of modulus one, as is its inverse. The latter argument has height $H$ by cubing and coprimality. Thus
$$
 |h(A)-H|\le\log2,\qquad |23h(u)-H|\le11b+\log2<23\cdot2.58.       \tag{1}
$$

## One phase determines all embeddings

Use $j=0,1,2$ cyclically for $\sigma^j$, and conjugate the formulas for the other three embeddings. Write
$$
 s_j=1-\varepsilon e^{-D}\zeta^{aj},\quad r_j=1+\zeta^{-j}/\theta,
 \quad \nu=i/23,\quad \xi=e^{2\pi\mathrm i/23}.
$$
Then $f_j=Vs_j$, $g_j=\theta\zeta^j r_j$. With powers near one defined by the analytic logarithm, uniquely
$$
 c_j=(V/\theta^i)^{1/23}\zeta^{-2ij}\xi^{k_j}s_j^{1/23}r_j^{-\nu}.
$$
Here $2\cdot23\equiv1\pmod3$. Reality and positivity at zero and conjugation force $(k_0,k_1,k_2)=(0,-t,t)$ for one $t\bmod23$. Consequently
$$
 u_j=\xi^{e_j}\beta_j(s_j/s_{j+1})^{1/23},\quad
 (e_0,e_1,e_2)=(t,-2t,t),\quad
 \beta_j=\zeta^{2i}(B_j/\zeta)^\nu=\zeta^{2i}(r_{j+1}/r_j)^\nu.       \tag{2}
$$
The signs of the offsets reverse on conjugation. In particular the centered analytic branch matches all places or none. At a fixed complex orientation a single nonzero offset can match at most two of the three, and exactly two for the choice $t\ne0$. Even allowing any one analytic germ of a 23rd root of $B^i$ at $B=\zeta$ just multiplies by a constant phase. These are the possibilities from conjugation and the root equations. No assertion realizes each $t$ in a primitive sum.

For all $j$, $|B_j/\zeta-1|\le\sqrt3/(\theta-1)<1/115$ and $|\beta_j|<2$. Also $|\log s_j|\le2e^{-D}$, giving
$|u_j-\xi^{e_j}\beta_j|\le e^{-D}$ by $|e^z-1|\le2|z|$ for $|z|\le1/2$.

## Gain when t is zero

For $i\ne0$ use the review's homogeneous pair
$$
 P_n^*(U,W)=\sum_{l=0}^n {n+\nu\choose l}{n-\nu\choose n-l} U^l W^{n-l},
 \qquad Q_n^*(U,W)=P_n^*(W,U).
$$
They have positive coefficients summing to $\binom{2n}n\le4^n$. At $(1+z,1)$ the coefficient of $z^l$ in the first is $\binom{n+\nu}l\binom{2n-l}n$ by Vandermonde. Put $P_n,Q_n$ for these evaluations. The [Padé identity](BinomialPowerGap.md#the-approximation-with-the-prescribed-denominator) extends on $|z|<1$ as
$$
 Q_n(z)(1+z)^\nu-P_n(z)
 =(-1)^n z^{2n+1}\sum_{l\ge0}{n+\nu\choose 2n+1+l}{n+l\choose n}z^l.
$$
Indeed expand $(1+w)^{n+\nu}/(w^{n+1}(w-z)^{n+1})$ on $|z|<|w|<1$. Its $w^{-1}$ coefficient is the series on the right before the prefactor, and the residues at $0,z$ give the left divided by that prefactor. This handles negative $i$ too. The absolute first binomial at $l=0$ is $|\nu|\prod_{j=1}^n(j^2-\nu^2)/(2n+1)!\le4^{-n}$ and decreases thereafter. Consecutive determinants are nonzero monomials of degree $2n+1$ by the nonzero first omitted coefficient and the degree bound.

At $|z|\le1/115$ the absolute remainder divided by $4^n$ is at most
$$
 \frac{|z|}{1-|z|}\left(\frac{|z|^2}{16(1-|z|)}\right)^n
 \le e^{-4-12.25n}.
$$
With $U=\zeta^{-1}\sigma g$, $W=g$ form
$$
 T_n=23^{n+v_{23}(n!)}(uQ_n^*(U,W)-\zeta^{2i}P_n^*(U,W)).
$$
The multiplier clears coefficients by the factorial block argument in the linked proof. At finite places $|T_n|_v\le\max(1,|u|_v)$. At infinity, (2) with $t=0$ and the remainder give the bound
$2\cdot23^{n+v_{23}(n!)}(4(1+\theta))^n\exp(-\min(D,4+12.25n))$.
Thus for $T_n\ne0$,
$$
 \min(D,4+12.25n)\le 9.986n+H/23+2.58+\log2,                      \tag{3}
$$
since $b+\log4+(23/22)\log23<9.986$. No finite contact is credited.

Set $q=(D-4)/12.25$. One of $n=\lfloor q\rfloor,\lfloor q\rfloor+1$ works by the determinant since $U/W\ne1$. In the lower choice the loss from rounding in (3) is at most $12.25-9.986$, in the upper at most $9.986$. Hence
$$
 D\le9.986(q+1)+(X+D)/23+2.58+0.694,
$$
giving $D\le0.31X+72$. For instance if $d=1$ and $a\ge210$, the review's independent lower bound $H>11X/8$ contradicts this since $X>5.314a$. Thus in that range only nonzero offsets can remain.

For $i=0$ and $t=0$, $u\ne1$ and $|1-u_j|\le e^{-D}$ give $D\le h(u)+\log2$ with $23h(u)\le H+\log2$, stronger than required. If $i=0$, $t\ne0$, every $|1-u_j|>1/5$ by (2) and $2\sin(\pi/23)>1/4$. Also $|u_j^{23}-1|\le3e^{-D}$. Therefore $0\ne\Phi_{23}(u)$ has modulus at most $15e^{-D}$ everywhere at infinity. At finite places its cost is at most $22h(u)$ in total. This gives $D\le22h(u)+\log15$, hence $D\le22X+80$.

## What a phase correction costs

Suppose $it\ne0\pmod{23}$. The unique quadratic subfield of the $S_3$ field $K$ is $\mathbb Q(\zeta)$, ramified at 3, while $\mathbb Q(\xi)$ is unramified there. Any nontrivial abelian subextension of $K$ would contain that quadratic field. Thus the extension by $\xi$ has degree 22. For any $y\in K$ approximating the centered $\beta_j$, a twist $\xi^l y$ with $l\ne0$ matches the required phase at **one of 22** extensions of each fixed embedding. The middle embedding gets its own match. Using only the two outer matches would undercount.

More generally a selection $S$ of $s$ distinct nonzero twists in
$\prod_{l\in S}(u-\xi^l y)$ matches on fraction $s/22$ of the extensions. If the stabilizer of $S$ in $(\mathbb Z/23)^\times$ has size $h$, the monic polynomial with roots $\xi^l$ has coefficient degree $22/h$ over $K$, and $h\mid s$ by free action. Thus degree times number of factors is at least 22, attained by a coset. For example pairing opposite twists costs degree 11 and two factors. Descending the product does not change the weighted fraction. This counts corrections by exact phases of the same approximation.

Here is a quantitative obstruction even if denominators of $y$ are optimally reduced. Let
$E_j=\log^+|y_j-\beta_j|^{-1}$, $\bar E=\sum_j E_j/3$.
We have $B^i\ne y^{23}$ since if $B$ were a 23rd power in $K$, the three classes of $g$ would coincide, their product $2^{23}$ would make each trivial, and the quadratic norm to $F$ would contradict the input. The same applies to $B^i$ by coprimality.
Where $E_j>0$, factoring differences of powers gives
$|y_j^{23}-B_j^i|\le23\cdot3^{22}e^{-E_j}$. Therefore
$$
 \bar E\le h(y^{23}-B^i)+\log(23\cdot3^{22})
 \le 23h(y)+11b+\log2+\log(23\cdot3^{22})<23h(y)+90.
$$
Also $D\le23h(u)+60$ by (1). The contact obtained by the triangle estimate at a matching embedding uses $\min(D,E_j)$ up to constants. Even crediting this in full and allowing **four additional log units per factor at every embedding**, the average credit per factor is at most
$$
 \frac{\min(D,\bar E)}{22}+4
 \le\frac{23\min(h(u),h(y))+90}{22}+4
 < h(u)+h(y)\qquad(H\ge500).
$$
Indeed $\max(h(u),h(y))\ge(500-60)/23$ and $22\max-\min>178$. This is below the ordinary separate projective height cost per factor. For clarity, at unmatched embeddings where $|y_j-\beta_j|<1/16$, (2), $|\beta_j|>0.99$ and the phase separation give $|u_j-\xi^l y_j|>1/8$ for the unmatched twist. There is no large proximity there. Where the approximation is poor we claim no extra gain from it.

This obstruction applies to the stated triangle comparison through a common centered approximant, including the Padé ratios when defined. It gives no bound on accidental cancellation, on gains from correlated denominators beyond separate heights, or on comparisons using additional arithmetic information. In particular neither the class computation nor the local branch analysis here proves that $t=0$ is forced. The large-$V$ case with $it\ne0$ remains open.
