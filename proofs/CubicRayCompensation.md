# Compensation in the signed cubic ideal

[Record](../research/results/phase.md#compensation-in-the-signed-cubic-ideal) · [Signed divisor and reconstruction](CubicOrbitArithmetic.md) · [Orbit masses](CubicSplitMass.md) · [Replay](../scripts/verify_cubic_ray_compensation.py)

## Result and scope

Use the [surviving class](CubicSplitMass.md#bounds), $P=47\cdot178481$, $h=-\varepsilon P^j$ with $j\ge1$, $g=1+\theta$, $\theta^3=P$, $R=V-h^{23}$ and $H=\log V$. A genuine candidate has one $c\in F=\mathbb Q(\theta)$ with $c^{23}=h^{23}+R/g$ and $2N(c)=Z$. Write $L=\mathbb Q(\xi)$ for a primitive 23rd root $\xi$ and use the involution $\xi\mapsto\xi^{-1}$ denoted by a bar.

**The signed ideal condition, even with arbitrary fixed precision at both factors of $P$ and at 23, is compatible with nontrivial compensation and all the orbit masses.** We also obtain a finer necessary test at both factors of $P$.

Precisely, fix $j$, either sign and any integer $k>11j$. There are arbitrarily large positive integers $R$, with $V=R+h^{23}$, and the following arithmetic data.

* At every prime dividing $R$, at $2,3$ and at both factors of $P$, the equation for $c$ has a local solution with the prescribed denominator behavior and primitive local norm equation. The reductions at primes of $R$ give the signed vectors. The prime 277 occurs to depth one in a mixed good orbit with nontrivial projected ideal class. A second prime cancels its class.
* All 70 good orbits occur. For **every** permutation and scaling invariant subset $S$ of the $23^3$ triples, $\log R_S=(|S|/23^3)H+O(1)$ as in the [mass theorem](CubicSplitMass.md#accounting-for-every-type-of-reduction), including its assignment of exceptional primes to zero. In particular the controls meet all its stated error margins for large $H$.
* The full signed ideal has a generator $\alpha$ with all complex moduli one. It agrees modulo $P^k$ and $23^k$ with the quotients of the actual local cubics $D(T)=N(c-hT)$ evaluated at $\xi,\xi^{-1}$, including the forced depths $j$.
* Nevertheless **no rational cubic** realizes $\alpha$ as $D(\xi)/D(\xi^{-1})$. We can arrange this failure at an auxiliary prime outside any preassigned finite set.

These are controls on the indicated tests. The local roots and norms do not form one global $c,Z$. We do not impose the exponentially small archimedean distance of the generator from one, or test every prime outside the indicated support. The assertion holds for each fixed precision with no uniform height threshold in $k$.

## Eleven depths from the cubic

For a genuine candidate and $p\mid P$ write $b$ for the common reduction of the three $c_i$ above $p$. It is a nonzero element of $\mathbb F_p$ by total ramification. In $L\otimes\mathbb Q_p$ write
$$
 \log\alpha=\sum_{l=1}^{11} A_l(\xi^l-\xi^{-l}),\qquad
 \alpha=\prod_i\frac{1-h\xi/c_i}{1-h\xi^{-1}/c_i}.
$$
The basis is integral for the minus space since $\xi,\ldots,\xi^{22}$ form an integral basis and 2 is a unit here. Expanding the convergent logarithm gives
$$
 v_p(A_l)=lj,\qquad A_l/h^l\equiv-3/(l b^l)\pmod p,\qquad b^{23}\equiv V\pmod p.
$$
Indeed each index $n$ contributes $-h^n\operatorname{Tr}(c^{-n})/n$ times $\xi^n-\xi^{-n}$. After index 11 all contributions have depth greater than $11j$ since $p\ge47$ and $v_p(n)\le(n-1)/(p-1)$. Thus the eleven leading digits must come from a single residue $b$ at each prime. The trace argument works for the local cubic as well.

## Supplying primes in the required classes

Choose an auxiliary rational prime $l_0$ outside $2,3,23,47,178481,277$ and any further finite exclusion list. Use the ray modulus $\mathfrak m=P^k23^k l_0\mathcal O_L$. In **each** ray class we may take degree-one prime ideals of $L$ whose underlying rational primes split completely in $F$, with norm in $[x,2x]$ for every sufficiently large $x$.

Indeed the splitting field of $T^3-P$ has group $S_3$ with only quadratic subfield $\mathbb Q(\sqrt{-3})$. It is disjoint from the abelian field $L$, unramified at 3. Over $L$ the splitting extension still has group $S_3$ and its only nontrivial abelian quotient gives $L(\sqrt{-3})$, ramified at 3. The ray class field is abelian and unramified there. Hence the extensions over $L$ are disjoint. Prescribe the ray class by Artin reciprocity and the identity in the splitting extension. Chebotarev with natural density and the prime ideal theorem give a positive multiple of $x/\log x$ primes in the interval asymptotically. Higher residue degrees contribute only $O(\sqrt{x})$. Degree one means complete splitting in $L$. See [Sutherland, global class field theory and ray classes](https://live.ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec28.pdf#page=6) and [Lenstra, Chebotarev density theorem, Theorem 3.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3).

## Local specification for the generator

Prescribe
$$
 V\equiv1\pmod{P^k},\qquad R\equiv23^2\pmod{23^{k+2}},\qquad
 V\equiv0\pmod3.
$$
At each $p\mid P$ first take $V=1$ locally. The equation $c^{23}=(1+h^{23}\theta)/g$ has a unit solution reducing to one by simple lifting. At 23 first take $R=23^2$. There is a solution $c=h(1+R/(gh^{23}))^{1/23}$ by log and exp in the unramified local algebra. Write $a_p$ for each resulting quotient $D(\xi)/D(\xi^{-1})$ in the corresponding product of completions of $L$. All satisfy $a_p\bar a_p=1$.

The targets are unchanged modulo $p^k$ on passing to the specified congruences. At $p\mid P$ the lifted root changes by depth at least $k$ and the evaluations are units. At 23 the roots change by depth at least $k+1$, while each $c_i-h\xi^{\pm1}$ has depth $1/22$ since $c_i\equiv h\bmod23$. In particular $a_{23}$ reduces to $-1$ by the three factors with leading ratio $-\xi$.

Use the Chinese remainder theorem to choose $\beta\in\mathcal O_L$ with unit residues given by
$$
 \begin{array}{ll}
 \sqrt{-23}\,(1+a_p)&\bmod p^k,\quad p\mid P,\\
 1-a_{23}&\bmod 23^k,\\
 1-\xi^8&\bmod l_0.
 \end{array}
$$
Here $\sqrt{-23}$ is the [quadratic Gauss sum](CubicOrbitArithmetic.md#an-explicit-class-obstruction). Thus $-\beta/\bar\beta$ has the desired residues $a_p$ at both factors of $P$ and at 23, and residue $\xi^8$ at $l_0$.

## A compensating pair and the other orbits

For a degree-one prime $\mathfrak q$ above $q$ write $w_q$ for the reduction of $\xi$ there. Denote the prime where $\xi$ reduces to $w_q^b$ by $\mathfrak q_b$, so $\mathfrak q_1=\mathfrak q$. Use the [signed divisor rule](CubicOrbitArithmetic.md#a-quotient-determined-by-the-oriented-primes). At any fully split $q$ used below with $q\parallel R$, **any** triple of exponents can be imposed on $c_i/h$ by lifting the three nonzero simple roots independently. The signed ideal contributed by the triple is the product of $\mathfrak q_b/\bar{\mathfrak q}_b$ over its nonzero entries $b$, counted with multiplicity.

Take $\mathfrak q$ above 277 and the triple $(1,2,-2)$, so the contribution is $\mathfrak q/\bar{\mathfrak q}$. Its quadratic projection is nonprincipal by the [norm test at 277](CubicOrbitArithmetic.md#an-explicit-class-obstruction). Take a new prime $\mathfrak q'$ in the ray class of $\mathfrak q/(\beta)$ with triple $(-1,-2,2)$. Thus
$$
 \mathfrak q/\mathfrak q'=(\delta),\qquad \delta\equiv\beta\pmod{\mathfrak m}
$$
in the local unit groups. The two signed contributions have product generated by $-\delta/\bar\delta$, so both the full ideal and the projected cancellation are genuine.

For every other nonzero orbit take a fresh prime in the trivial ray class with any representative triple. Every conjugate prime above it has a generator congruent to one modulo $\mathfrak m$ since the modulus is rational. Thus each signed factor has a generator of complex moduli one congruent to one there. Multiplying these by $-\delta/\bar\delta$ gives the required $\alpha$.

For a growing real parameter $B$ choose the prime for each nonzero orbit of size $s$ in $[\exp(sB),2\exp(sB)]$, using $\mathfrak q'$ for the orbit already containing 277. Avoid all previously used rational primes. Let $U$ be the product of these rational primes including 277 once. Finally put $R=23^2 U q_0$. Choose $q_0$ in $[\exp B,2\exp B]$ to enforce the three rational congruences above. The required residues are units since $1-h^{23}$ is a unit at $P$ and $h$ is a unit at 3. At 23 the condition is $Uq_0\equiv1\bmod23^k$. The prime number theorem in arithmetic progressions suffices uniformly over this fixed finite list of residue classes, also by cyclotomic Chebotarev. This last prime needs no splitting condition. Use the zero triple by lifting $c/h$ near one. It contributes nothing to the signed divisor.

The local norms $Z=2N(c)$ at primes of $R$ and $P$ are units and satisfy the primitive equation by taking norms. At 3 lift the unit root of the equation for $c$ since the residue field is ternary and $V\equiv0$. At 2, $R$ is odd and $V$ even, so the [odd norm construction](CubicReferenceDifference.md#what-fixed-finite-tests-can-see) applies with the actual even $V$. Thus the prescribed vectors really are local reductions for this same $V$. Since $H=12167 B+O(1)$, the orbit weights, including the size-one zero orbit, give the claimed simultaneous bounded errors. In the prior threshold $H\ge10^{11}r^2(1+\log r)$ one has $r=O(\sqrt H)$, so the bounded errors meet its relative tolerances.

Finally the generator is unique by the [previous unit argument](CubicOrbitArithmetic.md#a-quotient-determined-by-the-oriented-primes). If $D(\xi)=\alpha D(\xi^{-1})$ for a nonzero rational polynomial of degree at most three, scale to primitive integral coefficients and reduce modulo $l_0$ in the full ring. The exponents on the two sides lie in $0,1,2,3$ and $5,6,7,8$, respectively. A polynomial of degree at most eight cannot vanish modulo the monic degree-22 cyclotomic polynomial unless every coefficient vanishes modulo $l_0$. This contradicts primitivity. Thus these controls pass the compensation tests and fail global reconstruction.

Run `python3 -B scripts/verify_cubic_ray_compensation.py` for the finite checks. The prime existence argument is qualitative and the replay does not construct a large ray class field.
