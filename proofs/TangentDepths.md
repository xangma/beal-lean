# Prime depths of the tangent constant

[Depth results](../research/results/lattices.md#prime-depths-of-the-tangent-constant) · [Open distinct-label test](../research/results/lattices.md#distinct-label-tangent-ceiling)

## The comparison

Take a hypothetical least-height primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ with independently reduced labels (4 or odd primes). We use no minimality. Write $N=\lfloor\log_2 H\rfloor$, $m=\max(r,s,u)\le N$, $L=\operatorname{lcm}(r,s,u)$, $\sigma=1/r+1/s+1/u$. With the [gradient and Euler contents](../proofs/TangentSpread.md#the-two-gcds) $g,d_E$ put
$$
 K_0=((r-u)X+(s-u)Y)/g,\qquad
 \Theta=\frac{rsu d_E}{LgN}H^{1-\sigma}>1.
$$
The [zero case](../proofs/TangentNormalization.md#inputs-and-the-zero-constant) leaves only equal labels and no transverse endpoint. Otherwise, for a positive transverse integer tangent endpoint satisfying powered addition at height $h$ with whole-term gcd $D$, a drop $h/D<H$ requires
$$
 \Theta^{\min(r,s)}\le (|n|\Theta)^{e(n)}<D\mid U_*(|K_0|).
$$
Here $n$ is the signed tangent index, $e(n)=r$ for positive index and $s$ for negative. Recall the [ceiling proof](../proofs/TangentNormalization.md#local-ceilings-and-surviving-indices) using the [box bound](../proofs/TangentBox.md#the-box-and-a-quantitative-margin). At depth $v=v_p(K_0)$, the exponent in $U_L$ is $L\lfloor mv/L\rfloor$ for original label retention. For arbitrary relabelling use $U$ with exponent $\max_l l\lfloor mv/l\rfloor$ over the three pairwise lcms $l$. This also covers quotients losing powers. Relabelling into nonunit powers requires each quotient term to exceed one and have gcd of positive prime multiplicities at least three. Always $U_L\mid U$.

## Two equal labels force a large ceiling

Let the repeated label be $k$, its bases $P,Q$, and the singleton label $l\ne k$ with base $Z$. **In every placement**
$$
 U(|K_0|)\ge U_L(|K_0|)>\Theta^k\ge\Theta^{\min(r,s)}.
$$
Thus even the stricter ceiling cannot certify exclusion here. Indeed
$$
 |K_0|=|l-k|Z^l/g,\quad g=\gcd(k,Z^{l-1}),\quad d_E=\gcd(l,Z),\quad
 \Theta=\frac{k d_E}{gN}H^{1-2/k-1/l}.
$$
This gives each depth exactly as $v_p(l-k)+l v_p(Z)-v_p(g)$, including overlaps. Only difference primes occur off $Z$.

Set $q=1$ if $g=1$, otherwise let $q$ be the unique prime under $k$. Then $g=k$ in the latter case, including $k=4$ since $l-1\ge2$. We have $(Z/q)^l\mid |K_0|$ since $g\mid q^l$. As $L=kl$ and $m\ge k$, this gives $(Z/q)^{kl}\mid U_L$. Also $Z^l\ge H^{1-1/k}$, immediate for the total and otherwise from the difference of two consecutive or more widely separated $k$th powers with larger power $H$. It suffices to prove
$$
 H^{1/k}H^{1/l}>q^l d_E/g,
$$
since then $(Z/q)^l>\Theta$ by $k\le N$.

* For $q=1$ use $H^{1/l}\ge Z\ge d_E$.
* For odd $q=k$, $k\mid Z$ and $Z^l=P^k\pm Q^k$ after ordering. Fermat gives $k\mid P\pm Q$. The binomial expansion about $\mp Q$ gives $v_k(P^k\pm Q^k)=1+v_k(P\pm Q)$ since $Q$ is a unit and every higher term has strictly larger depth. Hence $2H^{1/k}\ge |P\pm Q|\ge k^{l-1}$ and $H^{1/l}\ge Z\ge k d_E$, proving the inequality.
* For $k=4,q=2$, the odd fourth powers cannot sum to $Z^l$ modulo 4. In the difference the factor $P^2+Q^2$ has depth one and one of $P\pm Q$ has depth one. The other has depth at least $l-2$, so $2H^{1/4}>2^{l-2}$ by distinctness. Now $H^{1/l}\ge Z\ge2d_E$ suffices.

## Distinct labels and exceptional support

Now $g=1$. Sort the labels as $i<j<m$. The first positive depths needed are $ij$ for $U_L$ and $\lceil ij/m\rceil$ for $U$. More precisely $U_L=J^{ijm}$ where $J=\prod_p p^{\lfloor v_p(K_0)/(ij)\rfloor}$. Retention requires $J>\Theta^{\min(r,s)/(ijm)}$. For either ceiling with exponent function $f(v)$ above, the exact test for escaping the comparison is
$$
 \sum_{p\mid K_0} f(v_p(K_0))\log p>\min(r,s)\log\Theta .
$$
The trivial $|K_0|\le(m-i)H$ controls the total depths but bounding $U_*\le ((m-i)H)^m$ is too weak since $\Theta<H$ by $d_E\mid ABC$ and $ABC<H^\sigma$. The bound loses the depth distribution.

Use signed terms $T=(X,Y,-H)$ with labels $e$. For each prime put $c=\min_{a<b}v_p(e_a-e_b)$. After removing $p^c$ from the differences, at most one difference is still divisible by $p$.

* On $XYH$ let $p\mid T_a$, so the other two terms are units. In
  $K_0=(e_a-e_h)T_a+(e_b-e_h)T_b$ take $h$ as the remaining index. Compare $v_p(e_a-e_h)+v_p(T_a)$ and $v_p(e_b-e_h)$. Unequal depths give their minimum. A tie requires the opposite difference to have depth $c+v_p(T_a)$ and the first difference depth $c$. Add to the tied depth the valuation of the sum of the two signed unit parts. In particular off all differences the depth is zero on $XYH$.
* On units, if exactly one reduced difference vanishes modulo $p$, subtract one label of that pair from all labels. Only the third term survives modulo $p$ after division by $p^c$, giving depth exactly $c$. Otherwise put $a=(r-s)/p^c$, $b=(u-s)/p^c$. Then $a,b,a-b$ are units and
  $v_p(K_0)=c+v_p(X/H-b/a)$.
  Three units are impossible at 2. Primes dividing individual labels need no further exception here.

## Simultaneous exact local solutions

For **any** finite nonempty set of primes of the last type ($a,b,a-b$ units at each respective prime), prescribe independently any integers $d_p>c_p$. This includes every prime off the label differences. There is one exact positive integer three-power equality, primitive locally at all selected primes with all bases units there, realizing all $v_p(K_0)=d_p$ locally. Its global common factor is intentional.

Choose a positive integer $M$ by CRT with
$$
 M\equiv b/a+p^{d_p-c_p}\pmod {p^{d_p-c_p+1}}
$$
at each prime, and take $S>M$ congruent to 1 at all the same moduli. Put $V=S-M$. All three are local units. To realize $X/H=M/S$ use the [pairwise coprime label coordinates](../proofs/BaseRatioDescent.md#pairwise-distinct-labels) explicitly. Choose positive exponents $I,J,F$ by CRT with residues modulo $(r,s,u)$ respectively
$$
 I:(-1,0,0),\qquad J:(0,-1,0),\qquad F:(1,1,0).
$$
Put $H=M^I V^J S^F$, $X=HM/S$, $Y=HV/S$. Every factor exponent is divisible by the required label in each term. Addition is exact and the valuation formula gives precisely the requested depths. The gradient content is a unit locally even if divisible elsewhere. Globally $\gcd(X,Y,H)=(H/S)\gcd(M,V)>1$ since $F$ is a positive multiple of $u$. Thus the construction proves simultaneous primitive $p$-adic realizability, including depths exceeding either threshold, without solving global primitivity or controlling depths relative to primitive height.

## Decision

Park the ceiling route. For repeated labels the ceiling necessarily exceeds the cutoff conditional on an input. For distinct labels there is no absolute local cap at ordinary primes, even testing finitely many together. A global bound on the weighted depth sum relative to height remains open. The local construction gives neither a primitive integer counterexample to that bound nor a tangent endpoint. A large ceiling leaves the [actual index and endpoint tests](../proofs/TangentNormalization.md#exact-remaining-test-at-a-fixed-input) in force. No normalized point is assumed tangent and the [general comparison](../research/results/lattices.md#normalization-after-a-transverse-tangent-step) remains open.
