# Prime powers in the cubic reference difference

[Record](research/records/prime-powers-in-the-cubic-reference-difference.json) · [Replay](verify_cubic_reference_difference.py) · [Infinite phase test](CubicPadeInfinity.md) · [Earlier order mass](BinomialFactorOrders.md#statement-at-every-height)

## A necessary split part

Take the surviving $d=1$ branch in the sibling review's `proofs/CubicClassSieve.md` and `proofs/CubicPade23Sharp.md` at `6edf5784b37ac2ae6b515545f3f69d6bd9572c85`. Put
$$
 P=8388607=47\cdot178481,\quad \theta=\sqrt[3]P,\quad F=\mathbb Q(\theta),
 \quad a=1+69j,\quad j\ge1,\quad h=-\varepsilon P^j,\quad g=1+\theta.
$$
Use either sign and pairwise coprime positive $V,P,Z$ with
$V^3-\varepsilon P^a=Z^{23}$. The review supplies $V^3>P^{2.01a}$ and
$$
 V+h^{23}\theta=g c^{23},\qquad c\in F,\qquad N_{F/\mathbb Q}(c)=Z/2.
$$
We use these inputs directly. In particular there is no further condition on the infinite offset $t$, so this includes every surviving nonzero offset.

Write $R=V-h^{23}=V+\varepsilon P^{23j}$. The missing quadratic coefficient and the exact linear coefficient give
$$
 g(c^{23}-h^{23})=R,\qquad (2c)^{23}=2^{23}h^{23}+R(1-\theta+\theta^2).       \tag{1}
$$
For each $q^e\parallel R$ outside $2,3,23$, inspect the three reductions of $c/h$ over $q$ in an algebraic closure. Let $G$ be the product of the **full** such prime powers where the three values are distinct and none is one. Let $G'$ retain only those also having product different from one. Then
$$
 \boxed{G>\frac{P}{2048} V^{17/23},\qquad
 G'>\frac{P}{8192} V^{14/23}.}
$$
Every prime counted splits completely in $F$, satisfies $q\equiv1\pmod{69}$ and has $P$ a cube modulo $q$. This is a restriction on the factorization of a moving integer. It does not bound the number of such primes or their multiplicities.

## Two small integers and the denominator

Here $\mathcal O_F=\mathbb Z[\theta]$. Outside $3P$ use the polynomial discriminant $-27P^2$. At the primes of $P$ use the Eisenstein generator $\theta$, and at 3 use $\theta-1$ since $P\equiv4\bmod9$. In each Eisenstein basis the three summands have distinct fractional valuations, forcing integral coefficients locally.

At 2 the algebra is a linear and an unramified quadratic factor by reduction of $T^3-P$. The linear component $g_0$ has depth 23 by the norm, and the quadratic component is a unit. The quadratic component of $V+h^{23}\theta$ is always a unit. Hence $c$ has depth $v_2(Z)-1$ at the linear place and zero at the quadratic place. It is integral away from 2 by (1). Write
$$
 C=2c=b_0+b_1\theta+b_2\theta^2\in\mathcal O_F.
$$
For even $Z$ all coefficients are even. For odd $Z$ the denominator ideal of $c$ is exactly the linear prime and all three coefficients of $C$ are odd, since $1+T+T^2$ is the idempotent of the linear factor modulo 2.

Consider the nonzero integers
$$
 J=N(C-2h),\qquad I=b_1^3-P b_2^3.
$$
Indeed $R>0$ and $c$ cannot be rational by (1). The signed index $I$ is the product of the three divided differences $(C_i-C_l)/(\theta_i-\theta_l)$ over unordered pairs of embeddings, since each equals $b_1-b_2\theta_k$ for the complementary root. In particular $|I|=[\mathcal O_F:\mathbb Z[C]]$ by the Vandermonde determinant.

For $q^e\parallel R$, $q\nmid P$ automatically. Outside $2,3,23$, (1) makes each reduction of $c/h$ a 23rd root of unity. If $n$ of the three are one and $r$ unordered pairs are equal, then
$$
 v_q(J)=ne,\qquad v_q(I)=re.                                    \tag{2}
$$
Indeed $g_i,h$ are units, roots of the cubic are distinct modulo $q$, and
$$
 c_i^{23}-c_l^{23}=R(\theta_l-\theta_i)/(g_i g_l).
$$
At equal residues the divided difference of the power map is a unit. The same calculation against $h$ gives the first formula. Thus a bad prime power is charged in full even if only one coincidence occurs.

For a good prime Frobenius acts by multiplication by $q$ on a three-element subset of the nonzero exponents modulo 23. All orbits have length $\operatorname{ord}_{23}(q)$, dividing both 3 and 22. Hence $q\equiv1\bmod23$ and Frobenius fixes all three values. Their distinctness forces it to fix the three cubic roots individually. This implies $q\equiv1\bmod3$ as well. Conversely at a split $q\equiv1\bmod23$ the three roots of unity need not be distinct, so (2) tests more than splitting.

## Exceptional depths and size

* At $3\mid R$ all residues equal $h$ for $c$ since the residue field is ternary. Thus $v_3(J)=v_3(I)=3e$ by the same divided differences, cancelling $\theta_i-\theta_l$ before taking depths.
* At $23\mid R$ every $c_i$ reduces to $h$. The field is unramified there, so taking the 23rd power raises the depth of a difference of equal-residue units by exactly one by binomial expansion. Hence $e\ge2$ and $v_{23}(J)=v_{23}(I)=3(e-1)\ge e$.
* At $2\mid R$, $Z$ is even. The linear equation forces $e\ge23$. On the two quadratic embeddings $c_i-h$ has depth $e$ by the odd power map and absence of residue order 23. On the linear one it has depth $e-23$ (zero when $c_0$ is even). Hence $v_2(J)=3e-20$ and $v_2(I)=3e-43$ by the pair differences, including the three factors of 2 in passing to $C$. Both suffice. When $Z$ is odd, $R$ is odd and no charge at 2 is needed.

Consequently $R/G$ divides $|JI|$. Also $G/G'$ divides $|Z-2h^3|$ by multiplying the three component congruences modulo $q^e$ using simple lifts of the roots of unity. This integer is nonzero since $P$ is coprime to $Z$.

Put $M=V^{1/23}$. We have $|h|<M$, $R>V/2$, and $|c_i|<M$ since $|V+h^{23}\theta_i|<2V$ and $|g_i|>2$. Fourier inversion gives $|b_l|\le2M/\theta^l$. Therefore
$$
 |J|<64 M^3,\quad |I|\le16 M^3/P,\quad |Z-2h^3|<4 M^3.
$$
The two bounds follow. No independence between the integer factors is needed.

## What fixed finite tests can see

For **each** $j\ge1$, either sign and either parity of $Z$, the displayed cubic equations, including $Z=2N(c)$, have simultaneous local solutions at every finite set of rational primes, with the specified denominator, coefficient pattern and local primitivity. These are separate $p$-adic points. One may even require $R\ne0$ locally.

* Outside $2P$ start from $V=h^{23}, c=h, Z=2h^3$. This is exactly the scaled reference. To avoid equality take $V=h^{23}+p^k$ with arbitrarily large $k$, at least two. In the local integral algebra take $c=h(1+p^k/(g h^{23}))^{1/23}$ by simple lifting or at 23 by log and exp on $1+23\mathcal O$. Define $Z=2N(c)$, a unit. The cubic equation follows by norms.
* At $p\mid P$ scaling alone violates primitivity. Instead $V=1$ gives $(V+h^{23}\theta)/g$ reducing to one. Lift its root by the unit derivative, obtaining unit $Z$ as well.
* At 2 the 23rd power map is bijective on units of both components by simple lifting from fields of sizes 2 and 4. For odd $Z$ take $V=2$, giving depth $-23$ for $(V+h^{23}\theta)/g$ in the linear component and zero in the other. For any prescribed $v_2(Z)=b\ge1$ take $V=-h^{23}\theta_0+2^{23b}w$ with $\theta_0$ the linear root and $w$ an odd local unit avoiding $R=0$. This gives the required depths and odd $V$.

The Chinese remainder theorem now supplies simultaneous integer residues of $V,Z$ and the coefficients of $C$ to arbitrary finite precisions. Use cleared equations and allow extra precision at 2 for division. Positive large representatives are possible. This defeats exclusion by any fixed finite conjunction of these local solvability tests. It does not prescribe arbitrary residues, impose a real offset on the same algebraic number, realize the global height bounds on $I,J$, or prove the existence of a primitive integer solution. The outstanding step is to control the moving split part or force a further global incompatibility.

Run `python3 -B verify_cubic_reference_difference.py` for exact local and coefficient controls.
