# Contact after clearing both cubic root phases

[Record](../research/results/phase.md#contact-after-clearing-both-cubic-root-phases) · [Replay](../scripts/verify_cubic_phase_contact.py) · [Ratio rank](BinomialDifferenceUnits.md#degree-and-recovery-under-a-missing-root) · [Earlier approximation test](SimultaneousBinomial.md)

## The actual orbit

Use any primitive nonunit signed sum $V^3-\varepsilon U^a=\delta Z^m$ with prime $m>3$, all placements and independent reduced label $a$. Put
$\alpha^3=\varepsilon U^a$ with $\alpha$ real irrational, $\zeta$ primitive cubic,
$K=\mathbb Q(\zeta,\alpha)$, $M=K(\mu_m)$, $w=V/\alpha$, $F_i=V-\zeta^i\alpha$.
Assume the extra missing-root condition $A=F_1/F_0\notin K^{\times m}$.
Write $B=F_2/F_0$, $x^m=A$, $z^m=B$ and
$$
 t=A-1=(1-\zeta)/(w-1),\qquad \lambda=1+\zeta,\qquad B=1+\lambda t.
$$

The classes of $A,B$ are independent modulo $m$th powers over $M$.
Indeed $K$ has group $S_3$ by the cubic and complex conjugation. Map the sum-zero plane over $\mathbb F_m$ to classes over $K$ by sending differences to factor ratios. Any invariant subspace containing a nonzero vector contains a coordinate difference by subtracting a transposition (a constant vector in the plane is zero), hence the whole plane. The kernel is proper by hypothesis. Passing to $M$ preserves independence by the norm since $[M:K]\mid m-1$. Consequently $M(x,z)/M$ has all $m^2$ phase pairs. Its group embeds into $\mu_m^2$ by the two multipliers, and any proper image would fix a nontrivial monomial modulo $m$, contradicting independence. This proof does not require the companion power. The [square control](InverseTraceLine.md#square-control) outside Beal illustrates the rank directly. At $211$, with $\zeta=14$, the logs of $(A^{30},B^{30})$ to base $58$ for $\alpha=21,83,107$ are $(6,0),(1,1),(0,6)$ modulo seven.

## The exact budget

Take one polynomial $f(X,Z)$ over $M$ of total degree at most $D$, fixed across phases. Reduce by
$Z^m=1+\lambda(X^m-1)$ to $Z$-degree below $m$ without increasing degree. Exclude the zero class. Form
$$
 R(T)=\prod_{\xi,\eta\in\mu_m} f(\xi X,\eta Z),\qquad
 X^m=1+T,\quad Z^m=1+\lambda T.
$$
The formal product before substitution is invariant under both rotations, hence a polynomial in $X^m,Z^m$. The curve is integral even over the algebraic closure by Eisenstein in $Z$ at any simple root of $1+\lambda(X^m-1)$ in $X$. Thus $R$ is nonzero and $R(t)$ is the actual relative norm. Let $r_{\xi,\eta}$ be the order of the indicated factor on the formal branches $X=(1+T)^{1/m}, Z=(1+\lambda T)^{1/m}$ with constant terms one. These are intersection orders since $T$ is a local parameter. Exactly
$$
 r_{1,1}\le r=\sum r_{\xi,\eta}=\operatorname{ord}_0 R
 \le n=\deg R\le mD.
$$
The last bound divides product degree $m^2D$ by $m$. It already allows cancellation at infinity. For instance $Z-\rho X$ with $\rho^m=\lambda$ in $\mu_6$ has constant nonzero product by grouping the $Z$ rotations. Equality $r=n$ holds exactly for a monomial product. The genuinely bivariate $Z-X$ gives $R=((\lambda-1)T)^m$ by the same grouping, attaining $r=n=mD$ with $D=1$. Its powers attain the bound in every degree.

For **uniform** contact at least $l$ on every phase the exact condition is divisibility by $(X^m-1)^l$ on the curve. Indeed the reduced class has a unique expansion
$$
 \sum_{0\le i,j<m} X^i Z^j f_{ij}(T),\qquad
 i+j+m\deg f_{ij}\le D
$$
for nonzero coefficients, by grouping powers of $X$ and substituting $X^m=1+T$. At zero the phase evaluation matrix of the basis is the invertible double Fourier matrix. Factoring out the least coefficient order therefore gives that same minimum phase order. The maximum minimum is $\lfloor D/m\rfloor$, attained by a power of $X^m-1$.

## Concentrating at one phase and specializing

For $D\ge m-1$ the reduced space has dimension $mD+1-g$, $g=(m-1)(m-2)/2$, by counting monomials. Killing the first dimension minus one Taylor coefficients at $(1,1)$ gives single contact at least $mD-g$. Thus even this one-phase upper slope $m$ is sharp for fixed $m$ as $D$ grows. In degree one the maximum is two. The unique tangent up to scaling is $Z-1-\lambda(X-1)$, whose quadratic coefficient in $X-1$ is $(m-1)\lambda(1-\lambda)/2$.

Nonvanishing at the candidate is a separate test. The actual orbit makes the $m^2$ monomials above a basis over $M$ after evaluation. Consequently $f(x,z)=0$ exactly when all $f_{ij}(t)=0$, equivalently when the class is divisible by $T-t$. This can happen already in degree $m$. Yet **every maximizer of single contact** survives specialization. Otherwise dividing the coefficients by $T-t$ saves $m$ degrees and preserves contact since $t\ne0$. Multiplying by $X-1$ then improves contact within budget. Hence the sharp slope persists for nonzero evaluations, without any assertion about small coefficient heights.

For any $m,D$ the exact maximum is the first index $j$ where jet rows zero through $j$ have full column rank in the reduced basis. The bound above guarantees termination by $mD$. The [replay](../scripts/verify_cubic_phase_contact.py) uses integer pairs in $\mathbb Z[\zeta]$, scaling row $j$ by $m^j j!$ and eliminating over its fraction field. For degrees one through seven the maxima are
$$
 m=5:\ (2,5,9,14,19,24,29),\qquad
 m=7:\ (2,5,9,14,20,27,34).
$$

## Height comparison for a single candidate

This tests the local approximation at large $|w|$ from the review note
[on one approximation](SingleBinomialApproximation.md). At such places $t$ is small. Both local roots near one can be selected in the full orbit. For example the binomial series converge at infinity for $|t|<1$, and at a finite place over $p$ for $|t|_v<|m|_v p^{-1/(p-1)}$ by the factorial bound. No uniform separation of phases at $m$ is needed. After clearing phases we can work directly with $R$, even at bad places.

Use absolute logarithmic heights and normalized local weights. Primitivity gives
$3h(w)=\log\max(V^3,U^a)$, within $\log2$ of $\log H$. We have
$$
 |h(t)-h(w)|\le\log4,\qquad
 |m h([1:x:z])-h(t)|\le\log2
$$
by translation and scaling, since $m h([1:x:z])=h([1:1+t:1+\lambda t])$ and $\lambda$ is a root of unity.
Thus the direct phase cost $m^2D h([1:x:z])$ has leading term $mD h(t)$.
Even after replacing that cost by the actual polynomial degree $n$ there is no strict saving from contact.

Indeed write $R=T^r Q$ with $Q(0)\ne0$. Assume $R(t)\ne0$. With the local coefficient norm given by the sum at infinity and maximum elsewhere,
$$
 \log |R(t)|_v\le \log\|R\|_v+n\log^+|t|_v-r\log^+|t|_v^{-1}.
$$
This credits **all** small places and all contacts. Both logarithmic sums equal $h(t)$, so the product formula gives precisely
$$
 0\le h_1(R)+(n-r)h(t),\qquad h_1(R)=\sum_v \lambda_v\log\|R\|_v\ge0
$$
where $\lambda_v$ denotes the local weight. In fact this is the ordinary coefficient estimate for $Q(t)$ since the removed factor has product one. Also $h_1(R)\le m^2 h_1(f)+mD\log2$ by multiplying and substituting the two linear forms. Equivalently $(w-1)^n R((1-\zeta)/(w-1))$ has **exact degree $n-r$** in $w$. Even perfect equality of the budgets leaves a constant. In the scale $h(w)=m h(y)+O(m(\log\operatorname{rad} U+\log3))$ of the review reduction the same cancellation persists.

This proves an obstruction specifically for contact and coefficient bounds after full phase clearing, also for any coefficient field preserving the full orbit. A coefficient field containing some of the roots may change the orbit. A conjugation-dependent choice of polynomial, additional smallness of $Q(t)$ or an independent arithmetic height estimate would require separate justification. No Beal case or single-candidate height range is excluded here.
