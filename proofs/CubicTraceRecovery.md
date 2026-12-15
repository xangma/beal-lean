# Recovering a cubic candidate from nine orbits

[Record](../research/results/phase.md#recovering-a-cubic-candidate-from-nine-orbits) · [Signed vectors](CubicOrbitArithmetic.md) · [Compensation controls](CubicRayCompensation.md) · [Replay](../scripts/verify_cubic_trace_recovery.py)

## Decision

Keep the [surviving inputs](CubicSplitMass.md#bounds). Thus $P=8388607$, $\theta^3=P$, $F=\mathbb Q(\theta)$, $a=1+69j$, $h=-\varepsilon P^j$ with $j\ge1$, $R=V-h^{23}$, $H=\log V$, $M=V^{1/23}$. The primitive equation gives $Z^{23}=V^3+P h^{69}$. We use the review's size gap $V^3>P^{2.01a}$ and cubic representation
$$
 g_i c_i^{23}=V+h^{23}\theta_i,\quad g_i=1+\theta_i,\quad 2N(c)=Z.
$$
Here the indices give the three embeddings of $F$, starting with the real one. In particular $H>700$, $M>10^{12}$, $|h|<M^{1/2}$, and $M/2<|c_i|<M$.

**Any nine fixed good orbits without inverse pairs determine at most one candidate for $H\ge8\cdot10^{17}$**, given only their primes and signed vectors with the [same residue generators](CubicOrbitArithmetic.md#what-the-primes-must-satisfy-together). Neither $j$, sign, phase, height nor any other primes need be supplied. The earlier uniqueness test kept 57 good orbits and the nongood data. The key extra test at every size is a separated set of 23 intervals for one rational coefficient ratio, followed by forced integer rounding. It uses the full equation at infinity.

## What the reciprocal identity supplies

Let $\xi$ be primitive of order 23. Suppose only that a nonzero rational polynomial $D=\sum_{l=0}^3 d_l T^l$ gives $\alpha=D(\xi)/D(\xi^{-1})$ and that $\eta=\max_b|\alpha^{(b)}-1|<1$ over all complex embeddings. Then
$$
 (2-\eta^2)\sum_{l=1}^3 d_l^2\le\eta^2 d_0^2 .
$$
Indeed sum $|D(\xi^b)-D(\xi^{-b})|^2\le\eta^2|D(\xi^{-b})|^2$ over all 23 indices including zero. The six nonconstant frequencies are distinct, so orthogonality gives the result. Conversely if $\sum_{l>0}|d_l|\le u|d_0|$ with $u<1$, the triangle inequality gives $\eta\le2u/(1-u)$.

At a prime $q\equiv1\bmod23$ with three distinct positive signed entries of depth $e$, clear denominators primitively. Each positive valuation of $\alpha$ forces $D$ to vanish modulo $q^e$ at the indicated lifted root of unity since the denominator is integral. The three roots have unit pair differences, so $D$ has unit leading coefficient there (otherwise all coefficients vanish modulo $q$). The monic cubic is fixed modulo $q^e$ by interpolation. This already discards any profile whose proposed cubic gives different coefficients.

For a genuine candidate take $C=2c$ integral and
$$
 T=\operatorname{Tr}(C),\qquad E=\sum_{i<l} C_i C_l,\qquad W=N(C)=4Z.
$$
The monic polynomial recovered from $D(Y)=N(c-hY)$ is
$$
 Y^3-\frac{T}{2h}Y^2+\frac{E}{4h^2}Y-\frac{W}{8h^3}.
$$
Here $T,E,W$ are integers and $T$ is a unit at 47 since all three conjugates have the same nonzero reduction there. These are additional arithmetic properties.

## Two coefficients force the third

Consider the 23 limiting triples $y=(y_0,y_1,\bar y_1)$ where $y_0=g_0^{-1/23}>0$ and $y_1^{23}=1/g_1$. Put
$$
 s=\sum_i y_i,\qquad b=\sum_{i<l} y_i y_l,\qquad \kappa=b/s^2 .
$$
Their products are $1/2$ by $N(g)=2^{23}$. Uniformly $|s|>1/2500$, $|\kappa|<8$, and the 23 values of $\kappa$ have pairwise distances greater than $1/1000$.

Here are reproducible certification details. The [rational replay](../scripts/verify_cubic_trace_recovery.py) uses floating point only to propose rational centers $z$ of modulus below one. It encloses $\theta$ and $\sqrt3$ to $10^{-20}$ by integer roots, and verifies $|g_i z^{23}-1|<10^{-11}$ by rational arithmetic. Multiplying $z$ by $(g_i z^{23})^{-1/23}$ on the near-one branch changes it by less than $10^{-11}$ by the log series. The complex centers are separated by more than $1/10$, so all roots occur. At the centers $|s|>1/2000$, $|\kappa|<7$ and the distances exceed $0.0027$. The changes in $s,b$ are bounded by $3\cdot10^{-11},8\cdot10^{-11}$ respectively, since all moduli are below one. The error in $\kappa$ is at most $8\cdot10^{-11}2500^2+7\cdot3\cdot3\cdot10^{-11}2500<0.0006$ by comparing the two squared denominators. This proves the stated margins.

Now the **original** equality ensures that for one triple,
$$
 C_i/(2M)=y_i(1+h^{23}\theta_i/V)^{1/23},
 \qquad |C_i/(2M)-y_i|\le\Delta=204M^{-23/2}.
$$
Use the near-one branch, absorbing phases into $y_i$. This follows from $|h|^{23}<\sqrt V$ and the log series. Thus $T/(2M)$ differs from $s$ by at most $3\Delta$, and $E/(2M)^2$, $W/(2M)^3$ differ from $b,1/2$ by at most $6\Delta,3\Delta$ respectively. In particular
$$
 \boxed{\left|E/T^2-\kappa\right|<10^{-4},\qquad
 W=\operatorname{nearest\ integer}\left(T^3/(2s^3)\right).}
$$
Indeed the same squared denominator estimate applies with $|T/(2M)|>1/3000$. For rounding, $|T/(2Ms)-1|\le7500\Delta$, so the absolute error is at most $8M^3(3+15000)\Delta<1/2$. The first test selects a unique triple, and the sign of $T$ must be that of $s$. Neither follows from a small $\eta$ alone.

## How much data suffices

For two surviving candidates let $M_*$ denote the larger $M$. Suppose they agree on three-positive-entry vectors at a common collection of primes, with product $Q$ including the full depths. If $Q>24 M_*^2$, they coincide. Indeed interpolation gives
$$
 Q\mid Th'-T'h,\qquad Q\mid E(h')^2-E'h^2.
$$
Since $|T|<6M$, the first integer has modulus below $12 M_*^{3/2}$, so $T/h=T'/h'$. Taking 47-adic valuations gives $j=j'$. Thus $h'=\pm h$ and $Q\mid E-E'$ since $Q$ is prime to $P$. Now $|E|<12M^2$ gives $E=E'$. The two rational ratios $E/T^2$ agree. The separated triples force the same sign of $T$, hence the same $T,h$. Rounding gives the same $W$, and the primitive equation gives $V$ uniquely.

The [orbit estimate](CubicSplitMass.md#accounting-for-every-type-of-reduction) with $r=1000$ applied to any nine of the 60 good orbits without inverse pairs gives
$$
 \log Q\ge (9\cdot132/12167-0.004)\max(H,H')>\log24+2\log M_*
$$
for equal retained data above the stated threshold. This proves the decision. In particular two distinct such candidates must differ on at least 52 of those 60 orbits.

## Limitation of reconstruction and proximity alone

For fixed $j$ and either sign take unbounded positive even integers $n\equiv1\bmod P$, $n\equiv0\bmod(P^2-1)$ by CRT. Set
$$
 c=n+\theta,\quad V=(n+P)^{23},\quad Z=2(n^3+P),\quad D(Y)=N(c-hY).
$$
These give exact rational cubic reconstruction with roots outside the unit circle for large $n$, the correct norm and integral lattice, $M/2<|c_i|<M$, and $\eta\le20|h|/M$ by telescoping the three factors. The integers $V,P,Z$ are pairwise coprime since a common divisor of $n+P$ and $n^3+P$ divides $P(1-P^2)$ and $n+P$ is prime to that number. The [eleven logarithmic depths](CubicRayCompensation.md#eleven-depths-from-the-cubic) hold with common reduction one at each factor of $P$ and $V\equiv1\bmod P$.

These controls fail the new coefficient test directly. Here $T=6n$ and $E=12n^2$, so $E/T^2=1/3$. The replay certifies that every center ratio is more than $0.0009$ from $1/3$, leaving more than $0.0003$ after certification error. Also $Z^{23}/V^3\to2^{23}$, incompatible with the required limit one. These controls make no assertion about the full signed support in $R$, higher prescribed local quotients, or the orbit masses. They complement the earlier compensation controls, which failed reconstruction. The remaining gap is existence or exclusion of even one compatible profile satisfying all the requirements simultaneously.
