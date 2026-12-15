# The largest discriminant among the three Frey quotients

[Record](../research/results/modular.md#largest-discriminant-of-the-three-frey-quotients) · [Curve checks](../scripts/verify_frey_quotients.gp) · [Constants](../scripts/verify_frey_quotient_bounds.py)

Start with a hypothetical least-height primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ with nonunit bases and independent reduced labels (4 or odd primes). Set $T=XYH$, $R=\operatorname{rad}(T)$, $n=v_2(T)\ge3$. We use the [recorded floor and exclusions](../proofs/FullConjecture.md#a-height-estimate-that-would-suffice), including $H\ge2^{80}$. The local calculation only requires coprime addition and $8\mid T$.

## Which kernel and which twist

Use exactly the [normalized curve](../proofs/FullLevelFreyCongruences.md#the-condition-at-a-retained-prime). Permute $X,Y,-H$ to $a,b,c$ with $b$ even and $a\equiv-1\pmod4$. The odd terms are opposite modulo four, so this is unique. Take
$$
 E:y^2=x(x-a)(x+b).
$$
The root set $0,a,-b$ is a translate of $0,X,H$ or its reflection, as its cyclic differences are $a,c,b$. Reflection effects the quadratic twist by $-1$ (substitute the negative abscissa and multiply the ordinate by a square root of $-1$). The original ordering $0,X,-Y$ translates to $0,Y,H$. One must compare orientations before identifying the curves. We perform no further twist. The [normalized dyadic table](../proofs/JointFreyComparisons.md#the-two-lowered-levels) gives
$$
 N=\rho R,\quad \rho=4,1/2,1\quad(n=3,4,>4),\qquad
 \Delta_E=\begin{cases}16T^2&n=3,\\T^2/256&n\ge4.\end{cases}
$$
Each quotient has this same conductor because a rational isogeny identifies the rational Tate modules equivariantly (at each place use an auxiliary prime different from the residue characteristic). In particular the reduction is good at 2 for $n=4$ and multiplicative for $n>4$ by the conductor exponents zero and one.

Translate the chosen kernel root to zero. Write $m,l$ for that root minus the other two, $P=m+l$, $B_0=ml$, $w=|m-l|$. The three choices are

| kernel abscissa | $m,l$ | $w$ |
|---|---|---|
| $0$ | $-a,b$ | $|c|$ |
| $a$ | $a,a+b$ | $|b|$ |
| $-b$ | $-b,-a-b$ | $|a|$ |

Here $|B_0|=T/w$. The sign of $B_0$ is negative precisely for the middle root, equivalently $w=H$. The translated curve is $y^2=x(x^2+Px+B_0)$. Its degree-two map
$(x,y)\mapsto(x+P+B_0/x,y(1-B_0/x^2))$
lands by substitution on
$$
 E_w:y^2=x^3-2Px^2+w^2x.
$$
The first coordinate has double poles only at the origin of the group and the selected two-torsion point, verifying the degree and kernel. The formula commutes with reflection, which negates $P$ while fixing $B_0$. The model has
$\Delta=256B_0 w^4$ and $c_4=16(w^2+16B_0)$. At odd primes dividing the discriminant exactly one of $w,B_0$ is divisible, so $c_4$ is a unit and the model minimal.

| $n$ | $v_2(N)$ | minimal $v_2(\Delta_w)$ for odd $w$ | for even $w$ |
|---|---:|---:|---:|
| 3 | 3 | 11 | 8 |
| 4 | 0 | 0 | 0 |
| $>4$ | 1 | $n-4$ | $4(n-4)$ |

For odd $w$ the raw valuations of $\Delta,c_4$ are $8+n,4$. At $n=3$ the first valuation is below 12. For $n=4$ good reduction requires removing 12, and for $n>4$ multiplicative reduction requires a unit minimal $c_4$, again removing 12. For even $w$ we have $P=2a+b$, and raw valuations $8+4n,8$. At $n=3$ substitute $x=4x',y=8y'$ to get integral coefficients $-P/2,w^2/16$ and discriminant valuation 8, already minimal. At $n\ge4$ substitute $x=16x',y=64y'+32x'$ to get coefficients $a_1=1,a_2=-(P+2)/8,a_4=w^2/256$ and others zero. Integrality uses the chosen $a\bmod4$. The new $c_4$ is odd.

## Exact simultaneous comparison

Set $L=\max\{w\in\{X,Y,H\}:w\text{ odd}\}$ and $b_n=256$ at $n=3$, $1/16$ otherwise. The table gives signed **minimal** discriminants
$$
 \Delta_w=\operatorname{sgn}(B_0)b_n T
 \begin{cases}w^3&w\text{ odd},\\(w/16)^3&w\text{ even}.\end{cases}
$$
Consequently $\prod_w|\Delta_w|=\Delta_E^3$. The maximum $D=b_n T L^3$ comes from an odd gap since $L\ge H/2$. It improves on $\Delta_E$ by exactly $16L^3/T$. This gain can be large for unequal summands. All three upper tests with the same right side are equivalent to just the maximum test.

Reorder the summands and labels so $X<Y$, and put $x=X/H$, $y=1-x$, $z=L/H$ (1 for odd $H$, otherwise $y$). Write $F=ABC/R\ge1$, $\sigma=1/r+1/s+1/u$. For every $k>0$ the optimized comparison before any estimates is
$$
 \frac D{N^k}=b_n\rho^{-k} F^k z^3 H^{6-k\sigma}x^{1-k/r}y^{1-k/s}. \tag{1}
$$
Thus the exact addition and the loss on replacing the three bases by their radical are both visible. A large $r$ makes it unsafe to replace $x$ by a positive constant.

## Uniform slopes and the height floor

Let $q_0=1000000009$ and $K=17q_0/(2(q_0+1))$. The [established partition](../proofs/ReciprocalRadical.md#the-partition) gives $\sigma\le71/105$ and two cubes require a prime $q\ge q_0$. We get
$$
 \boxed{D> N^K/4,\qquad D>2^{220/3}N^7.} \tag{2}
$$
These are simultaneous lower bounds for a hypothetical input. The constants are sufficient, with no claim of attainment.

For $k=K$ or 7 put $P_k=H^{6-k\sigma}x^{1-k/r}$. In (1), $b_n\rho^{-k}$ is respectively $2^{8-2k},2^{k-4},2^{-4}$ across the branches. Always $z^3 y^{1-k/s}\ge y^4>2^{-4}$. For $r\le7$ or $x\ge1/16$, $P_k\ge H^{6-k(71/105)}/16$. Even with the worst branch these bounds give (2) at $H\ge2^{80}$.

Otherwise $r\ge11$, $x<1/16$. Keep
$$
 P_k=H^{5-k(1/s+1/u)}A^{r-k}.
$$
If $s=u=3$, the [signed two-cube factorization](../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes) gives $C-B\ge3^{r-1}$, so $X=(C-B)(C^2+CB+B^2)>3^{r-1}H^{2/3}$. Hence
$$
 P_k>3^{(r-1)(1-k/r)} H^{17/3-(2k/3)(1+1/r)}.
$$
The height exponent is nonnegative at $K$ and larger at 7. The first factor already exceeds $2^{100}$. This is where the cube gap improves the crude slope $15/2$ obtained by using only $X\ge1$. The endpoint $K$ is the minimum of the zero-exponent thresholds of these height powers over the recorded labels. Indeed the other branches have thresholds at least $630/71$ or $60/7$. This optimizes that exponent comparison only.

For the remaining labels $1/s+1/u\le7/12$. If $s\ge11$ use $1/3+1/11$ instead, enough even with the worst dyadic and $y^4$ losses. Otherwise $s\le7$ so $y^{1-k/s}\ge1$. When $X$ is even we have $n\ge11,z=1,A\ge2$. This gives
$$
 D/N^k\ge 2^{-4} H^{5-7k/12}2^{11-k}.
$$
At 7 the right side is at least $2^{220/3}$, with strictness from $y^{1-7/s}>1$ unless $s=7$, in which case the reciprocal pair bound is strict. When $X$ is odd use $A\ge3$ and $z>15/16$. At 7 the constant $2^{-6}(15/16)^3 3^4$ exceeds 1. At $K<17/2$ it suffices that
$2^{-9}(15/16)^3 2^{80/24}3^{5/2}>1/4$.
The [exact arithmetic check](../scripts/verify_frey_quotient_bounds.py) clears these fractional powers.

## What an upper bound would have to do

An independent $D\le cN^k$ for all these inputs with $0<k<K$ would imply $N<(4c)^{1/(K-k)}$, leaving a finite conductor range to discharge (for example via effective radical bounds for the sum). At $k=7$, even $c=2^{73}$ would contradict the recorded floor by (2). A conjectural Szpiro bound with exponent $6+\epsilon<K$ has the slope but supplies no verified constant here. The [recorded conditional cutoff](../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) $H^6\le2^{96}R^7$ already contradicts $H\ge2^{80}$ since $80\cdot19>1440$. One cannot transfer its constant unchanged to $D/N^7$. Indeed $D=b_nH^6xy z^3$ and $N=\rho R$. Using only $xy\le1/4$ in that hypothetical bound gives coefficients $2^{88},2^{97},2^{90}$ in branch order. The lost factor $x$ in the reverse direction explains the need for the gap analysis.

[Pastén, (1.1) and Corollary 1.3](https://arxiv.org/html/2609.17390v1#S1) give effective $\log D\ll N$ since the quotients are semistable outside 2. Even the admissible factorization in Theorem 1.1 has $M\phi(D_{\rm level})\ge\phi(N)$, too large compared with the next estimate. Directly $H^5/32\le D\le64H^6$ since $XY\le H^2/4$ (for the lower bound use $X\ge8,Y>H/2,L\ge H/2$). Thus the [Stewart–Yu estimate already used for this sum](../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) yields $\log D\ll N^{1/3}(\log N)^3$ and translating back only recovers its order. The [exact-level congruence test](../proofs/FullLevelFreyCongruences.md) supplies no bound on the total indices. The [modular-degree divisor](../proofs/ModularDegree.md#all-prime-labels-in-the-classical-modular-degree) has the same odd valuations up to factors of two on every quotient, so the prime-to-six part is unchanged. The optimal degree belongs to the common isogeny class. It gives no additional independent product by multiplying three copies.

None of these unconditional comparisons eliminates a further signature or height range. The missing input is independent control at the polynomial scale in (2). Park this comparison. No Lean formalization is claimed.

Run `gp -q -f scripts/verify_frey_quotients.gp` on PARI/GP 2.15.4 and `python3 -B scripts/verify_frey_quotient_bounds.py`. The former checks all ordered primitive sums through 256 with $8\mid T$, allowing units and arbitrary multiplicities as local controls. It computes each actual kernel isogeny and minimal discriminant and conductor independently. The latter checks the numerical margins and calls the established partition replay.
