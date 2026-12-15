# Common factors on an integer tangent line

[Quantitative test](../research/results/lattices.md#common-factors-on-an-integer-tangent-line) · [Open height comparison](../research/results/lattices.md#normalization-after-a-transverse-tangent-step) · [Lean checks](../lean/TangentNormalization.lean)

## Inputs and the zero constant

Start with a hypothetical unrestricted least-height primitive positive equality
$X=A^r,Y=B^s,H=C^u=X+Y$, with independent reduced labels $e=(r,s,u)$, each 4 or an odd prime. **No minimality is used below.** Write $O=(A,B,C)$ and take a positive integer $P=(A',B',C')$ satisfying both
$$
 A'^r+B'^s=C'^u=h,\qquad G\cdot P=G\cdot O=K=(r-u)X+(s-u)Y.
$$
Here $G=(rA^{r-1},sB^{s-1},-uC^{u-1})$, $E=(LA/r,LB/s,LC/u)$, $L=\operatorname{lcm}(r,s,u)$. Divide $G,E$ by their positive contents $g,d_E$ to get $G_0,E_0$. Put $K_0=K/g$. Let $b=\gcd_i P_i$ and $D=\gcd_i P_i^{e_i}$. The first divisibility from the plane is **$b\mid K_0$**. It does not give $D\mid K$.

Use the [height and signature inputs](../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
$$
 H\ge2^{80},\quad N=\lfloor\log_2 H\rfloor,\quad
 m=\max e_i\le N,\quad \sigma=\sum 1/e_i\le71/105 .
$$
If $K=0$ and one summand label equals $u$, both do. Otherwise coprimality gives $X\mid s-u$ and $Y\mid r-u$, impossible since $H>2N$. With all labels equal to $m$, tangency gives $A^{m-1}A'+B^{m-1}B'=C^{m-1}C'$. This is equality in Hölder by the two power sums, so the positive pairs are proportional and the triples lie on the same radial line. There is no transverse case. This also treats coincident labels without requiring an all-equal counterexample.

## Exact index and base content

By the [tangent lattice](../proofs/TangentSpread.md#the-minimum) the signed index $n$ is defined by
$$
 E_0\times(P-O)=nG_0,\qquad
 \alpha-\beta=\frac{n\kappa H}{ABC},\quad
 \kappa=\frac{rsu d_E}{Lg}\in\mathbb Z_{>0},
$$
where $\alpha=r(A'-A)/A$, $\beta=s(B'-B)/B$. Transversality means $n\ne0$. Use $e(n)=r$ for $n>0$, $s$ for $n<0$. The [box comparison](../proofs/TangentBox.md#the-box-and-a-quantitative-margin) with the full index retained gives
$$
 \frac hH>(|n|\Theta)^{e(n)},\qquad
 \Theta=\kappa H^{1-\sigma}/N>2^{18}\kappa.
 \tag{1}
$$
Indeed, for $n>0$ the cleared spread satisfies
$n\kappa H=r(A'BC-ABC)-s(AB'C-ABC)<N H^\sigma\max(1,(h/H)^{1/r})$.
Exchange the summands for $n<0$. No derivative norm enters.

Choose integral $V,T$ with $E_0\times V=G_0$ and $T\cdot G_0=1$, possible by the lattice proof and Bézout. The columns $E_0,V,T$ have determinant one. Put
$$
 w=E_0\times O,\quad a=T\cdot w,\quad F(n)=w+nG_0,\quad B_n=\gcd(|K_0|,|a+n|).
$$
Every integral point of the affine plane at index $n$ has the unique form
$$
 P=tE_0+(a+n)V+K_0T,\qquad t\in\mathbb Z.                  \tag{2}
$$
The last coefficient is $G_0\cdot P$, the middle one is $T\cdot(E_0\times P)$. Conversely these two coefficients enforce both plane and index. Hence
$$
 \boxed{\operatorname{cont} F(n)=B_n,\qquad b=\gcd(|t|,B_n).}       \tag{3}
$$
Indeed $F(n)=(a+n)G_0+K_0(E_0\times T)$, and dotting with $T,-V$ recovers $a+n,K_0$. The second identity follows by unimodularity. Thus $w+nG_0\equiv0\bmod b$ selects **one** class $n\equiv-a\bmod b$ for $b\mid K_0$. The class is independent of the chosen dual vector. The congruence controls the maximal base content on the line, not the content of every point. For example, $\gcd(b,|n|)=\gcd(b,\operatorname{cont}w)$ since $G_0$ is primitive. If $b\mid\operatorname{cont}w$ and $e(n)=m$, a drop is impossible by (1) and $D\le b^m$.

## Local ceilings and surviving indices

Assume $K_0\ne0$. For $p^d\parallel D$ put $v_i=v_p(P_i)$. At least two values $e_i v_i$ equal $d$, since a unique minimum contradicts addition after dividing by $p^d$ and reducing modulo $p$. Consequently
$$
 \operatorname{lcm}(e_i,e_j)\mid d\ \text{for some pair},\qquad
 d\le m v_p(b)\le m v_p(B_n).
$$
The upper bound uses a coordinate attaining the **base** minimum. In particular $D\mid b^m$. The primes of $D$ and $b$ coincide.

For an integer $B>0$ define
$$
 U(B)=\prod_{p^v\parallel B}p^{\max_{i<j}\left\{l_{ij}\lfloor mv/l_{ij}\rfloor\right\}},
 \qquad l_{ij}=\operatorname{lcm}(e_i,e_j).
$$
For **retention of the original labels**, replace $U(B)$ by
$$
 U_L(B)=\prod_{p^v\parallel B}p^{L\lfloor mv/L\rfloor}.
$$
Indeed $D$ must then be an $L$th power, equivalently $D=J^L$ with $J^{L/m}\mid b$. Conversely division by such an $L$th power dividing all terms preserves the labels. Both ceilings are monotone under divisibility. Write $U_*$ for the applicable ceiling. A necessary screen for a strict drop is
$$
 (|n|\Theta)^{e(n)}<D\mid U_*(B_n)\mid U_*(|K_0|).              \tag{4}
$$
Thus only $0<|n|<U_*(|K_0|)^{1/e(n)}/\Theta$ need be considered. If $U_*(|K_0|)\le\Theta^{\min(r,s)}$, the corresponding drop is ruled out without any index search. Equivalently one can start with proposed $D$, put $b_D=\prod_{p^d\parallel D}p^{\lceil d/m\rceil}$ and keep only $b_D\mid K_0$, $n\equiv-a\bmod b_D$ in the strict size interval $|n|<D^{1/e(n)}/\Theta$. A zero residue requires a nonzero multiple of $b_D$. All comparisons can be cleared to integer powers.

**Distinct labels.** Sort them as $i<j<m$. A retained-label drop needs at least one prime of depth $ij$ or more on $K_0$, since $L/m=ij$. Even for arbitrary relabelling a prime of $D$ needs depth at least $\lceil ij/m\rceil$ on $B_n$. For squarefree $|K_0|$ this leaves no possible drop if $ij>m$. If $ij<m$, only $d$ a positive multiple of $ij$ below $m$ survives at each prime of $D$. The two smaller labels then attain $d$, both corresponding bases have depth at least two and the largest-label base has depth exactly one by $b\mid K_0$. The plane forces its primitive gradient entry to be a unit there, and the normalized largest-label term retains depth $m-d$. The case $ij=m$ cannot occur for distinct reduced labels.

**Repeated labels.** For labels $k,k,l$ with $l\ne k$, denote the corresponding original bases by $U_1,U_2,Z$. In any placement
$$
 |K_0|=|l-k|Z^l/g,\qquad \operatorname{cont}w=|l-k|Z/d_E.
$$
The first equality uses the original sum. The cross product has one zero entry and two entries of magnitudes $|l-k|ZU_i/d_E$ with coprime $U_i$. Here $g=\gcd(k,Z^{l-1})$, $d_E=\gcd(l,Z)$ by the [content computation](../proofs/TangentSpread.md#the-two-gcds). Thus $k\mid d$ is always required, but $l\mid d$ need not follow if only the repeated pair attains the minimum. Retention requires $kl\mid d$. In particular, cancellation of the large factor $Z^l$ cannot be inferred from the single factor $Z$ in the cross product.

## Exact remaining test at a fixed input

For each surviving $n,D$ choose, at each $p^d\parallel D$, the exact set $I_p$ of two or three indices attaining $d$. Require $e_i\mid d$ for $i\in I_p$. Put
$$
 h_{ip}=\begin{cases}d/e_i&i\in I_p,\\
 \lfloor d/e_i\rfloor+1&i\notin I_p,
 \end{cases}
 \qquad B_i=\prod_{p\mid D}p^{h_{ip}} .
$$
The stronger component tests from the cross product are
$$
 \gcd(E_{0,j}B_k,E_{0,k}B_j)\mid F_i(n)
 \quad ((i,j,k)\text{ cyclic}),\qquad
 \gcd_i(G_{0,i}B_i)\mid K_0 .
$$
They follow term by term. In particular, **before** choosing the sets $I_p$, one can strengthen (4) to
$$
 D\mid\gcd\left(U_*(B_n),\ \gcd_i |F_i(n)|^{\max(e_j,e_k)}\right).
$$
Indeed each of the two coordinates in that minor has depth at least $\lceil d/\max(e_j,e_k)\rceil$. At a unique largest label the corresponding minor uses only the second largest exponent in this bound.

To state exactly what escapes these bounds, write $W=(a+n)V+K_0T$. Test the single integer parameter $t$ in (2) by
$$
 B_i\mid t E_{0,i}+W_i,\qquad
 B_i\le t E_{0,i}+W_i\le\left\lfloor(D(H-1))^{1/e_i}\right\rfloor.
$$
For each $i\in I_p$ exclude divisibility by $p^{h_{ip}+1}$. The positive divisibilities reduce to linear congruences by dividing by $\gcd(B_i,E_{0,i})$ where soluble, then combining by generalized CRT. The intervals are bounded since $E_0$ is positive. Check that the full powered gcd is $D$ to exclude additional primes. These conditions describe precisely the integral points passing the plane, index, valuation and drop-size tests. Addition still requires
$$
 (t E_{0,1}+W_1)^r+(t E_{0,2}+W_2)^s-(t E_{0,3}+W_3)^u=0.
$$
This polynomial has degree $m$: for a unique largest label the leading term is nonzero, for two equal largest labels on the same side their coefficients add, and on opposite sides the equal-label Euler coordinates differ by coprimality of the nonunit bases. Three equal labels were handled separately. Thus at most $m$ integer roots need survive for each $n$, even across different $D$.

For an arbitrary change of labels, each normalized term $P_i^{e_i}/D>1$ must have gcd of its positive prime multiplicities at least three. A normalized unit cannot give a positive counterexample by the [unit reduction](../proofs/PrimitiveEqualityCount.md). This additional test is unnecessary for the bare inequality $D\le h/H$, which concerns even quotients that lose a power. Conversely an integer root satisfying the listed conditions gives a transverse endpoint with $h/D<H$, and the multiplicity test decides whether it gives three powers. No test assumes that division leaves the point tangent.

This finite reduction is per hypothetical input. A uniform proof that the remaining roots cannot occur, or an actual counterexample to the inequality, is missing. In particular the box theorem and these congruences do not by themselves settle normalization or nonlinear descent.
