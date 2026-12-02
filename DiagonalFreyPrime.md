# When the only retained odd prime is the exponent

Let $X+Y=H$ be a positive primitive Beal equality with each label either 4 or an odd prime. Take a largest reduced exponent $p\ge5$, set $V=XYH,\ n=v_2(V)$, and put $T_p=\{\ell\text{ odd prime}:p\nmid v_\ell(V)\}$. A tie is allowed. The [Frey transvection argument](FreyDivisionFields.md) gives $T_p\ne\varnothing$. Write $F_p(t)=(t^{p-1}-1)/p\bmod p$ on integers prime to $p$.

**Theorem.** If $T_p=\{p\}$ and $F_p(2)\ne0$, then $2$ and $p$ divide the same term. This term has an odd prime label $r\ge5$ smaller than $p$. Every prime divisor $q$ of either other term satisfies $F_p(q)=0$. These conclusions allow arbitrary odd parts in all three terms.

For a further exclusion define $C(p)$ by the two computable conditions

$$
p\nmid h(\mathbb Q(\zeta_p+\zeta_p^{-1})),\qquad
p^3\nmid\operatorname{num}(B_{2jp})\quad(1\le j\le(p-3)/2),
$$

where $B_i$ are the Bernoulli numbers. Assuming $C(p)$, an odd $\ell\ne p$ belongs to $T_p$ in either of the following circumstances.

* $p\mid n$, including at base-two Wieferich primes.
* $F_p(2)\ne0$ and $p\equiv3,5\bmod8$, at every $n$.

In particular the second test applies to **every** prime $5\le p<350$ in those two residue classes, and the first to every prime in this range irrespective of its residue. Such an $\ell$ gives nontrivial inertia on the classical Frey curve's $p$-torsion away from $p$. Neither test requires a height bound or a restriction on the other prime divisors.

## Signed normalization and reciprocity

Assume $T_p=\{p\}$. Let $W$ be the positive term divisible by $p$ and $a=v_p(W)$. Its label $r\ne p$ satisfies $r\mid a,\ a\ge3,\ p\nmid a$. Move $W$ to the right, absorbing signs in signed $p$-th roots. When $2\mid W$ and $2\nmid W$, respectively, the equations are

$$
x^p+y^p=2^n p^a z^{rp},\qquad
x^p+2^n y^p=p^a z^{rp}.
$$

Here $x,y,z$ are nonzero, pairwise coprime and prime to $2p$, with $z>0$. Away from $2,p$, each valuation of $W$ is a multiple of both $r$ and $p$. The same argument makes $|x|$ or $|y|$ an $h$-th power whenever its original label $h\ne p$. The even term's label divides $n$. This records the original fourth powers as well as the odd labels in either sign placement.

In the second equation, $2^n\equiv(-x/y)^p\bmod p^2$, so $nF_p(2)=0$. If $p\mid n$, absorb $2^{n/p}$ into $y$. This gives $u^p+v^p=W$ with $2\mid uv$. The first equation already has this form with $u,v$ odd. In both cases $D=u+v>0$ since $u^p+v^p>0$ and $p$ is odd. We have $p\nmid uv$, $p\mid D$ by Fermat's little theorem, and lifting the exponent gives $v_p(D)=a-1$. The positive odd cofactor $\Phi=(u^p+v^p)/D$ satisfies $v_p(\Phi)=1$ and $\Phi\equiv p u^{p-1}\bmod D$. Therefore

$$
D=2^{\epsilon n}p^{a-1}U^{rp},\qquad \Phi=p Z^{rp},\qquad UZ=z,
$$

where $\epsilon=1$ if $2\mid W$, and 0 otherwise. The positive integers $U,Z$ are coprime and prime to $2p$. In fact $\Phi>p$. For $M=\max(|u|,|v|)\ge2$ it is at least $M^{p-1}/2$ for equal signs and at least $M^{p-1}$ for opposite signs. Every prime of $Z$ is $1\bmod p$, by the order of $-u/v$ there. Its multiplicity in $V$ is divisible by $rp$.

In $\mathbb Z[\zeta_p]$ the principal ideal of $u+\zeta_p v$ equals $(1-\zeta_p)\mathfrak a^{rp}$. The factors indexed by the nontrivial $p$-th roots are pairwise coprime away from $p$, and their product is $\Phi$. At $1-\zeta_p$ the valuation is exactly one since $p\mid D$ and $p\nmid v$. Thus $(u,v)$ satisfies the *ideal* hypothesis in the special case of Gras–Quême. It is nontrivial since $|u|=|v|$ would give $W=0$ or $2$. Corollary 2.15(ii) gives $p^2\mid q^{\operatorname{ord}_p(q)}-1$ at every prime $q\mid uv$, equivalently $F_p(q)=0$. For distinct placements this forces $F_p(2)=0$ after absorption. Together with $nF_p(2)=0$ before absorption it excludes distinct placements for every non-Wieferich $p$. When $2\mid W$, the prime 2 divides $u+v$. Corollary 2.16(iii) imposes no such condition on 2 here. [Gras–Quême, Corollaries 2.15–2.16](https://www.numdam.org/item/10.5802/pmb.a-146.pdf#page=10)

In either cofactor case $u^p+v^p=W$ is a primitive signed sum equal to an actual $r$-th power divisible by $p$. A square or cube on the right is impossible by the Main Theorem of Darmon–Merel, parts 2–3, with modularity over $\mathbb Q$. This excludes $r=3,4$ and gives $a\ge5$ in every remaining cofactor case. [Darmon–Merel](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf#page=2) · [Breuil–Conrad–Diamond–Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf)

## The coefficient supported on $2,p$

Apply Bennett–Győry–Mignotte–Pintér, Theorem 4.2, to $u^p+v^p=b w^p$. If $p\mid n$, take $b=p^a$ in either placement, with $w=2^{n/p}z^r$ when $2\mid W$ and $w=z^r$ otherwise. Otherwise the cofactor case has $2\mid W$, and $b=2^np^a,\ w=z^r$. The three arguments $u,v,w$ are coprime nonzero integers, all prime to $p$. Retaining the **full** valuation $v_p(b)=a\ge5$ meets the theorem's requirement $v_p(b)\ge4$. With $C(p)$ the remaining coefficient condition is empty for $b=p^a$. For $b=2^np^a$ it requires

$$
 \frac1f\le\frac{p-3}{2(p-1)},\qquad (p-1)/f\ \text{odd},\qquad f=\operatorname{ord}_p(2).
$$

Here $f\ge3$, which gives the inequality for $p\ge7$, and $f=4$ gives equality at $p=5$. Odd index is equivalent to 2 being a quadratic nonresidue modulo $p$, exactly $p\equiv3,5\bmod8$. Thus this excludes the same-term placement under $C(p)$ and the residue condition even if $F_p(2)=0$. The authors report both arithmetic conditions verified for $p<350$. [Bennett–Győry–Mignotte–Pintér, §4, Theorem 4.2 and the following numerical ranges](https://personal.math.ubc.ca/~bennett/BGMP.pdf#page=13)

## The unresolved cases

For $2\mid W$ the exact cofactor $pZ^{rp}$ remains to be excluded when the cyclotomic test does not apply and all prime divisors of $uv$ pass reciprocity. In distinct placements with a base-two Wieferich $p$, $p\mid n$ still gives the cofactor test. When $p\nmid n$ its valuation at 2 prevents the even term from being a $p$-th power. Only the odd term prime to $p$ can carry label $p$ then.

In this last branch the local equation can hold to every finite depth at both $2,p$ with the other two powers prescribed. Choose any coprime positive $v,z$ prime to $2p$, any smaller labels $s,r$ and any positive $n,a$ with $s\mid n,\ r\mid a,\ p\nmid na$. The integer $T=2^n v^{sp}+p^a z^{rp}$ is a sum of an exact $s$-th and an exact $r$-th power. It has a $p$-th root in $\mathbb Z_2^\times$ by Hensel. At $p$, $T^{p-1}\equiv1\bmod p^2$ since $a\ge3$ and $F_p(2)=0$. Raising to $p$ fixes the Teichmüller part of a unit in $\mathbb Z_p^\times$ and maps $1+p\mathbb Z_p$ onto $1+p^2\mathbb Z_p$ by the $p$-adic logarithm. The congruence therefore gives a $p$-th root at $p$. CRT realizes both finite precisions with one positive integer prime to $2pvz$. These local roots leave the global condition $T=x^p$ open.

The [earlier diagonal exclusion](SingleFreyPrime.md) used a pure power of two. The present tests allow arbitrary odd parts subject to the stated power and primitivity conditions. The [Lean certificates](ThreePowers.lean) check the prime-square unit implication, cofactor multiplicities away from $2,p$, the reciprocal-order inequality and the non-Wieferich test for all primes $5\le p<350$. The reciprocity, cyclotomic descent and local lifting arguments are written proofs.

Run the full Lean check from this checkout with

~~~sh
ssh len 'cd /opt/lean/mathlib && export PATH=/opt/lean/bin:$PATH && lake env lean -j1 --stdin' < ThreePowers.lean
~~~
