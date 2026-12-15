# Oriented cubic reciprocity at the cubic denominator

[Research record](../research/results/cubic-residues.md#oriented-cubic-reciprocity-at-the-cubic-denominator) · [Exact replay](../scripts/verify_cubic_reciprocity.py)

## Orientation and descent

Take any primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ with nonunit bases and independently reduced labels (4 or odd primes). Set $G=X^2+XY+Y^2$, $U=(\mathbb Z/G)^\times$, $t=X/Y$, $\mu=\langle-1,t\rangle$, $S=\langle[A],[B],[C]\rangle\le U/\mu$. All three bases are units. Write $d=v_3(G)$, $g=G/3^d$. By the [denominator identities](../proofs/FermatCubicDenominator.md#the-forward-denominator), $d=1$ if $3\nmid XYH$, otherwise $d=0$. Every $q^a\parallel g$ has $q\equiv1\pmod3$ and $t$ of order three modulo $q$.

Use $\omega=(-1+\sqrt{-3})/2$, $\lambda=1-\omega$ and $\chi(z)=\omega^{J(z)}$, with exponents in $\mathbb F_3$ given by
$$
 z^{(q-1)/3}\equiv t^{j_q(z)}\pmod q,\qquad J(z)=\sum_{q^a\parallel g}a j_q(z).
$$
Then $J(-1)=0$ and
$$
 J(t)=Q:=\sum a(q-1)/3=(g-1)/3\pmod3
$$
by multiplying the prime powers modulo 9. Thus descent requires and suffices that $g\equiv1\pmod9$. If it fails, $\mu$ maps onto the character image and every coset has a representative in the kernel. If it holds, the descended character is nontrivial exactly when $g$ is not a cube, by CRT and surjectivity of each local symbol.

## Reciprocity calculation

Use [Friesen, Spearman and Williams, pp. 395–396, (1.1) and (1.2)](https://people.math.carleton.ca/~williams/papers/pdf/141.pdf#page=1) for the norm-power definition, reciprocity between primary primes of distinct norms, and the supplement at $\lambda$. See also [Williams, p. 333, (1)–(5)](https://people.math.carleton.ca/~williams/papers/pdf/067.pdf#page=1) for the complex-prime normalization. We take primary to mean congruent to $-1$ modulo 3. Extend symbols multiplicatively in the denominator, ignoring its unit.

Put $\alpha=X-\omega Y$. Its norm is $G$ and $\lambda^2=-3\omega$, so $v_\lambda(\alpha)=d$. Choose
$$
 \pi=\pm\omega^k\alpha/\lambda^d=a+b\omega,\qquad a=3m-1,\quad b=3n .
$$
This unit is unique since the six units give the six invertible residues modulo 3. For $d=1$ the unadjusted quotient is $(2X+Y)/3+((X-Y)/3)\omega$. For each $q\mid g$, the prime above $q$ dividing $\alpha$ is the one with $\omega\mapsto X/Y$, by substitution and $q\nmid Y$. Its conjugate does not divide $\alpha$ since the two roots are distinct. Thus $(z/\pi)_3=\chi(z)$ for rational units $z$ with precisely the requested orientation and multiplicities.

For $\pi$ the supplement gives $(\lambda/\pi)_3=\omega^{-m}$. Indeed for each primary prime it has that form, and the parameter $m$ adds modulo 3 on taking the negative product of two primary factors (multiply their real coefficients modulo 9, since both imaginary coefficients are divisible by 3). Also $(\omega/\pi)_3=\omega^Q$ and $Q\equiv m+n$ by the norm. Using $3=-\omega^2\lambda^2$ gives
$$
 J(3)=2Q-2m=-n\pmod3 .
$$
This evaluation uses the symbol away from 3 only. If $3\mid G$, 3 is not a unit modulo $G$ and this notation refers only to the sum over $g$.

Index the bases by $Z=A,B,C$ with whole terms $W=X,Y,H$ respectively. Put
$$
 h_Z=1,0,2\quad\text{respectively},\qquad
 c_Z=k+d+h_Z,\qquad Z=3^v z,\quad 3\nmid z,\qquad f(z)=(z^2-1)/3 .
$$
Modulo $z$, $\alpha$ is a rational unit times $\omega^{h_Z}$, since the three reductions are $-\omega Y,X,\omega^2Y$. Reciprocity gives $(z/\pi)_3=(\pi/z)_3$ by factoring both primary associates (the sign is a cube and the rational supports are disjoint). A rational unit in the numerator against rational $z$ gives one by conjugation. Also $(\omega/z)_3=\omega^{f(z)}$ by the norm, and $(\lambda/z)_3=\omega^{-f(z)}$ by squaring and using $\lambda^2=-3\omega$. These identities include inert primes, in particular 2. Thus
$$
 \boxed{J(Z)=c_Z f(z)-vn\pmod3.}
$$

* If $3\mid ABC$, the unique term on 3 is divisible by 27. At that position $\alpha$ is a rational unit times $\omega^{h_Z}$ even modulo 27. Hence $k=-h_Z$, $27\mid b$, $J(3)=0$, and $c_Z=0$ there. This covers 3 in either summand or in the total.
* If $3\mid G$, all three bases are prime to 3. The correction $+d$ in $c_Z$ comes from dividing by $\lambda$ and cannot be omitted. No base uses the $J(3)$ term.

In both cases precisely one coefficient is zero, so the corresponding term has character one. Since $X/Y=t$ and $H/Y=-t^2$, this proves $J(W)=c_Z Q$ for all three terms. This last conclusion also holds for arbitrary coprime terms with $3\nmid XYH$ or $27\mid XYH$, by applying the same symbol calculation to the terms themselves. In particular if $Q\ne0$, only the zero-coefficient position could carry a cube.

## Which restrictions require actual roots

The full criterion for a **nontrivial descended character killing $S$** is
$$
 g\equiv1\pmod9,\qquad g\text{ not a cube},\qquad
 Z\equiv\pm1\pmod9\quad\text{at every label 3 with }c_Z\ne0 .
$$
Indeed under descent the whole terms have trivial character, so for any label prime to 3 the modular power identity already forces the base character to be trivial. This includes 4. At label 3 the formula for the actual integer root is needed in general. The zero-coefficient position is automatic. At the other positions $3\nmid Z$ and $f(Z)=0$ in $\mathbb F_3$ exactly for the two indicated residues. A nontrivial value on a base after descent forces $3\mid\exp S$ instead of containment in this kernel.

More precisely, for a fixed whole term admitting modular cube roots, all choices differ by $U[3]$. At $q^a\parallel g$ the local order-three subgroup is generated by $t$ (the component at 3 contributes nothing). Its independently supported generator has character exponent $a(q-1)/3$. Thus the root character ranges over all three values exactly when some $3\nmid a$ has $v_3(q-1)=1$. Otherwise any modular root determines the same value, possibly nonzero. In particular two cube labels force $9\mid q-1$ everywhere on $g$, since their ratio is a cube of order 3 or 6 locally. Then the character of each modular cube root is already fixed. This separates a condition computable from the given terms and modular relations from the extra selection furnished by actual roots. The three labels alone do not supply the residue test on a general cube base by the modular argument.

## Order and exponent

Assume descent and triviality on $S$. Use the [CRT capacities](../proofs/CubicCollisions.md#what-a-prime-can-see) $O=F\prod m_q$, $W=\gcd(6,F)\operatorname{lcm}_q m_q$ with the [Jacobi reductions](../proofs/CubicJacobi.md#applying-the-capacities) already applied. Here $m_q$ denotes full local quotient capacity or the actual projection size, $F=\prod|\mu_q|/6$. Those reductions affect only the two-part. The factor at 3 has order two before quotienting and plays no role in the following list, indexed by the $N\ge1$ primes $q^a\parallel g$.

For full capacities set $b_q=v_3(q-1)$ and $l_q=a(q-1)/3^{b_q}\pmod3$. With actual projections replace $b_q$ by $1+v_3(m_q)$ and set $l_q=0$ where this decreases the depth. Put
$$
 P=\sum b_q-1,\quad B=\max b_q,\quad R=B-\mathbf1_{N=1},\quad
 \epsilon=\mathbf1_{l\ne0}.
$$
Then $v_3(O)=P,v_3(W)=R$. The character kernel in the containing quotient has exact three-depths $P-\epsilon,R-\delta$ for order and exponent respectively. Here $\delta=1$ exactly in the following cases.

1. $N=1$ with $l\ne0$.
2. $N>1$ with unique maximum and the sole nonzero coefficient there.
3. $N=2$ with equal depths, $l\ne0$ and $l_1+l_2=0$ in $\mathbb F_3$.

**Proof.** In each local cyclic three-part choose a generator whose $3^{b_q-1}$ power is the local $t$. For a full component its local character coefficient is $l_q$ by direct powering modulo $q$. A proper three-part lies in local cubes. The CRT preimage of the product of projections includes the global orientation. Thus at three the kernel is the hyperplane $\sum l_q v_q=0\pmod3$ in $\prod\mathbb Z/3^{b_q}$ modulo the single line generated by $(3^{b_q-1})_q$, killed by descent. This gives the order and the cyclic one-factor case. A singleton nonzero coefficient with **actual** projections is impossible, since the global preimage of $S$ projects onto each local preimage and would force that coordinate into cubes.

For $N>1$ the ambient exponent has depth $B$. The kernel contains every multiple by 3 of an ambient element, so loses at most one depth. Multiplication by $3^{B-1}$ retains just the top residues. If lower components exist, any nonzero top pattern survives the diagonal quotient. Such a pattern is possible unless a single top coordinate alone is constrained to zero. If all depths tie, the hyperplane must lie in the constant line to lose a depth. This requires dimension one and equality with that line, exactly case 3. In particular two nonzero coefficients at a tie need not suffice when the depths exceed one.

With $T=rsu/\operatorname{lcm}(r,s,u)$ and the [earlier lower bound](../proofs/CubicSigned.md#comparison-and-localization) $M=TD$, $D\mid E=\exp S$, $D\ge D_0$, the new conditions are
$$
 TD\mid O/3^\epsilon,\qquad D\mid E\mid W/3^\delta .
$$
If $\tau=v_3(T)$ (zero, one or two according as there are at most one, two or three cube labels), a previously possible $T$ fails when $P=\tau$ and $\epsilon=1$. Otherwise the old bound $D\mid\gcd(O/T,W)$ loses one factor of three exactly when $\delta=1$ or when $\epsilon=1$ and $P-\tau\le R$, by comparing the minima of the two depths. The new divisor must still be at least $D_0$. Actual local orders and repeated labels must still divide $E$. This criterion avoids counting an order loss already absorbed by the exponent. The cubic and quadratic characters have coprime orders, so the cubic index when nontrivial survives restriction to the Jacobi kernel.

## Controls and gap

[Replay](../scripts/verify_cubic_reciprocity.py) evaluates the local powers directly. The [two earlier split controls](../proofs/CubicCollisions.md#split-controls-and-scope) both have $Q=2$, so neither gives descent. In the following rows $X=A^r$, $H=C^3$, $Y=H-X$ and **only** $B^s\equiv Y\pmod G$, with $B^s>Y$. All have $Q=0$, two primes on $g$ of depth $v_3(q-1)=1$, and positive Jacobi signs.

| $(A,r;B,s;C)$ | $G$ | $(J(A),J(B),J(C))$ | $M=E$ |
|---|---|---|---|
| $(2,4;11596,13;5)$ | $3\cdot7\cdot661$ | $(0,0,2)$ | 660 |
| $(3,5;76849,7;8)$ | $7\cdot28111$ | $(0,0,0)$ | 4685 |
| $(10,4;322586240,11;33)$ | $7\cdot147442567$ | $(0,0,0)$ | 24573761 |

Cyclicity here follows from the distinct-label presentation using only the modular relations. The first row shows a genuine cube root with nontrivial character even after descent. In the second row twisting 8 by the order-three unit equal to $t$ at 7 and one elsewhere gives 112452 modulo $G$. It still cubes to 512 and has positive Jacobi sign but $J=2$, with $M=E=14055$. The previous Jacobi-adjusted full order and exponent capacities are both 14055. The cubic test for the genuine root (here $8\equiv-1\pmod9$) cuts both to 4685. In the third row $3\mid C$ itself ensures trivial character, whereas the same twist gives 294885167 with $J=2$ and order of the generated group 73721283. These changes demonstrate the difference between actual and modular roots. They do not exclude an integer input merely because it has a different modular root.

No control supplies three integer powers. The criterion gives conditional restrictions and does not force a forbidden profile or an unrestricted Beal contradiction.
