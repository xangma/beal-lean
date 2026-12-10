# Where an obstructing prime goes under quadratic descent

Let $X=A^r$, $Y=B^s$, $X+Y=C^p$ be a primitive positive equality in nonunit bases. Here $C$ is odd, $p$ is prime and $r,s$ are independently 4 or odd primes. Put $F=\operatorname{sf}(X)$, $G=\operatorname{sf}(Y)$, $J=\operatorname{sf}(C)$ and $D=FGJ$. These three squarefree factors are pairwise coprime. Write $C=Jc^2$. For the checkpoint assume that $C$ has an odd divisor $t\le\max(3,P(D))$, that $p$ is the least reduced label on the height, and that on each summand $T$ exactly one prime $q_T\nmid 2D$ has $p\nmid v_{q_T}(T)$. The two primes are distinct, either may be $p$, and primes of $p$-divisible depth are unrestricted. Every equality has a term with a small odd prime. Its placement on an odd height and the singleton conditions are extra. [Small-prime and two-support theorem](PairedSquareTargetCurves.md#what-the-common-removed-prime-bounds)

Take $p>P_*(D)=\max(K(D),30,\max_{d\mid D} h(\mathbb Q(\sqrt{-d})))$. Here $b=\max(163,P(D))$, $P(1)=1$, $M_D=2^8D_{\rm odd}^2$ and $K(D)=\max(b,(1+b)^{2\dim S_2(\Gamma_0(M_D))})$. These cutoffs are computable, for instance by reduction of positive binary quadratic forms and the dimension formula. The earlier principal descent supplies signed $f,g\ne0$ and
$$
 L=Ff^2,\quad M=Gg^2,\quad L+M=C,\qquad X=LV^2,\quad Y=MU^2.
$$
The two positive prefactors are coprime of opposite parity. With $\alpha=f\sqrt F+g\sqrt{-G}$ and $\beta=\bar\alpha$ we have $\alpha\beta=C$, $V=(\alpha^p+\beta^p)/(\alpha+\beta)$ and $U=(\alpha^p-\beta^p)/(\alpha-\beta)$. The following arguments work at every height and with either even summand. [Integral generator, units and signs](ComplementaryLehmerPowers.md#a-common-integral-generator)

## Allocation on the actual roots

On either side write $(T,N,Z,e)=(X,L,V,r)$ or $(Y,M,U,s)$, let $d_e=e/\gcd(e,2)$ and put
$$
 \epsilon=[p\mid N]=[p\mid T],\qquad N^*=p^{2\epsilon}N,\qquad Z^*=Z/p^\epsilon .
$$
The factors $N^*,Z^*$ are coprime, $T=N^*(Z^*)^2$, and the actual root requires **both** $N^*=a^e$ and $|Z^*|=z^{d_e}$ for integers $a,z>0$. Each prime $\ell\mid Z^*$ avoids $2pDfgC$ and satisfies $2p\mid\ell-(\frac{-FG}{\ell})$. Indeed $\alpha/\beta$ has order $2p$ on $V$ and $p$ on $U$ in a group of even order $\ell-(\frac{-FG}{\ell})$. Bilu–Hanrot–Voutier supplies such a divisor on each side for $p>30$. The two Lehmer pairs have coprime squared sums and products, and their quotients have a nonzero valuation above a prime of $C$. Thus $z>1$ on both sides. The integers $Z$ keep their signs throughout. [Power equivalence and primitive-divisor hypotheses](ComplementaryLehmerPowers.md#the-exact-power-test) · [Bilu–Hanrot–Voutier, Theorem 1.4](https://oskar-bordeaux.fr/handle/20.500.12278/166397)

The primes outside $2D$ of $p$-indivisible depth in $T$ are exactly the disjoint union of such primes of $N^*$ and $|Z^*|$. This follows from coprimality and oddness of $p$. In particular $p\ne e$ in the singleton case. There are two possibilities on each side.

* If $q_T\mid N^*$, every depth in $|Z^*|$ is divisible by $p d_e$. Thus $Z^*=h^p$ with $|h|=h_0^{d_e}$, $h_0>1$. More generally, whenever all the obstructions belong to $N^*$, the cofactor depths are multiples of $\operatorname{lcm}(p,d_e)$. The signed $p$th root then has absolute value a $d_e/\gcd(d_e,p)$th power, including the shared-label case with empty obstruction set.
* If $q_T\mid Z^*$, then $q_T\ne p$, $q_T\ge2p-1$ and $2p\mid q_T-(\frac{-FG}{q_T})$. Exactly $|Z^*|=q_T^{d_e j}w^{p d_e}$ with $j>0$, $p\nmid j$ and $\gcd(w,q_T)=1$. The exponent $d_e j$ is the full depth in the cofactor, and the original depth is twice that. Every depth of $N^*$ outside $2D$ is divisible by $p$. This includes all choices of the independent companion label, even when $q_T=e$.

On a side with $Z^*=h^p$, the whole term would carry $p$ exactly if $N^*$ did. A singleton on that prefactor prevents this change of designation.

At most one prefactor has a correction. If $p\mid N$, write $a_0=v_p(N)$. It is positive and even since $p\nmid D$, and $e\mid a_0+2$. The true depth is $a_0+2$, while the smaller sum has depth $a_0$. If $a_0\equiv0\pmod p$, the original $q_T=p$ disappears from the smaller obstruction set. If $a_0\equiv-2\pmod p$, the original $q_T\ne p$ and $p$ becomes a new obstruction in the smaller sum, regardless of where $q_T$ lies. Otherwise $q_T=p$ remains an obstruction. If $p\mid C$ there are no corrections and $p^2\mid C$. At 2 the cofactors are odd, so $v_2(LM)=v_2(XY)\ge3$. On the odd coefficient primes of $F,G$ the whole depth is in the prefactor, and primes of $J$ are on $C$.

## An order-prime divisor of the height base

Assume $p\nmid XY$ and **both signed cofactors are $p$th powers**, $V=h^p$, $U=j^p$. The preceding allocation gives this when both exceptional primes belong to the prefactors. The result here allows any number of prefactor obstructions, any actual $p>P_*(D)$ on the odd height, and no prescribed small $t$.

Let $k=(p-1)/2$. Subtraction with the two denominators retained gives
$$
 V-U=-2C S_k,\qquad S_k=\frac{\alpha^{2k}-\beta^{2k}}{\alpha^2-\beta^2}.
$$
In fact $S_0=0,S_1=1$, $S_{i+2}=2(L-M)S_{i+1}-C^2S_i$. Since $-M\equiv L\pmod C$, $S_k\equiv(4L)^{k-1}\pmod C$ is a unit. Thus $V\ne U$ and **$v_q(V-U)=v_q(C)$ at every $q\mid C$**, including $p$ if present. Both factors are units at these primes. Define
$$
 C_{\rm ord}=\frac{C}{p^{[p\mid C]}\gcd(C,|h-j|)}.
$$
This is exactly the product, **with full depths in $C$**, of the $q\mid C$ for which $h/j$ has order $p$ in $\mathbb F_q^\times$. Indeed $h^p\equiv j^p\pmod C$. For $q\mid h-j$, odd-prime lifting of the exponent gives $v_q(C)=v_q(h-j)+v_q(p)$. The divided difference is $p j^{p-1}\bmod q$, and expansion in $h-j$ gives $p j^{p-1}\bmod p^2$ when $q=p$. At $q=p\mid C$, Fermat forces $p\mid h-j$. At every remaining $q\mid C$ the ratio has exact order $p$. In particular these primes satisfy $q\equiv1\pmod{2p}$ and $q\nmid D$, so $C_{\rm ord}$ is a square.

The norm gives $Lh^{2p}+Mj^{2p}=C^p$, hence $|h|,|j|<\sqrt C$. Each has a prime divisor at least $2p-1$. These two primes are distinct by coprimality, so the larger is at least $2p+1$ and $\sqrt C>2p$. In the singleton setting both signed roots are also $d_e$th powers in absolute value, giving $\sqrt C>(2p-1)^{\max(d_r,d_s)}$. Since $0<|h-j|<2\sqrt C$,
$$
 \boxed{\displaystyle C_{\rm ord}>\frac{\sqrt C}{2p^{[p\mid C]}}>1.}
$$
Thus an actual prime on this designated height base has residue one modulo $p$. In the singleton branch both original companion witnesses then lie away from $p$, and the new base prime is distinct from the small $t<p$ already on $C$. If $p\nmid XY$ and $C$ has no such divisor, at least one summand must instead have an obstructing prime on its cofactor, in the split or inert congruence class specified above. A forbidden Frobenius condition at the base prime is a further requirement. The order and size argument itself needs only $p>30$, a principal oriented class, $p\nmid XY$, and the two cofactor powers. The conclusion that $C_{\rm ord}$ is a square uses $p>P(D)$. [Whole-base order test](BaseDivisorOrders.md) · [Formal algebra checks](../lean/DescendedLehmerObstructions.lean)

The correction changes the comparison. For a pure adjusted cofactor, $p^\epsilon h^p=Z\equiv(4L)^k\pmod C$ by the binomial expansions. In the unit group modulo $C$, passage to the quotient by $p$th powers and squaring gives $4p^{2\epsilon}N$ a $p$th power on the whole base, using $2k=p-1$, $L\equiv-M$ and that $-1$ is a $p$th power. When $p\mid C$ this entails $(4N)^{p-1}\equiv1\pmod{p^2}$. When both adjusted cofactors are pure and one is corrected, their equality modulo $C$ gives $p h^p\equiv j^p\pmod C$ with the corrected root named $h$. Thus $p$ itself is a $p$th power modulo $C$. Here $p\nmid C$, and if every $q\mid C$ misses $1\bmod p$, powering by $p$ is already bijective modulo every $q^{v_q(C)}$. More generally, put $b_T=v_{q_T}(|Z^*|)$ when $q_T$ is on the cofactor and $b_T=0$ otherwise. In $(\mathbb Z/C)^\times$ modulo $p$th powers the exact congruences give
$$
 [p]^{\epsilon_X}[q_X]^{b_X}=[p]^{\epsilon_Y}[q_Y]^{b_Y},
$$
where a zero-exponent factor is omitted, including $p$ if $p\mid C$. For example, with no correction and just one cofactor obstruction, that prime must itself be a $p$th power modulo the whole $C$, since its exponent $b_T$ is prime to $p$. Here a comparison between two short integer roots of the same unit would require another identity.

## The two obstructing depths at the characteristic

For any prime $\ell\mid Z^*$ define $\tau_p(\ell)=(\ell^2-1)/p\bmod p$, an integer residue because $\ell\equiv\pm1\pmod p$. Put
$$
 B_T=\sum_{\ell\mid Z^*}v_\ell(|Z^*|)\tau_p(\ell)\quad\text{in }\mathbb F_p .
$$
Since squares multiply, $(Z^*)^2\equiv1+p B_T\pmod {p^2}$. In the singleton case $B_T=0$ if the obstruction is on the prefactor, and $B_T=d_e j\,\tau_p(q_T)$ if it is on the cofactor. In the latter case $p\nmid d_e j$. Signs and additional primes at $p$-divisible depths drop out of this computation.

If $p\nmid C$, put $Q_p(C)=(C^{p-1}-1)/p\bmod p$. The original norm gives
$$
 C Q_p(C)=L B_X+M B_Y\quad\text{in }\mathbb F_p.
$$
Indeed $p^2\mid N$ on a corrected side as $p\nmid D$, so $p^{2\epsilon}N(Z^*)^2\equiv N(1+pB_T)\pmod {p^2}$ on both sides. In particular two pure adjusted cofactors force $C^{p-1}\equiv1\pmod{p^2}$.

There is a **common value on both sides** whenever $p\mid XYC$:
$$
 B_X=B_Y=
 \begin{cases}
 Q_p(C)& p\mid XY,\\
 Q_p(4L)& p\mid C.
 \end{cases}
$$
For $p\mid L$, the binomial expansions give $V/p\equiv U\equiv(-M)^{(p-1)/2}\pmod{p^2}$. In $V/p$ all intermediate coefficients are integral and all intermediate monomials contain $L$. The leading term $L^{(p-1)/2}/p$ also vanishes. For $p\mid M$ the same expansions give $U/p\equiv V\equiv L^{(p-1)/2}$. In each case the uncorrected prefactor is $C\bmod p^2$. Squaring gives the first row. For the second row there is no correction, $p^2\mid C$ and $U\equiv V\equiv(4L)^{(p-1)/2}\pmod C$.

Thus when $p\mid XYC$ and just one of the two singleton obstructions is on a cofactor, that prime satisfies
$$
 q_T\equiv\left(\frac{-FG}{q_T}\right)\pmod{2p^2},\qquad q_T\ge 2p^2-1 .
$$
Indeed the other cofactor has $B=0$, so $q_T^2\equiv1\pmod{p^2}$. Its sign is already determined modulo $p$, and $q_T$ is odd. This applies in particular when one original singleton **is $p$** and the other lies on its cofactor. With two cofactor obstructions the two full weighted residues must agree. Either both primes have the indicated lift of their sign modulo $2p^2$, or neither does. A nonzero common value forces both obstructions onto the cofactors. These conclusions do not bound the primes above. The sum formulas hold for arbitrary supports, with each nonzero contribution carrying its actual valuation. [Exact recurrence and residue checks](../scripts/verify_descended_lehmer_obstructions.py)

## The comparison on the smaller sum

Use the raw integers $L+M=Jc^2$, taking the even power input second and extracting the $p$th-power-free coefficients of **both** inputs. The minimal odd conductor away from $p$ is
$$
 J^2\prod_{\substack{\ell\mid LM,\ \ell>2,\ \ell\ne p\\p\nmid v_\ell(LM)}}\ell .
$$
The smaller curve admits weight two with trivial character at a level prime to $p$ supported on $2D$ exactly when all depths of $LM$ outside $2D$ are divisible by $p$. To see this, at odd input primes reduction is multiplicative with minimal discriminant depth once or twice the input depth. At $p$ the curve is semistable, and in the multiplicative case finite flatness is equivalent to $p\mid v_p(LM)$. At primes of $J$ the residual conductor exponent is two. These computations depend on the input integers and the squarefree target coefficient, allowing two nontrivial input coefficients. With $k_2=v_2(LM)=v_2(XY)$, the residual dyadic exponent is $5,3,3,0$ for $k_2=3,4,5,6$ respectively. For $k_2\ge7$ it is zero if $p\mid k_2-6$ and one otherwise. [Integral models, minimal discriminants and local tests](SquareTargetLevels.md#the-residual-conductor-and-the-weight) · [Bennett–Skinner, §2](https://doi.org/10.4153/CJM-2004-002-2)

For sufficiency, elliptic curves over $\mathbb Q$ are modular and $p>163$ gives absolute irreducibility by Mazur and complex conjugation. Apply Freitas–Siksek's Theorem 7 over $\mathbb Q$, with $1<p-1$, $\mathbb Q(\zeta_p)^+\not\subset\mathbb Q$, semistability at $p$ and $p$-divisible minimal discriminant depth there, including zero. This allows even two unit roots after extracting the $p$th powers from $L,M$. The lowered level divides $M_D$, and determinant and $p\nmid\varphi(M_D)$ give trivial character. Necessity uses residual inertia away from $p$ and finite flatness at $p$ for a weight-two target of level prime to $p$. [Freitas–Siksek, Theorem 7](https://arxiv.org/pdf/1307.3162#page=7) · [Weight and trivial character](SquareTargetLevels.md#the-residual-conductor-and-the-weight)

Without a correction the level test succeeds exactly when both singleton primes lie on the cofactors. With a correction it succeeds exactly when $p\mid a_0$ and every off-$p$ obstruction lies on a cofactor. In this last case the corrected side has $q_T=p$ and the other side has its obstruction on its cofactor. In particular if both singleton primes are on the cofactors but a correction occurs, $a_0\equiv-2\pmod p$ and the level prime to $p$ in weight two is obstructed.

The specified small $t\mid C$ is on the **square side**. At $t\mid J$ it is additive of conductor exponent two. At $t\nmid J$ it divides $c$, the reduction is good, and on a completed-square chart it has equation $y^2=x^3+\kappa x$ with $\kappa$ a unit. Its trace is zero for $t\equiv3\pmod4$. At a bounded smaller level and $p>K(D)$ the target must have exactly this good trace as an algebraic integer. Otherwise the nonzero trace-difference norm is divisible by $p$ and at most $(4\sqrt t)^{\dim S_2(\Gamma_0(M_D))}\le K(D)$ by the Hasse and Deligne bounds. At fixed $D,J,t$ one can therefore discard forms whose trace misses all traces of $y^2=x^3+\kappa x$ with $\kappa\in\mathbb F_t^\times$. Some fixed smaller curves pass, as below. If the bounded level test succeeds and an odd $v\le b$ divides $LM$ to $p$-divisible depth, it is removed at multiplicative reduction. The nonzero trace norm gives $p\le(1+b)^{2\dim S_2(\Gamma_0(M_D))}$, contrary to the large-$p$ hypothesis. The same holds at multiplicative 2 for $k_2\ge7$ with $p\mid k_2-6$. Every ordinary cofactor divisor is prime to $2JLM$, so the smaller curve has good reduction there. Removing $p$ by finite flatness gives no away-from-characteristic trace test at $p$. The existence of such another small multiplicative prime has yet to follow from the two integer roots. [Removed-prime inequality](SquareTargetLevels.md#a-bounded-label-from-a-removed-prime)

## A fixed smaller curve and the remaining powers

Take $L=8$, $M=19^5$, $C=2476107=3^2 J$, $J=29\cdot53\cdot179$ and $D=2\cdot19 J$. For all sufficiently large primes $p\equiv7\pmod{240}$ the norm gives a primitive positive $LV^2+MU^2=C^p$ with this fixed $D$ and with least reduced height label $p$ (the depth at 29 in $C$ is one). Both prefactors are genuine nonunit powers. On the smaller curve take the Bennett–Skinner case (iv) with odd input $M$, even input $L$, and signed square root $c=3\equiv J\pmod4$. Its model is $y^2=x^3+3Jx^2+2Jx$. Its conductor is $2^5 J^2\cdot19$. It has good trace zero at 3, additive reduction at 29 and retained multiplicative depth 5 at 19. Its discriminant is $64J^3M$. At 2, translating $y$ by $x$ puts the double tangent at $y=0$. Then $a_6=0$ and $b_8=-4J^2$ has depth two, the type III step of Tate’s algorithm, giving conductor exponent $6+1-2=5$. There is no removed multiplicative prime. Its own weight-two eigenform gives an exact comparison for every such $p$. Dirichlet supplies unbounded primes in this progression. [Tate’s algorithm, type III](https://wstein.org/Tables/antwerp/tate/tate.pdf)

For clarity about the missing hypotheses, the recursion from index $i$ to $i+2$ on $(V_i,U_i)$ has matrix with rows $(L-M,-2M),(2L,L-M)$, starting at $(1,1)$. Modulo 11 it has two distinct nonzero eigenvalues over $\mathbb F_{121}$, so its order divides 120. Modulo 13 its eigenvalues are 5 and 7, so its order divides 12. Therefore $p\equiv7\pmod{240}$ gives the same values as index 7. They yield $LV^2\equiv2\pmod{13}$, a noncube, and $MU^2\equiv7\pmod{11}$, a non-fifth power. Since the depths at 2 and 19 are respectively 3 and 5, neither original summand admits a reduced label. The example establishes the limitation of the smaller-level and trace comparison even with both powered prefactors and a genuine global height power. Singleton sets on the original terms are not asserted. [Exact replay](../scripts/verify_descended_lehmer_obstructions.py)

For a genuine equality without a correction, $L=a^r$ and $M=b^s$. A further integer power of exponent at least three on $C$ would give a strictly smaller primitive three-power equality at height $C$. Both units would give $C=2$ and one unit is excluded by Mihăilescu. With a correction the raw prefactor loses its assigned label because $e\mid a_0+2$ and $e\nmid a_0$. The known smaller sum then needs a replacement label there as well. [Least-height descent with unit cases](ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality)

The singleton question for $p$ at fixed $D$ remains open. An upper bound still needs a global obstruction to the two adjusted power identities on the same $(f,g)$, a bound on the relevant moving primes, or a nonzero comparison for every target at the smaller level. The order-prime divisor gives one necessary residue on the actual base in the uncorrected prefactor case. Its size can grow with $C$, and its Frobenius is a separate condition. Odd summands designated in place of the height, an even height base, and more than one obstructing prime per summand are outside the posed cutoff. The allocation, smaller-level criterion and the implication from two uncorrected $p$th-power cofactors hold with arbitrary supports.
