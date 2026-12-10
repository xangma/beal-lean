# A common exponent forced by the primes of the right base

Let $A^r+B^s=C^u$ be a positive primitive equality, with $A,B>1$ and $r,s,u\ge3$. At every odd prime $p\mid C$, project the residues of $A,B$ to the odd-order component of $\mathbb F_p^\times$. In the product over these primes let $a,b$ be the two resulting elements, $H=\langle a,b\rangle$, and $d=|H|/\exp(H)$. For the trivial group take $\exp(H)=1$. Write $\omega$ for the number of distinct prime factors and $\tau$ for the number of positive divisors.

**The two necessary divisibilities give a bound on the actual right base**
$$
 d\mid r,\qquad d\mid s,\qquad \tau(d)\le\omega(C).
$$
More precisely, for every odd $D\mid\gcd(r,s)$, each divisor $k>1$ of $D$ needs a different prime $p_k\mid C$ with $2k\mid p_k-1$. At least one further prime divides $C$. These tests allow arbitrary multiplicities and arbitrarily large prime divisors in all three bases.

**Proof.** Projecting kills the sign, so $a^r=b^s$. Put $g=\gcd(r,s)$. The primitive vector $(r/g,-s/g)$ extends to an integral basis of $\mathbb Z^2$. Its image $v$ in $H$ has order dividing $g$, and $H/\langle v\rangle$ is cyclic. The order of this quotient divides $\exp(H)$, so $|H|$ divides $\operatorname{ord}(v)\exp(H)$, as required.

Write $X=A^{r/D},Y=B^{s/D}$. The coprime integers $X,Y$ exceed one and differ. For each $k>1$ dividing $D$, apply the Bang–Zsigmondy theorem to $\max(X,Y)^{2k}-\min(X,Y)^{2k}$. Its primitive prime has $\operatorname{ord}_{p_k}(X/Y)=2k$. Both exceptions are absent since $2k>2$ and $\min(X,Y)>1$. As $D/k$ is odd, $p_k$ divides $X^D+Y^D=C^u$. The different orders distinguish these primes. Any prime of $X+Y$ divides $C$ and gives order at most two. Taking $D=d$ gives the bound. [Zsigmondy, *Zur Theorie der Potenzreste*](https://zenodo.org/records/2131326)

For $D=h^k$ with $h$ an odd prime, there is a separate elementary proof in Lean. At every step the prime divisors of $x+y$ form a strict subset of those of $x^h+y^h$. Indeed the quotient exceeds $h$ since $h<2^{h-1}$ and $x,y\ge2$. Among primes dividing $x+y$ only $h$ can divide the quotient, and it does so at most once. Induction from the prime divisors of $X+Y$ gives $k+1\le\omega(C)$. This includes $h\mid C$. A formal corollary uses two divisors $p,q$ of $C$ and even integers $i,j$. If $A^i\bmod p$ has order $h^k$, $(B^i)^{h^k}=1\bmod p$, $A^j=1\bmod q$ and $B^j\bmod q$ has order $h^k$, the same bound follows directly. The test at $q$ forces $h^k\mid s$, which makes the test at $p$ force $h^k\mid r$. [Lean prime-count theorems](../lean/Beal.lean)

There is also an exact descent. For an odd prime $h\mid\gcd(r,s)$ use $D=h$, set $L=X+Y$, and let $Q=(X^h+Y^h)/L$. At $p\mid L$, reduction of the alternating sum for $Q$ gives $Q\equiv hX^{h-1}\bmod p$. If $h\mid C$, Fermat's congruence gives $h\mid L$, and lifting the exponent gives $v_h(Q)=1$. Unique factorization therefore gives positive integers $W,Z$ as follows.

| Condition | $L$ | $Q$ | $C$ |
| --- | --- | --- | --- |
| $h\nmid C$ | $W^u$ | $Z^u$ | $WZ$, with $\gcd(W,Z)=1$ |
| $h\mid C$ | $h^{u-1}W^u$ | $hZ^u$ | $hWZ$, with $\gcd(hW,Z)=1$ |

Both factors exceed one. In the first row $W<C$. If $r/h,s/h\ge3$, this gives a smaller primitive equation with the same left bases and right exponent. For reduced left exponents (4 or odd primes), a nontrivial $d$ forces $r=s=d$ an odd prime. Then some prime of $C$ must divide $A+B$, and the table applies with $L=A+B$. An actual power in a base contributes its exponent too. For $A=U^\alpha,B=V^\beta$ one can apply the argument to $U,V$ and effective exponents $\alpha r,\beta s$. [Lean proofs of the first row, the order test and the required linear factor](../lean/Beal.lean)

**An all-exponent family with unbounded right support.** Fix any $k\ge2$, any odd prime $h$, any depth $v\ge1$, and put $n=h^k$. Choose $C$ with exactly $k$ distinct prime factors, including two primes $p,q\equiv1\bmod n$. Prescribe $(A,B)=(-\zeta,1)$ modulo $p^{v v_p(C)}$ and $(-1,\xi)$ modulo $q^{v v_q(C)}$, with $\zeta,\xi$ of order $n$. At every other prime power exactly dividing $C^v$ prescribe $(-1,1)$. The orders still equal $n$ modulo $p,q$. Hence the odd-order components force $n\mid r,s$ in any equality, which would require at least $k+1$ distinct primes in $C$. Yet $C^v\mid A^n+B^n$. All three bases can be squarefree. With odd $C$ take $A$ twice a prime and $B$ an odd prime by Dirichlet. With even $C$ (here $k\ge3$) take distinct odd primes $A,B$. No specified odd prime must divide any of the bases. The same construction allows arbitrary positive valuations in $C$.

## An exclusion that reaches three distinct reduced exponents

Fix any distinct odd primes $R,h$ and an integer $u_0\ge3$, which can be a third distinct prime. Choose an odd prime $t\ne h$ with $t\nmid R-h$, and distinct primes $p\equiv1\bmod ht$ and $q\equiv1\bmod h$. In the units modulo $p^{u_0}$ take $\eta,\zeta$ of orders $t,h$. Take $\xi$ of order $h$ modulo $q^{u_0}$. The prime divisors $p,q$ differ from the indicated orders, so reduction modulo the underlying prime preserves those orders. Choose positive coprime $U,B>1$ by the congruences

| Modulus | $U$ | $B$ |
| --- | --- | --- |
| $p^{u_0}$ | $-\eta\zeta$ | $\eta^R$ |
| $q^{u_0}$ | $-1$ | $\xi$ |

Set $A=U^h,C=pq$. The Chinese remainder theorem and Dirichlet's theorem allow $U$ to be twice a prime and $B$ to be a distinct odd prime. All the odd base primes can be arbitrarily large. Then
$$
 C^{u_0}\mid A^R+B^h,\qquad
 A^r+B^s\ne C^u\quad \text{for every reduced } r,s \text{ and every }u\ge1.
$$
The divisibility follows by raising the displayed units to the indicated powers. For the exclusion, the order-$h$ component at $q$ forces $h\mid s$, hence $s=h$. The integer $U^r+B>1$ divides $(U^r)^h+B^h$, so in an equality at least one of $p,q$ divides $U^r+B$. At $q$ this is impossible since $\xi\ne\pm1$. At $p$ the order-$h$ and order-$t$ components require $h\mid r$ and $r\equiv R\bmod t$, respectively. The only possible reduced exponent divisible by $h$ is $h$ itself, contrary to $h\not\equiv R\bmod t$. This argument also works with arbitrary positive powers of $p,q$ in $C$ if the two congruence depths are increased accordingly. The sides may be interchanged on the left.

For $R=7,h=5,u_0=3,t=3,p=31,q=11$, take $U=2157211594$, $B=1117764607$. Modulo $31^3$ one may use $\eta=6287,\zeta=3414$, and modulo $11^3$ use $\xi=124$. Lean checks the full divisibility by $341^3$ and proves the exclusion for all reduced left exponents at these bases. The full-modulus example is a divisibility witness. In an actual equality each summand would also be smaller than $C^u$. [Lean certificate and general exclusion](../lean/Beal.lean)

## What the previous surviving sign permits

The earlier construction uses $A=3$, $B=73\ell_1\ell_2$, $C=2qc^2$, with $q,c,\ell_1,\ell_2$ varying primes. **Infinitely many of the bases realizing the surviving sign are excluded for every $r,s,u\ge3$, including unreduced exponents.** The earlier class identities and prescribed congruences still hold for their original prime-exponent witnesses. Here is how to select these bases for any fixed auxiliary modulus $m$ and depth $k_0$. [Previous construction and sign](JointOrientations.md#an-exclusion-for-every-exponent-while-both-ideal-tests-pass)

Choose a prime $h\ge5$ away from $6\cdot73m$ and put $n=h^3$. At the step selecting $q$, impose $q\equiv1\bmod n$ and require 3 to be a non-$h$th power there. Choose the two $\ell_i$ as before away from $h$. At the step selecting $c$, keep the sign-passing ideal class and its progression, and impose $c\equiv1\bmod n$, with 3 an $n$th power and $B$ a non-$h$th power there. Since $B\equiv-3\bmod q$, equality in the odd-order component at $q$ now forces $n\mid r-s$. At $c$, projection to the quotient by $n$th powers kills 3 and sends $B$ to an element of order $n$. Thus $n\mid s,r$. The divisors $h,h^2,h^3$ require three distinct odd primes in $C$. Only $q,c$ are available.

**Simultaneous prime choices.** Write $K=\mathbb Q(\mu_n)$. At $q$ use $E=K(3^{1/n})$, and at $c$ use $E=K(3^{1/n},B^{1/n})$. The Kummer group $V=\operatorname{Gal}(E/K)$ is respectively $(\mathbb Z/n)$ or $(\mathbb Z/n)^2$, by valuations at the unramified primes over 3 and 73. The prescribed elements of $V$ act on the displayed radicals with coordinates $1$ at $q$ and $(0,1)$ at $c$, additively relative to a primitive root of unity. These prescriptions persist on Frobenius conjugacy classes.

Let $P_0$ be the pre-existing field used at that step. At $q$ it is cyclotomic. At $c$ it is a compositum of a cyclotomic field and the ordinary Hilbert class field of $\mathbb Q(\sqrt{-3B})$. It is unramified at $h$, whereas $h$ is totally ramified in $K$, so $P_0\cap K=\mathbb Q$. In $P=P_0K$, every Galois element acts on the commutator subgroup by identity or inversion. Indeed the cyclotomic projection of the commutator subgroup is trivial, and its remaining projection lies in the abelian ideal class group, on which quadratic conjugation acts by inversion.

In $E$ the commutator subgroup is $V$. The cyclotomic action contains inversion, and multiplication by two is invertible on $V$. In any common Galois quotient corresponding to $E\cap P$, a lift of the cyclotomic automorphism $2\bmod n$ acts as multiplication by two on the image of $V$. From $P$ this action must be identity or inversion. Both $2-1$ and $2+1$ are units modulo $h$, so that image is trivial. Thus $E\cap P=K$. An automorphism of $P_0$ giving the old conditions extends by identity on $K$, and now combines with the stated Kummer element. Chebotarev supplies infinitely many primes at each selection. [Kummer theory, Milne §5](https://www.jmilne.org/math/CourseNotes/FT.pdf) · [Chebotarev, Milne](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

These bases can pass the full right-power divisibility with a different choice of exponents. Fix any odd prime $u_0$ and take $k_0\ge u_0$. The construction gives $B\equiv-3\bmod 2^{u_0}q^{u_0}$. Its prime $c\equiv3\bmod4$ satisfies $(-3B/c)=1$. For the odd integer $w=c^{2u_0-1}(c-1)/2$, the powers of $3$ and $-B$ agree modulo $c^{2u_0}$ because they have the same quadratic character. Thus $C^{u_0}\mid3^w+B^w$ on these globally excluded bases. The distinct prime exponents that realize the old ideal and sign tests need not equal these witnesses.

## Where the test stops

If the effective left exponents are coprime, $H$ must be cyclic and the factorization above supplies only the factor indexed by $1$. This includes pairwise distinct reduced exponents when neither base contributes a common odd power. Even right bases and nonsquarefree bases are covered by the general bound. A left exponent 4 prevents an odd common divisor of the two displayed reduced exponents. A right exponent 4 has no effect on the proof. With a common odd prime only between a left exponent and the right exponent, one instead factors a difference of powers. Its linear factor can equal one, so the additional prime for $k=1$ in the sum argument cannot be asserted in that placement.

For example, fix coprime reduced $r,s$, ordering them so $r$ is odd. For any $C>1$, any depth $v$ and any unit $z\bmod C^v$, prescribe $A\equiv-z^s,\ B\equiv z^r\bmod C^v$. Then $C^v\mid A^r+B^s$ and the two odd projections generate a cyclic group. As above $A,B$ can be coprime squarefree bases, with the required parity. Thus the common odd factor can be absent even at arbitrary depth and with unbounded right support. A further obstruction in this case has to extract information from the sum away from the primes of $C$, or from its global size.

There is an exact check on what a single remaining prime $c$ can supply in the old sign family. Fix $B,s$ and the prescribed progression $r\equiv1\bmod M$ there, with $s$ odd prime and $c\nmid 3BM$. Set $x=3$, $y=(-B)^s$. At this fixed odd $c$, arbitrarily large distinct prime exponents $r,u$ in their old progressions can satisfy $c^{2u}\mid3^r+B^s$ exactly when
$$
 \operatorname{ord}_c(x)=\operatorname{ord}_c(y)=N,\qquad
 (y/x)^{N/\gcd(N,M)}=1\bmod c,\qquad
 v_c(x^N-1)=v_c(y^N-1).
$$
Indeed, at $c^j$ either order becomes $N c^{\max(0,j-v_c(z^N-1))}$ for $z=x,y$. Equal orders in the cyclic unit group give $y=x^e$ with $e$ coprime to that order. The middle test is precisely compatibility with $r\equiv1\bmod M$ because $c\nmid M$. Choose $u$ first and apply Dirichlet to choose $r$ at depth $2u$. Conversely, unbounded primes $r$ eventually avoid every prime of $c(c-1)$, so they preserve orders, giving all three conditions as the depths grow. Schinzel and Wójcik prove equal orders at infinitely many unrestricted primes. The prescribed class, progression and lifting valuations still have to hold at the same prime here. Even their simultaneous occurrence would establish a congruence, leaving the integer equality open. [Schinzel and Wójcik](https://doi.org/10.1017/S0305004100070912)

The general invariant-factor bound, primitive divisors for arbitrary odd $D$, infinite prime constructions and fixed-$c$ criterion are proved here in writing. Lean checks the prime count for every $h^k$, its two-residue corollary, the coprime power split, the required prime of the linear factor, the two-prime exclusion for a powered base, and the numerical example with its universal quantifier over exponents. [Formal statements](../lean/Beal.lean)
