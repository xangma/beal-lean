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

The [earlier diagonal exclusion](SingleFreyPrime.md) used a pure power of two. The present tests allow arbitrary odd parts subject to the stated power and primitivity conditions. The [Lean certificates](../lean/ThreePowers.lean) check the prime-square unit implication, cofactor multiplicities away from $2,p$, the reciprocal-order inequality and the non-Wieferich test for all primes $5\le p<350$. The reciprocity, cyclotomic descent and local lifting arguments are written proofs.

Run the full Lean check from this checkout with

~~~sh
ssh len 'cd /opt/lean/mathlib && export PATH=/opt/lean/bin:$PATH && lake env lean -j1 --stdin' < ThreePowers.lean
~~~

## Using all labels on the same equality

Fix one primitive positive equality $X+Y=H$ and one reduced presentation of its three terms, at any height. Let $I$ be the set of distinct prime labels at least five, $V=XYH$, $E$ the unique even term, $w$ its label and $n=v_2(E)$. For $t\in I$ write $T_t=\{\ell\mid V:\ell\text{ odd prime},\ t\nmid v_\ell(V)\}$. Since $8\mid V$, every $T_t$ is nonempty. [Existence of a witness at each exponent](FreyDivisionFields.md#the-equality-supplies-a-transvection)

**Theorem.** Suppose $I\ne\varnothing$ and $T_t=\{t\}$ for every $t\in I$. At least one label $t\in I$ is Wieferich to base two, meaning $2^{t-1}\equiv1\bmod t^2$. For every non-Wieferich $p\in I$, we then have $p\mid E$, the even label $w\in I$ is Wieferich to base two, and

$$
w^{p-1}\equiv1\pmod{p^2},\qquad p^{w-1}\equiv1\pmod{w^2}.
$$

The same $w$ works for every such $p$. Its prime divides an odd term with label in $I\setminus\{w\}$. The two congruences already follow from $T_p=\{p\}$ and $T_w=\{w\}$ once the first condition has located $w$.

**The ideal for one label.** Suppose $T_t=\{t\}$ and let $M$ be the unique term divisible by $t$. Its label $h$ divides $v_t(M)$, so $h\ne t$ and $v_t(M)\ge3$. If $M=E$ or $t\mid n$, every valuation on both other terms is divisible by $t$. Isolating the positive $M$ gives $M=U^t+Z^t$ with nonzero coprime signed integer roots and $t\nmid UZ$. Oddness of $t$ permits this for either placement of $M$ in the original sum.

In $\mathbb Z[\zeta_t]$ one has

$$
(U+\zeta_t Z)=(1-\zeta_t)\,\mathfrak a^{\,t}.
$$

Indeed $\prod_{i=0}^{t-1}(U+\zeta_t^i Z)=M$. Away from $t$ the factors are pairwise coprime by subtraction and $\gcd(U,Z)=1$. At odd primes other than $t$ the multiplicities in $M$ are multiples of $t$. If $2\mid M$, both roots are odd and the quotient $M/(U+Z)$ is odd (its alternating sum has $t$ odd terms). Thus no prime above $2$ occurs in the displayed ideal. Finally $t\mid U+Z$ by Fermat, so $U+\zeta_t Z=(U+Z)+(\zeta_t-1)Z$ has valuation exactly one above $t$. The pair is nontrivial since $|U|=|Z|$ would give $M=0$ or $|M|=2$. This verifies the special ideal case of Gras–Quême, Corollary 2.15(ii). It gives $q^{\operatorname{ord}_t(q)}\equiv1\bmod t^2$, hence $q^{t-1}\equiv1\bmod t^2$, for **every prime $q\mid UZ$**. Darmon–Merel excludes $h=3,4$ since $M$ would be a cube or a square divisible by $t$ in this primitive signed equation. The cube case uses the modularity theorem over $\mathbb Q$. [Gras–Quême, Corollary 2.15](https://www.numdam.org/item/10.5802/pmb.a-146.pdf#page=10) · [Darmon–Merel, Main Theorem, parts 2–3](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf#page=2) · [Breuil–Conrad–Diamond–Taylor, Theorem A](https://math.stanford.edu/~conrad/papers/tswfinal.pdf)

If $M\ne E$, write $M=x^t+2^n y^t$ with $x,y$ signed units at $t$. Modulo $t^2$, $2^n\equiv(-x/y)^t$. Raising to $t-1$ gives $nF_t(2)=0\bmod t$. For non-Wieferich $t$ this forces $t\mid n$, so the ideal argument applies with $2\mid UZ$ and gives $F_t(2)=0$, a contradiction. Thus a non-Wieferich singleton puts $t$ in $E$, forces its label $h$ into $I\setminus\{t\}$, and gives $F_t(q)=0$ for every prime on the two odd terms. Maximality was used in the earlier theorem solely to write $h<t$ from $h\ne t$. The root extraction, including $\gcd(h,t)=1$, and the reciprocity and square/cube arguments work in either order. [Single-label normalization](#signed-normalization-and-reciprocity)

**Change of designation.** Apply the last conclusion to $t=p$, so $M=E=b^w$. Now $T_w=\{w\}$ gives $w\mid V$ and $w\nmid v_w(V)$. Since $v_w(E)=w\,v_w(b)$, primitivity puts $w$ on an odd term $M_w$. It therefore divides one of the odd roots at designation $p$, proving $F_p(w)=0$. At designation $w$, the same even term gives $w\mid n$. Isolating $M_w$ gives the special ideal above in $\mathbb Q(\zeta_w)$, with one outside root equal to $\pm b$. Both $2$ and $p$ divide $b$. Reciprocity gives $F_w(2)=F_w(p)=0$, and Darmon–Merel gives the asserted label restriction on $M_w$. If every label in $I$ was already Wieferich to base two, the first assertion follows from $I\ne\varnothing$.

**Coverage.** With no Wieferich label, some $T_p$ contains an odd prime different from $p$. In a mixed presentation a distinct witness also follows if the even label is unsuitable or either mutual congruence fails for any non-Wieferich $p$. If the even label is $3$ or $4$, **each** non-Wieferich $p$ supplies a distinct witness. If the even label is itself a non-Wieferich $w\ge5$, $T_w$ supplies one. Repeated labels count once and a term carrying prime $t$ with $t\nmid v_t(V)$ can never have label $t$.

With only Wieferich labels in $I$, the even-label argument still applies whenever $w\in I$. A singleton $T_w$ requires a different eligible label on $M_w$, and $F_w(q)=0$ for all primes $q\mid E$. The earlier coefficient test also excludes this singleton if $C(w)$ holds. Indeed $w\mid n$, the coefficient is $w^{v_w(M_w)}$, and its valuation is at least five by the label restriction. [Coefficient test](#the-coefficient-supported-on-2p) · [Bennett–Győry–Mignotte–Pintér, Theorem 4.2](https://doi.org/10.1017/S0010437X06002181)

If $w=3$ or $4$, every singleton prime $t$ must lie on an odd term of different label by the square/cube exclusion when $M=E$. If $t\mid n$ that odd label must also belong to $I$. If $t\nmid n$, the only possible position for label $t$ is the other odd term, and the even term has no integral $t$-th root. In particular, for $I=\{t\}$ with $t$ Wieferich, failure requires one occurrence of $t$, on an odd term, small labels $3$ or $4$ on both other terms, and $t$ dividing the other odd term with $t\nmid n$. These necessary conditions give no existence claim. With $I$ empty the four unordered signatures on $3,4$ are already excluded in every placement. [Small-signature proofs](FullConjecture.md#a-height-estimate-that-would-suffice)

For a bounded illustration, $1093$ is the only base-two Wieferich prime in $[5,1093]$. Every prime $5\le p<1093$ also has $p^{1092}\not\equiv1\bmod1093^2$. Thus for nonempty $I$ with $\max I\le1093$, the sole eligible-label set left by these two numerical tests is $\{1093\}$. Lean checks both finite statements and the valuation step locating $w$ and the primes in the even root. The special ideal, reciprocity application and signed square/cube exclusion have written proofs above. A distinct witness activates the forbidden-divisor theorem for a term carrying that label. Forcing an actual divisor of its base into the forbidden set remains open. [Lean certificates](../lean/ThreePowers.lean) · [Change of designation in the divisor theorem](FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor)

## Reciprocity between two singleton labels on one term

Suppose all three pair gcds of multiplicities above three exceed two. Let \(W\) be prime to six, \(U\) even and \(V\) the remaining odd term. Choose primes \(p,q,r\ge5\) from the edges \(WU,WV,UV\), respectively. They are distinct. If neither designation \(p,q\) on \(W\) has an odd witness different from itself, then
\[
 2^{p-1}\equiv q^{p-1}\equiv1\pmod{p^2},
 \qquad p^{q-1}\equiv1\pmod{q^2}.
\]
This holds at every height, including when \(p\nmid v_2(U)\). The earlier joint theorem assumed singleton sets for all eligible labels of a presentation. Here only the two indicated sets need be singletons. [Gcds and whole powers](../Results.md#two-whole-prime-exponents-on-a-term-prime-to-six)

Indeed \(T_p=\{p\},T_q=\{q\}\) give
\[
 U=2^n3^h q^{pr i}x^{pqr},\quad
 V=3^k p^{qr j}y^{pqr},\quad W=z^{pq},
\]
with \(hk=0,\ pq\mid h,k\), \(i,j\ge1\), and \(x,y,z\) prime to \(6pq\). The unique \(p\)-exception is on the odd term \(V\), so the single-label argument gives \(2^{p-1}\equiv1\bmod p^2\). Isolate \(U=A^q+B^q\), absorbing signs into \(A=\pm z^p,\ B=\pm3^{k/q}p^{rj}y^{pr}\). The roots are odd, coprime and units at \(q\), with \(q\mid A+B\). The special ideal \((A+\zeta_qB)=(1-\zeta_q)\mathfrak a^q\) follows as above. Away from \(q\) the conjugate factors are coprime, the nontrivial factors have no prime over two, and every other valuation is a multiple of \(q\). At \(1-\zeta_q\) the valuation is one. The nonunit roots have different absolute values. Gras–Quême, Corollary 2.15(ii), at \(p\mid B\) gives \(p^{q-1}\equiv1\bmod q^2\). [Primary statement](https://www.numdam.org/item/10.5802/pmb.a-146.pdf#page=10)

For the reverse congruence set \(\Phi=(A^q+B^q)/(A+B)>0\). Lifting the exponent gives \(v_q(\Phi)=1\). Every other prime of \(\Phi\) has order \(q\) on \(-A/B\), by the homogeneous cyclotomic identity and \(\gcd(A,B)=1\). Thus none is 2 or 3, none divides \(A+B\), and none is \(p\mid B\). Its full valuation in \(U\) is a multiple of \(pqr\). Hence \(\Phi=qY^{pqr}\) and \(A+B=2^n3^h q^{pr i-1}D^{pqr}\), with \(D,Y>0\) coprime and \(DY=x\). Modulo \(|B|\), the cofactor is \(A^{q-1}\) and \(AY\) is a unit. Thus \(q\) is a \(p\)-th power of a unit modulo that entire root. In particular \(p^2\mid B\) gives
\[
 qY^{pqr}\equiv A^{q-1}\pmod{p^2}.
\]
Since \(A\) is a signed \(p\)-th power, \(q\) is a \(p\)-th power of a unit there. Euler's theorem gives the assertion. When \(3\nmid V\), \(V\) is also prime to six. Failure at every such choice permits the same argument with \(V,W\) exchanged, and gives the two congruences modulo \(r^2\) and the reverse one modulo \(q^2\) with \(r\) in place of \(p\). With 3 on \(V\), the extra designation on \(V\) is unavailable. Simultaneous exceptions satisfying these congruences and the signed equation remain open. [Research record](../research/results/modular.md#mutual-congruences-for-two-singleton-edge-labels)
