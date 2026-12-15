# Positive integer endpoints in the affine tangent plane

[Research record](../research/results/lattices.md#positive-integer-endpoints-in-the-affine-tangent-plane) · [Exact tangent spread](../proofs/TangentSpread.md#the-minimum) · [Lean checks](../lean/TangentBox.lean)

## The box and a quantitative margin

Start with a hypothetical least-height primitive positive $X=A^r$, $Y=B^s$, $H=C^u=X+Y$ over all signatures. The labels are independently 4 or odd primes. The bases are pairwise coprime and nonunit by the [unit reduction](../proofs/PrimitiveEqualityCount.md). The geometric bound below holds at any such point, without minimality.

Let $G=(rA^{r-1},sB^{s-1},-uC^{u-1})$, $L=\operatorname{lcm}(r,s,u)$ and $E=(LA/r,LB/s,LC/u)$. Write $d,g$ for the positive coordinate gcds of $E,G$ and $\kappa=rsu d/(Lg)$. For a positive integer endpoint $(A',B',C')$ put $v=(A'-A,B'-B,C'-C)$ and
$$
 h=\max(A'^r,B'^s,C'^u),\qquad
 \alpha=r(A'-A)/A,\quad\beta=s(B'-B)/B,\quad\gamma=u(C'-C)/C.
$$

**Theorem.** If $G\cdot v=0$ and $v\notin\mathbb Q E$, then $h>2^{54}H$. In particular the entire positive box $h\le H$ contains no transverse integer endpoint. The endpoint need not satisfy a power sum for this assertion.

**Proof.** The [established height and signature bounds](../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) give
$$
 H\ge 2^{80},\quad n=\lfloor\log_2 H\rfloor\ge80,\quad
 \sigma=1/r+1/s+1/u\le71/105.
$$
Here we use the reciprocal-sum estimate behind the radical bound. A bound on the radical alone would not control $ABC$ for nonsquarefree bases. Each label is at most $n$ since each base is at least two.

Tangency makes $\gamma$ the weighted mean of $\alpha,\beta$ with positive weights $X/H,Y/H$. By the [integer tangent lattice](../proofs/TangentSpread.md#the-two-gcds), $|\alpha-\beta|\ge\kappa H/(ABC)$ for a transverse displacement, with $\kappa$ a positive integer including repeated labels and 4. Exchange the summands if necessary so that $\alpha>\beta$. Put
$$
 T=H^\sigma,\qquad Z=ABC,\qquad U=A'BC,\qquad V=AB'C,\qquad
 b=\max(1,(h/H)^{1/r}).
$$
Then $0<Z\le T$, $U\le bT$ and $V>0$. Clearing the original bases gives
$$
 \kappa H\le r(U-Z)-s(V-Z)
 <r(bT-Z)+sZ\le n bT.
$$
The strict inequality uses $sV>0$. In particular this upper bound needs only the endpoint coordinate with the larger relative change.

For every integer $n\ge80$,
$$
 (2^{18}n)^{16}<2^{5n}.
$$
At 80 this follows from $80<2^7$. The induction step uses $((n+1)/n)^{16}\le(81/80)^{16}<2^5$. Since $5/16<34/105$, we obtain
$$
 b>\frac{\kappa H^{1-\sigma}}n>2^{18}\kappa,
 \qquad
 \boxed{\frac hH>\left(\frac{\kappa H^{1-\sigma}}n\right)^r>2^{54}.}
$$
Here $r$ is the label on the summand with larger relative change. In the original ordering the exponent is $s$ if $\beta>\alpha$. The comparison covers every placement, with no balance hypothesis.

## Derivative steps and the radial line

For the [integer prime assignments](../proofs/PowerWronskian.md), let
$$
 d_\psi N=\sum_{p\mid N}(N/p)v_p(N)\psi_p.
$$
Each base derivative is integral even for repeated prime factors. The identity $d_\psi(A^r)=rA^{r-1}d_\psi A$ and its companions follow directly by valuations. Thus additivity on the given sum puts $w=(d_\psi A,d_\psi B,d_\psi C)$ in the tangent kernel. For $v=t w$,
$$
 \alpha-\beta=-tW/(XY),\qquad W=X d_\psi Y-Y d_\psi X.
$$
Every nonzero rational step with integral endpoint has integral displacement. The lattice bound applies to **that displacement**, even if the step divides out a common factor of $w$. A nonzero Wronskian therefore forces a transverse step for every $t\ne0$. Zero step gives the input. Neither optimality among $W\ne0$ derivatives nor the [open estimate for $M/M_*$](../research/results/polynomials.md#uniform-integer-derivative-ratio) is needed. The [product estimate](../proofs/PowerWronskian.md#the-full-lattice-and-its-zero-wronskian-sublattice) and [first-layer lift tests](../proofs/CubeWronskian.md) concern how costly such a direction is to produce.

For $W=0$, additivity makes all three relative derivatives equal. The zero vector is possible. More generally every radial integral displacement is $kE/d$, $k\in\mathbb Z$. Its common relative change is $t_0=kL/d$, an integer since $d$ divides $LA,LB,LC$ and the original bases are coprime. The positive box intersection is exactly
$$
 -\min(r,s,u)<t_0\le0,\qquad
 (A',B',C')=\big(A(1+t_0/r),B(1+t_0/s),C(1+t_0/u)\big)
$$
with $t_0$ in $(L/d)\mathbb Z$. Positive $t_0$ increases every term. These radial steps lie outside the $W\ne0$ problem.

Tangency alone does not give addition back. For a nonzero radial step with positive endpoint, put $f_e=(1+t_0/e)^e$. Addition holds exactly if $X f_r+Y f_s=H f_u$. The values strictly increase with the integer $e$ on the positive domain, by strict AM–GM on $e$ copies of $1+t_0/e$ and one copy of 1. Thus for mixed labels $u$ must lie strictly between $r$ and $s$. With all labels equal the scaling preserves the ratios. For mixed labels and odd $t_0$ at least two labels must be odd if the strict ordering holds. Their integral endpoint bases are even, so addition would preclude primitivity. For any negative radial step, a smaller **primitive** equality is excluded at a least input by minimality itself. This last observation is not an independent obstruction to the existence of a least point.

## Normalizing a larger endpoint

Suppose a positive integral endpoint also satisfies $A'^r+B'^s=C'^u=h$. Put $D=\gcd(A'^r,B'^s,C'^u)$. For the normalized sum to have height below $H$ the exact size test is
$$
 D>h/H\quad\Longleftrightarrow\quad D\ge\lfloor h/H\rfloor+1.
$$
For a transverse step this requires $D>(\kappa H^{1-\sigma}/n)^r>2^{54}$ in the ordering above. The raw threshold $D>h/H$ applies also to a larger radial endpoint, without the transverse lower bound.

* To keep the **original labels**, $D$ must be an $L$th power, and this suffices for integrality of all three new roots. Indeed at each prime the subtracted valuation must be divisible by each label. Thus $D\ge (\lfloor(h/H)^{1/L}\rfloor+1)^L$ for a height drop with those labels.
* To allow **new independent labels**, for each raw term $N'$ take the gcd of the positive differences $v_p(N')-v_p(D)$ over its primes. For a nonunit output this gcd must be at least three, and that suffices by unique factorization. A zero support gives 1, which is a power at any label but cannot occur in a positive counterexample by the same unit reduction.

Dividing by the full term gcd makes the sum primitive. When the labels survive, the new roots are scaled by $D^{-1/r},D^{-1/s},D^{-1/u}$ respectively. Their displacement from the original point must be tested afresh for tangency. Even a common scalar rescaling need not preserve an affine plane. If the normalized triple were a smaller primitive counterexample it would contradict minimality, but the box estimate alone gives no exclusion for this mechanism or for nonlinear steps. It supplies no Beal contradiction.
