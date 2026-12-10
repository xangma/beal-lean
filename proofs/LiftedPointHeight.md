# Height and discriminant of a lift of a primitive power sum

Let $A^r+B^s=C^u=H$ be a primitive positive equality with bases greater than one. Each exponent is independently 4 or an odd prime. Put $t=A^r/H$, $h=h(t)=\log H$, $R=\operatorname{rad}(ABC)$, $M=\max(r,s,u)$ and $\sigma=1/r+1/s+1/u$. Primitivity fixes the three contacts of the reduced fraction $t$ without prescribing a prime divisor of a base. Mihăilescu’s theorem already disposes of a unit base. [Reduction to nonunit bases](LeastHeightDescent.md)

**Theorem.** For every hyperbolic reduced signature there is a three-point Galois cover of exact orders $r,s,u$, of computable degree $d$ with $\log d\ll\log(2M)$. One can choose its defining field $K$ and all deck maps before choosing the bases. Every point $P$ above this particular $t$ has a field $L=K(P)$ satisfying
\[
 [L:\mathbb Q]\le d^3,\qquad
 \log\operatorname{rd}(L)\le\log\operatorname{rad}(2d)+3\omega(2d)\log d
           \ll \log^2(2M).                                                     \tag{1}
\]
Here $\operatorname{rd}(L)=|D_L|^{1/[L:\mathbb Q]}$, $\omega$ counts distinct prime factors, and the implied constants are effective and absolute.

The integral algebra of the fibre has a different discriminant. Let $J_\pi(t)$ be twice the logarithm of its index in its maximal order, divided by $d[K:\mathbb Q]$. The fixed fibre over 2 splits completely over $K$. Relative to its index one has
\[
 \tfrac43 h-\tfrac53\log2-\log\!\bigl(d\operatorname{rad}(2d)\bigr)
 \le J_\pi(t)-J_\pi(2)<(3-\sigma)h. \tag{2}
\]
The fixed contribution at every bad prime cancels in this difference. Since $M\log2\le h$, the field bound is $O(\log^2(2+h))$, while the excess index is at least $4h/3-O(\log(2+h))$. This comparison gives no upper bound for $h$.

## A cover and a field chosen from the exponents

Put $m=\operatorname{lcm}(r,s,u)$ and take the least prime $q\equiv1\bmod 2m$. In $\mathbb F_q^\times$ choose $\lambda,\mu,\nu$ of orders $2r,2s,2u$ using one generator. Set $S=\mu+\mu^{-1}$, $T=\nu+\nu^{-1}$,
\[
 x=\frac{T-\lambda^{-1}S}{\lambda-\lambda^{-1}},\quad y=S-x,\qquad
 D=\begin{pmatrix}\lambda&0\\0&\lambda^{-1}\end{pmatrix},\quad
 E=\begin{pmatrix}x&1\\xy-1&y\end{pmatrix}.
\]
The determinant-one matrices $E,DE$ have traces $S,T$ and distinct eigenvalues $\mu^{\pm1},\nu^{\pm1}$ respectively. The projective images of $D,E,(DE)^{-1}$ have product one and exact orders $r,s,u$. Use their generated subgroup $G\subseteq\mathrm{PSL}_2(\mathbb F_q)$ in its regular action. Riemann existence gives a connected geometric $G$-cover $\pi:X\to\mathbb P^1$ with these three inertia orders at $0,1,\infty$. Its degree is $d=|G|\le q(q^2-1)/2$. Riemann–Hurwitz gives $2g-2=d(1-\sigma)$. Linnik's effective bound $q\le c(2m)^b$ with absolute constants and $m\le M^3$ give the asserted growth of $d$. The auxiliary characteristic $q$ is chosen from the exponents alone. [Darmon–Granville, §3, Proposition 3.1](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=13) · [Xylouris, §1](https://doi.org/10.4064/aa150-1-4)

Mark an unramified point above the rational parameter 2 to choose an integral model away from the primes dividing $2d$. This marking belongs to the cover and imposes no condition on $P$. Over $\mathbb Z[1/(2d)]$ the section 2 is disjoint from all three branch sections. In the coordinate $1/(t-2)$ the marking lies over infinity and the three branch values $-1/2,-1,0$ are pairwise disjoint. The fine scheme of such marked $G$-covers is finite étale over the configuration of three distinct branch points. Its geometric fibre at our configuration has at most $d^2$ points, since a based monodromy homomorphism from the free group on two generators is determined by two elements of $G$. The marking removes conjugacy ambiguity. Pull the Hurwitz scheme back along the branch configuration over $\mathbb Z[1/(2d)]$. Take the connected component containing our marked cover. It is $\operatorname{Spec}\mathcal O_K[1/(2d)]$, with $[K:\mathbb Q]\le d^2$. Pulling back the universal object gives the cover with its $G$-action and tame good reduction away from $2d$. We use the original $t$ for the specialization throughout. [Liu, Wood and Zureick-Brown, §11.1, Proposition 11.4 and §11.3](https://arxiv.org/pdf/1907.05002#page=43)

On the fibre above $t$, arithmetic Galois acts by translations commuting with the regular deck action. Fixing one point fixes them all. Hence $L/K$ is Galois with group isomorphic to a subgroup of $G$, and $a=[L:K]$ divides $d$. The generic algebra of this fibre is $L^{d/a}$. At every finite place $v$ of $K$ the three nonnegative intersection numbers are $r v(A),s v(B),u v(C)$, with at most one nonzero. At a pole the last number is $v(1/t)$. Beckmann's specialization theorem makes $L/K$ unramified at every $v\nmid 2d$. These are the good places used below, including those dividing the bases. The extension $K/\mathbb Q$ is also unramified away from $2d$. [Darmon–Granville, Proposition 3.2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=14)

For a local number-field extension of ramification index $e$ the different exponent upstairs is at most $e-1+v_{\rm up}(e)$. Over the maximal unramified part this follows by differentiating an Eisenstein polynomial for a uniformizer. Its nonzero derivative terms have distinct valuations modulo $e$, and the leading term has the displayed valuation. Weight this bound by residue degrees at each rational prime $\ell\mid2d$. Since each absolute $e\le [L:\mathbb Q]\le d^3$, the contribution to $\log\operatorname{rd}(L)$ is at most $(1+\lfloor\log_\ell d^3\rfloor)\log\ell$. This proves (1). For the relative discriminant $\mathfrak d_{L/K}$ there is a sharper estimate. Since every relative $e$ divides $d$, writing $k=[K:\mathbb Q]$ gives
\[
 D_{\rm rel}:=\frac{\log N_{K/\mathbb Q}\mathfrak d_{L/K}}{ka}
 \le\frac1k\sum_{v\mid2d}(1+v(d))\log Nv
 \le \log\operatorname{rad}(2d)+\log d .                                    \tag{3}
\]
Here $Nv$ is the size of the residue field and $v$ takes value one on a uniformizer. These bounds concern the indicated choice of $K$. Arbitrary further extensions of $K$ may introduce additional ramification. [Dedekind–Hensel discriminant bound](https://arxiv.org/pdf/0908.1233#page=8)

## Where the height occurs on this fibre

Normalize $\mathbb P^1_{\mathcal O_K}$ in $K(X)$. This finite map is flat of rank $d$ even at bad primes. Indeed the normal source is Cohen–Macaulay in dimension at most two, the base is regular, and finite integral extension over the normal base preserves local dimensions by going down and incomparability. Miracle flatness applies. The determinant of the trace pairing defines an effective Cartier divisor and commutes with base change. At a horizontal branch section of order $n$ its coefficient is $d(1-1/n)$ by the characteristic-zero tame different. The only other possible prime divisors are whole vertical fibres, with coefficients defining a fixed integral ideal $\mathfrak V$ supported above $2d$. This divisor description on the regular base includes its closed points. [Finite normalization](https://stacks.math.columbia.edu/tag/0ADX) · [Miracle flatness](https://stacks.math.columbia.edu/tag/00R4) · [Trace discriminant](https://stacks.math.columbia.edu/tag/0BVH) · [Tame different](https://stacks.math.columbia.edu/tag/0C1B)

Pull back the integral algebra along the section $[A^r:C^u]$ to obtain the order $\mathcal T_t\subset L^{d/a}$, with maximal order $\widetilde{\mathcal T}_t$. Primitivity identifies its intersections with the three horizontal sections even at the bad primes. Pulling back the discriminant divisor therefore gives the ideal identity
\[
 \operatorname{disc}(\mathcal T_t)=
 \mathfrak V\,(A)^{d(r-1)}(B)^{d(s-1)}(C)^{d(u-1)}
 =[\widetilde{\mathcal T}_t:\mathcal T_t]^2\,\mathfrak d_{L/K}^{\,d/a}.       \tag{4}
\]
The brackets in (4) denote the index ideal, given locally by the module length. The last equality follows by change of basis in the trace pairing over each DVR. In particular, with $V_\pi=(dk)^{-1}\log N\mathfrak V\ge0$,
\[
 J_\pi(t):=\frac{2\log|\widetilde{\mathcal T}_t/\mathcal T_t|}{dk}
 =(r-1)\log A+(s-1)\log B+(u-1)\log C+V_\pi-D_{\rm rel}.                    \tag{5}
\]
For every good place $v\mid A$ the local index length is exactly $d(r-1)v(A)/2$, although the field is unramified there. The analogous formulas hold over $B,C$.

The mark above 2 is $K$-rational and the deck maps give every other point of that fibre over $K$. Its section $[2:1]$ has intersection ideal $(2)$ at zero and unit intersection ideals at the other two marks. The same trace-discriminant calculation gives $J_\pi(2)=V_\pi+(1-1/r)\log2$, including at 2. More generally, for **every** reduced rational $t'=a'/c'$ away from the three marks, let $D_{\rm rel}(t')$ denote its normalized relative field discriminant. Formula (4) before inserting the powers gives
\[
 \begin{aligned}
 J_\pi(t')-J_\pi(2)+D_{\rm rel}(t')
  ={}&(1-1/r)\log(|a'|/2)+(1-1/s)\log|c'-a'|\\
     &+(1-1/u)\log|c'|.
 \end{aligned}
\]
Thus the corrected comparison has the same value for every such marked cover of this signature. The perfect-power contacts give (3) at the actual $t$. The three base terms in (5) sum to less than $(3-\sigma)h$ and at least $\tfrac23\log(A^r B^s H)$. Since the smaller summand is at least one and the larger is at least $H/2$, (3) proves both sides of (2).

There is a local obstruction to controlling this index by the point field. At **any** good place and a cusp of order $n$, pass to a fixed finite unramified extension that splits the cusp and contains the $n$-th roots of unity and the needed residue-unit roots. The completed tame map has parameter $z^n$ after extracting a unit by Hensel's lemma. For contacts $z^n=\varpi^{nj}$, $j\ge1$, the generic algebra of this block is split for every $j$. In its maximal order the lattice with basis $1,z,\ldots,z^{n-1}$ is obtained from the basis $1,y,\ldots,y^{n-1}$, $y^n=1$, by multiplying the $i$-th power by $\varpi^{ij}$. The index length is $j n(n-1)/2$ per block. Even when each point separately is rational, the integral fibre remembers how closely its different points meet. This control is local. It makes no assertion of unbounded global solutions.

On the actual curve the height of the point has a direct normalization. The pullback of the $m$-fold differential
\[
 \frac{(dt)^m}{t^{\,m(1-1/r)}(1-t)^{\,m(1-1/s)}}
\]
has divisor $m(1-\sigma)\pi^*[\infty]$. At $0,1$ the zeros of the differential cancel the denominators. At a point over infinity its order is $mu(1-\sigma)$. Equip this power of the canonical bundle with the resulting pulled-back ordinary height. Its height divided by $m$ is **exactly** $(1-\sigma)h(t)$ at every point above $t$. Another adelic metric on that line bundle adds a term bounded for the chosen cover. An effective bound for coefficients of an equation for the cover still leaves the evaluation at $t$ undetermined. Estimates asserting that a curve has small algebraic points do not select the point over $t$. Nor does the equality give integrality on the complement of the cusps at a good prime of $ABC$. [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B) · [Bilu–Strambi, Theorem 1.2](https://arxiv.org/pdf/0809.0345#page=2) · [Javanpeykar–von Känel, Lemma 4.3](https://www.maths.tcd.ie/EMIS/journals/DMJDMV/vol-19/37.pdf#page=8)

## The remaining inequality

One sufficient **unproved** estimate on these actual fibres is
\[
       J_\pi(t)-J_\pi(2)\ \le\ \beta\log R+C(1+\log d)^j,
       \qquad 0\le\beta<140/71,                                               \tag{6}
\]
with effective absolute constants $\beta,C,j$ and $C,j\ge0$. For a counterexample the existing result gives $\log R<(71/105)h$. Substituting in (2) would leave $(4/3-71\beta/105)h$ bounded by $C(1+\log d)^j+\log(d\operatorname{rad}(2d))+\tfrac53\log2$. Since $M\log2\le h$, this is an effective absolute height bound by comparison with a fixed power of $1+\log(2+h)$. A finite search would then still be necessary. A per-signature point-height bound with unrestricted dependence on $d$ leaves infinitely many signatures. Indeed $m\mid d$ and $d\ge M$, so even a term proportional to $d$ cannot in general be absorbed using $M\log2\le h$. Bounding only $D_{\rm rel}$, even by zero, gives no upper estimate for the index in (6). Fixed-signature finiteness in Darmon–Granville does not evaluate it. [Existing full-conjecture height comparison](FullConjecture.md#a-height-estimate-that-would-suffice) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=15)

The argument covers repetitions, every placement of 4 and every support of the even base. The only nonhyperbolic reduced triple is $(3,3,3)$, already excluded with all other equal-exponent cases by Fermat's Last Theorem. In the dyadic index-one case $H=2^N$, choose any reduced $u\mid N$ and $C=2^{N/u}$. Equation (4) restricted to the primes above 2 and the local bound in (3) give
\[
 J_{\pi,2}(t)-J_{\pi,2}(2)\ \ge\ \big((1-1/u)N-(1-1/r)-1-v_2(d)\big)\log2,
\]
where $J_{\pi,2}$ counts only the dyadic part of the index. This remains true when both left primes exceed $\ell+1$ for every $\ell\mid AB$. In fact (4) gives the exact difference $((1-1/u)N-(1-1/r))\log2-D_{{\rm rel},2}$. As $M\le N$ and $v_2(d)=O(\log(2N))$, the excess dyadic index equals $(1-1/u)N\log2+O(\log(2N))$ uniformly. The point-field bound permits that growth. [Index-one diagnostic](LeastHeightDescent.md#the-two-real-orderings-of-the-same-pair)

The cover construction, the Hurwitz specialization and (4) on the arithmetic surface are written proofs. Six Lean lemmas verify the trace equations, the trace-determinant square, the tame index length, the differential order, the lower height inequality and the conditional cutoff. [Lean proofs](../lean/ThreePowers.lean)
