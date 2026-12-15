# Global constraints on the 70 cubic orbits

[Record](../research/results/phase.md#global-constraints-on-the-70-cubic-orbits) · [Replay](../scripts/verify_cubic_orbit_arithmetic.py) · [Split mass theorem](CubicSplitMass.md) · [Integral basis and reference difference](CubicReferenceDifference.md)

## What the primes must satisfy together

Use the [surviving inputs](CubicSplitMass.md#bounds) throughout. Thus $P=8388607$, $\theta^3=P$, $a=1+69j$, $j\ge1$, $h=-\varepsilon P^j$,
$V^3-\varepsilon P^a=Z^{23}$ is primitive, $V^3>P^{2.01a}$,
$R=V-h^{23}$ and
$$
 c_i^{23}=h^{23}+R/(1+\theta_i),\qquad \prod_i c_i=Z/2,
$$
for the conjugates of $c\in\mathbb Q(\theta)$. Put $H=\log V$ and $M=V^{1/23}$. Write $L=\mathbb Q(\xi)$ for a primitive 23rd root $\xi$.

For **every** $q^e\parallel R$ with $q\equiv1\pmod{23}$ fix a primitive 23rd root $w_q$ in the residue field, consistently across candidates. Let $n_q(b)$ count the three reductions $c_i/h=w_q^b$ with multiplicity. Use the signed vector
$$
 d_q(b)=e(n_q(b)-n_q(-b)),\qquad b\in\mathbb F_{23}^{\times},
$$
and zero vectors at absent primes. This retains orientation beyond the unordered scaling orbit. It includes primes with repeated or trivial components. Write $\mathfrak q_b$ for the prime of $L$ where $\xi$ reduces to $w_q^b$.

**Restrictions.** The fractional ideal $\prod_{q,b}\mathfrak q_b^{d_q(b)}$ must have a generator of absolute value one at every infinite place, congruent to one modulo $P^j$, with depth exactly $j$ above both factors of $P$. It determines the entire candidate. Its projection to $\mathbb Q(\sqrt{-23})$ gives a class condition distinguishing 55 mixed orbits from 15 monochromatic ones. Moreover for $H\ge 8\cdot10^{17}$ even deleting all vectors from the ten good orbits containing an inverse pair and any three other fixed good orbits still leaves at most one candidate for the remaining vectors. These are joint restrictions. They do not exclude an orbit in isolation.

## A quotient determined by the oriented primes

Set
$$
 D(T)=\prod_i(c_i-hT)\in\mathbb Q[T],\qquad
 \alpha=D(\xi)/D(\xi^{-1}).
$$
We have $M/2<|c_i|<M$ by the displayed equations, since $|V+h^{23}\theta_i|>V/2$, $2<|1+\theta_i|<205$. Also $|h|<M^{1/2}$, and $H>700$ by $a\ge70$. All roots of $D$ have modulus greater than one. All conjugates of $\alpha$ have modulus one.

We claim $(\alpha)=\prod_{q,b}\mathfrak q_b^{d_q(b)}$. Away from $2,23$, a prime contributing to either evaluation must divide $R$ by the equation for $c_i^{23}$, since $1+\theta_i$ is a unit. At a nonidentity residue match the depth is exactly $e$ by the unit derivative, with all other factors units. For $q\not\equiv1\bmod23$ any nonzero exponents occur in Frobenius cycles of length dividing 22 and at most three, hence in opposite pairs with equal multiplicities. This cancels the quotient. At 23 the unique prime is fixed by inversion. At 2 the components lie in the linear and unramified quadratic factors, whose residue fields contain no primitive 23rd root. Thus each numerator and denominator factor has the same depth, also when one component of $c$ has negative depth.

At $p=47,178481$ the three $c_i$ reduce to a common unit $b_0$ by the integral basis and total ramification. Expanding the quotient gives
$$
 (\alpha-1)/h\equiv -(\xi-\xi^{-1})\,3/b_0
$$
in every residue field there. This proves the exact depths. The generator with the size and congruence conditions is unique. Two would differ by a unit of modulus one at every embedding, hence by a root of unity (its powers have bounded integral minimal polynomials). No nonidentity torsion is congruent to one at an unramified place above 47, by the binomial expansion of prime powers.

There is a direct reconstruction test. For this generator solve
$D(\xi)=\alpha D(\xi^{-1})$ for rational polynomials of degree at most three. If a candidate exists the solution space is one-dimensional. Indeed cross multiplying another solution with $D$ and clearing negative powers gives a polynomial of degree at most six vanishing at $\xi$ of degree 22. The resulting identity and coprimality of $D(T)$ with $T^3D(1/T)$ force divisibility by $D$. The monic normalization therefore recovers all $c_i/h$ as an unordered set. Their 23rd power sum is
$$
 3+\frac{3}{2^{23}}\frac R{h^{23}}
$$
by summing the inverses of $1+\theta_i$. This recovers $V/h^{23}$, whose reduced denominator is $P^{23j}$ by primitivity. Positivity fixes the sign, and the original norm determines $Z$.

## An explicit class obstruction

Let $\chi$ be the quadratic character modulo 23. The fixed field of the squares is $K=\mathbb Q(\sqrt{-23})$. Indeed $G=\sum_{b\ne0}\chi(b)\xi^b$ transforms by $\chi$, has $\bar G=-G$, and $G\bar G=23$ by grouping the double sum by the ratio of the indices. For each $q$ above, let $\mathfrak p_q$ be the prime of $K$ below $\mathfrak q_1$. Taking the relative ideal norm gives the necessary condition
$$
 \prod_q (\mathfrak p_q/\bar{\mathfrak p}_q)^{e\sum_b n_q(b)\chi(b)}
 \quad\text{is principal},\qquad \chi(0)=0.                         \tag{1}
$$
The sums run over the full support specified above. This follows since the square indices contract to $\mathfrak p_q$, the nonsquares to its conjugate and all residue degrees are one.

The class group here has order three. For completeness a lattice ideal of norm $n$ has area $n\sqrt{23}/2$ in the complex plane. A disk of area just above four times this has a nonzero lattice point by translating the half-disk into a fundamental domain and taking a difference. Dividing its principal ideal by the given ideal gives an integral representative of the inverse class with norm at most $2\sqrt{23}/\pi<4$. The primes over 2 and 3 split by $T^2-T+6$ and their classes are paired inversely by the norm-six element $(1+\sqrt{-23})/2$. There is no element of norm two and $(3+\sqrt{-23})/2$ has norm eight and is not divisible by two. Thus a prime above two has order three and accounts for all classes.

Among the 70 good orbits, 15 have all three nonzero exponents of the same quadratic character ($2\binom{11}3/22$). They contribute trivially to (1). The other 55 have character sum $\pm1$. Therefore **a sole uncancelled mixed contribution at a nonprincipal prime of depth prime to three is impossible** if all remaining contributions, including those outside the good orbits, are trivial in class. For example 277 splits completely in the cubic field and is one modulo 23, but no element of $K$ has norm 277 since $x^2+23y^2=4\cdot277$ has no integer solution. Thus a mixed occurrence at 277 of depth one requires compensation elsewhere. This example illustrates a global restriction on a prospective profile, without asserting that a candidate realizes it.

The limitation of (1) is exact at the level of an individual orbit label. At 2347, which also splits completely in the cubic field and is one modulo 23, $22+9\sqrt{-23}$ has norm 2347. Every orbit label there contributes trivially to (1). This is only a control for the projected class equation.

## Separation even with some orbit data removed

For two distinct candidates, use primes and residue generators consistently and put $H_0=\min(H,H')$. Then
$$
 \sum_q\frac12\sum_b |d_q(b)-d'_q(b)|\log q
 \ \ge\ 22(H_0/46-\log 100).                                      \tag{2}
$$
Indeed the quotient $\gamma=\alpha/\alpha'$ is different from one by reconstruction. Its height is the left side divided by 22 by antisymmetry, residue degree one and unit complex moduli. For any embedding,
$|\alpha-1|\le20|h|/M$ by writing the quotient as a product of three factors, each within $2|h|/(M/2-|h|)$ of one, with $|h|/M<e^{-H/46}<1/100$. Thus $|1-\gamma|\le40 e^{-H_0/46}$. Apply the product formula to $1-\gamma$, whose finite cost is at most the height of $\gamma$. This proves (2) with slack.

Delete the vectors at all good orbits containing an inverse pair, and at three more fixed good orbits. Deleted coordinates are replaced by zero, with no record of the deleted primes. A good vector has half its absolute sum equal to $e$ for an inverse pair and $3e$ otherwise. There are $11\cdot20/22=10$ inverse-pair orbits. If two candidates agree on all retained vectors, the two sets of primes of the remaining 57 good orbits agree including depths, since three distinct positive coordinates require three distinct noncancelled nonidentity roots. Each positive coordinate then equals the depth $e$.

Use the [previous estimate (2)](CubicSplitMass.md#accounting-for-every-type-of-reduction) with $r=1000$ and $H,H'\ge8\cdot10^{17}$. For each candidate the log product on those 57 orbits divided by its height parameter is within $0.004$ of $7524/12167$. Thus $\max(H,H')/H_0<1.02$. Each candidate contributes at most
$$
 (1320/12167+0.004+3(396/12167+0.004))H <0.223 H
$$
on the deleted coordinates, using its own height parameter. By the triangle inequality the left side of (2) is below $0.451 H_0$, impossible. This proves uniqueness after deletion. It does not provide a way to predict the retained data from $P$.

Run `python3 -B scripts/verify_cubic_orbit_arithmetic.py` for the orbit partition, ideal class examples, all signed support patterns and separation margins. No primitive equality is inferred. The remaining problem is to rule out simultaneous compensation or another global compatibility condition for actual candidates.
