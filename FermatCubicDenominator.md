# The marked denominator on the Fermat cubic

Let $X+Y=H$ be a positive primitive Beal equality. Write $M=XYH=nt^3$ with $n>0$ cube-free. The three marked points on $E'_n:y^2=x^3+16n^2$ have **one** image on $F_n:u^3+v^3=n$. A marked translate lifts through the dual isogeny exactly when the two terms in its descent class are themselves cubes. In that case the common image is a triple of a rational point. At this index Reynolds's necessary divisibility always holds for any perfect-power denominator as soon as his hypotheses apply. These conclusions allow every reduced label, placement and multiplicity.

The exceptional twists cannot arise. For $n=1$ all terms are cubes by pairwise coprimality. For $n=2$ the odd terms are cubes and the even term is twice a cube. After signing, Fermat's theorem for cubes and Darmon–Merel on $a^3+b^3=2c^3$ leave only $1+1=2$ in the latter case, whose even term has no admissible exponent. For $n>2$, $F_n(\mathbb Q)$ is torsion-free. We use $[1:-1:0]$ as its identity and $W(R)$ for the positive reduced common affine denominator. [Exceptional cases](PrimitiveCubicPoint.md#rational-halving-at-least-height) · [Dasgupta–Voight, §1.1](https://sites.math.duke.edu/~dasgupta/papers/clay.pdf#page=1)

## The forward denominator

Put $G=X^2+XY+Y^2$, $N=(X-Y)(2X+Y)(X+2Y)$, $U=(N+9M)/2$, $V=(N-9M)/2$. In particular $U=X^3+6X^2Y+3XY^2-Y^3$ and $V=U-9M$. Let $\phi:E'_n\to F_n$ have kernel $\{O,\pm T\}$ with $T=(0,4n)$. Substitution of $P=(-4XY/t^2,4XY(X-Y)/t^3)$ into the isogeny gives $(\xi,\eta)=(4G/t^2,4N/t^3)$ on $\eta^2=\xi^3-432n^2$. The inverse plane coordinates are $(36n+\eta,36n-\eta)/(6\xi)$. Thus $\phi(P)=\phi(P+T)=\phi(P-T)$ is the affine nontorsion point

$$
 R=\left(\frac{U}{3tG},\frac{-V}{3tG}\right),\qquad
 W(R)=\begin{cases}3tG&3\mid M,\\ tG/3&3\nmid M.\end{cases} \tag{1}
$$

Exchanging $X,Y$ exchanges the plane coordinates. The polynomials satisfy $U^3-V^3=27MG^3$. [Isogeny formulas, Definition 1.3](https://arxiv.org/pdf/0903.4963#page=4) · [Polynomial identities](ThreePowers.lean)

At primes of $X,Y,H$ the respective residues of $U$ are $-Y^3,X^3,-X^3$, all units. Since $U-V=9M$, common content divides 9. The same substitutions give $\gcd(G,M)=1$, and $G$ is odd. If $3\mid M$ there is no cancellation. Otherwise $X=Y+3k$ with $3\nmid Y$. Then $G=3(Y^2+3kY+3k^2)$ and $N=27k(Y+2k)(Y+k)$. Both numerators and the denominator have exact valuation two at 3. This proves (1), with no cancellation at 2.

Set $G_0=G/\gcd(3,G)$. It is coprime to $6M$ and exceeds one except at $X=Y=1$. Every prime dividing $G_0$ is $1\bmod3$, since $X/Y$ has order three there. Thus $W(R)=G_0\,t\,3^{[3\mid M]}$ has an entire factor away from the original terms. For a prime exponent $\ell$, the exact test for $W(R)$ to be an $\ell$th power is that $G_0$ is an $\ell$th power and

$$
 \ell\ \bigm|\ \lfloor v_j(M)/3\rfloor+[j=3]\qquad\text{at every prime }j\mid M. \tag{2}
$$

In particular, if a term is a $p$th power for $p\ge5$ prime, $W(R)$ can carry that exponent only if this term is also a cube and is prime to 3. Indeed at each of its primes $j$, (2) requires $v_j(n)\equiv3[j=3]\bmod p$, with $v_j(n)\in\{0,1,2\}$. For a fourth power, the square test at its primes instead requires $v_j(n)\equiv[j=3]\bmod2$. For a cube to pass its own label at its primes one needs $v_j(M)\equiv-3[j=3]\bmod9$. All remaining primes in (2) and $G_0$ must still pass. In particular $v_2(W(R))=\lfloor v_2(M)/3\rfloor$ and $3\mid W(R)$ exactly when $3\mid M$.

## The rational lift and its index

Write $\psi$ for the dual of $\phi$. The descent homomorphism with kernel $\psi(F_n(\mathbb Q))$ takes $P$ to $[XY^2]=[X/Y]$ and $T$ to $[1/(8n)]$ modulo rational cubes. Therefore the classes of $P,P+T,P-T$ are respectively $[X/Y],[Y/H],[H/X]$. For coprime terms a ratio is a rational cube exactly when both terms are integer cubes. The two-cube case gives exactly one liftable translate, with a unique rational lift since the nonidentity elements of $\ker\psi$ are defined over $\mathbb Q(\sqrt{-3})$. It also gives the exact criterion $R\in 3F_n(\mathbb Q)$, because $\phi\psi=[3]$ and $\ker\phi=\langle T\rangle$. [Cohen–Pazuki, Proposition 1.4](https://arxiv.org/pdf/0903.4963#page=4) · [Marked descent class](CubicSupport.md)

Sign the two cubes so that $a^3+b^3=D>0$ is the remaining term, and write $D=nc^3$. Primitivity gives $\gcd(a,b)=\gcd(ab,c)=1$ and $t=|ab|c$. Up to exchanging coordinates the lift is $Q=(a/c,b/c)$, with $W(Q)=c$. Indeed the dual on plane coordinates is $\psi(u,v)=(-4uv,4(u^3-v^3))$. This follows by substituting $\xi=12(u^2-uv+v^2)$ and $\eta=36(u-v)(u^2-uv+v^2)$ into the dual formula. Its marked ratio $(y-4n)/(8n)=-b^3/D$ recovers the required translate up to negation, including when a cube was the original right side. Thus $R=[3]Q$ up to sign, with $Q$ nontorsion. [Marked ratios](PrimitiveCubicPoint.md#denominators-and-height) · [Dual-coordinate identities](ThreePowers.lean)

If $D=Z^h$, $c=\prod_{j\mid Z}j^{\lfloor h v_j(Z)/3\rfloor}$. In particular $6\mid c$ exactly when $6\mid Z$ for $h\ge3$. When $h\ge5$ is prime, neither $c$ nor $W(R)$ can be an $h$th power: $n>2$ has a nonzero valuation below three and $3v_j(c)=h v_j(Z)-v_j(n)$, and (2) applies to the noncube $D$. For $h=4$, $c$ is square precisely when $n$ is square. If $Z$ is squarefree, $c=Z^{\lfloor h/3\rfloor}$ can retain a proper power, at index one in the sequence generated by $Q$.

The reduction hypothesis on this $Q$ is also decidable from the factors. For $j>3$ the displayed Weierstrass model is minimal since at $j\mid n$ its discriminant valuation is $4v_j(n)<12$, and elsewhere it is good. Write $D=(a+b)J$ with $J=a^2-ab+b^2$. The factors are coprime away from 3. At a prime $j>3$ of $n$ the Weierstrass coordinates of $Q$ are $12nc/(a+b),36n(a-b)/(a+b)$. If $j\mid a+b$, the abscissa has valuation $-2v_j(c)$, giving a unit or reduction at infinity. If $j\mid J$, both coordinates reduce to zero, the singular point. Hence $Q$ satisfies the nonsingularity condition exactly when every $j>3$ dividing $n$ divides $a+b$. Triple points have nonsingular reduction at all such primes, as proved in Reynolds's proof of Theorem 1.3. This gives the same test for his disjunction of hypotheses. [Reynolds, proof of Theorem 1.3](https://arxiv.org/pdf/1102.2793#page=7)

**A restriction using the third power.** In this lift $D=Z^h$ is the noncube, so the reduced label $h$ is prime to three. The condition on $Q$ is equivalent to

$$
 J=3^\delta L^{3h},\qquad \delta=[3\mid D],\qquad L>1 .
$$

Indeed $J$ is odd, and $J=(a+b)^2-3ab$ has valuation one at 3 if $3\mid D$ and zero otherwise. At $j>3$ dividing $J$, coprimality gives $v_j(J)=h v_j(Z)$. Nonsingularity requires $j\nmid n$, equivalently $3\mid v_j(Z)$. Every such $j$ is $1\bmod3$ since $a/b$ has order six modulo $j$. There must be at least one: $J\le3$ gives $a^2+b^2\le6$, whence the only positive $D$ with nonzero coprime roots are 2 and 9 in that range. Neither has a reduced-power presentation. It follows that **a squarefree $Z$, or any $Z$ with no prime $j\equiv1\bmod3$ of positive multiplicity divisible by three, makes the lift singular at a prime greater than three.** It can neither generate a Reynolds sequence satisfying Theorem 1.3 nor be a multiple of such a generator, since nonsingular reduction defines a subgroup. This also treats the squarefree case where $c$ really is a power.

## Where Reynolds gives a restriction

Write $W_m=W([m]S)$ for a rational nontorsion $S$. If $2\mid W_1$, Reynolds's Lemma 2.1 gives $v_2(W_m)=v_2(W_1)+v_2(m)$. For the supplied index $m=3$, whenever $W_3$ is an $\ell$th power, $\ell\mid v_2(W_1)$ already. Thus even with $6\mid W_1$ and nonsingular reduction the required violation in Theorem 1.3 is impossible. More generally, a violation requires $\ell\nmid v_2(m)$ and hence an **even** index. [Reynolds, Theorem 1.3 and Lemma 2.1](https://arxiv.org/pdf/1102.2793#page=2)

For $k$ prime to three, $R\in kF_n(\mathbb Q)$ exactly when $P\in kE'_n(\mathbb Q)$. Apply $\psi$ to get $3P\in kE'_n(\mathbb Q)$ and use Bézout. The converse follows by applying $\phi$. An even index for the backward lift also forces a half of its marked translate under $\psi$; translation by $T$ preserves halving. In particular the established least-height no-half results, including a fourth power anywhere, rule out that index. With two squarefree nonunit bases of labels prime to three, the existing primitivity theorem excludes all prime indices other than three for $R$, and the absence of two actual cubes excludes three. In this family $R$ is itself indivisible. [Indivisibility](PrimitiveCubicPoint.md#removing-balance) · [No-half cases](PrimitiveCubicPoint.md#the-shared-gap-for-an-even-power-of-prime-exponent)

There is a concrete consequence **if a half is independently supplied**. Normalize it up to marked translation and sign as the point $P_0$ of a primitive positive sum, and let $M_0$ be the product of its terms. Then $S=\phi(P_0)$ is the unique half of $R$ up to the chosen sign. By (1), $6\mid W(S)$ exactly when $24\mid M_0$. At every $j>3$ dividing $n$ its abscissa is $4G(P_0)/t_0^2$ with unit numerator, so $S$ has nonsingular reduction. If $24\mid M_0$, Theorem 1.3 implies **$W(R)$ is no proper power**, since any prime exponent would divide the consecutive integers $v_2(W(S))$ and $v_2(W([2]S))$. If $24\nmid M_0$, every presentation $R=[2k]S'$ has $W(S')\mid W([k]S')=W(S)$, so none has $6\mid W(S')$. The even-index test thereby constrains the entire factor in (1) on the indicated half branch. The outstanding implication would force a suitable half and all the valuations in (2), including those of $G_0$, from a genuine equality. Fixed-sequence finiteness leaves one point per varying twist possible. No primitive Beal equality is eliminated by this transfer. [Normalization of a half](PrimitiveCubicPoint.md#rational-halving-at-least-height) · [Denominator divisibility, Proposition 2.2](https://arxiv.org/pdf/1102.2793#page=3)

For an exact check, on $F_{35}$ the point $Q=[3](2,3)=(8693/18162,59347/18162)$ supplies the two cubes $8693^3,59347^3$. Both reduction hypotheses hold and $6\mid W_1$. Direct tripling gives $v_2(W_3)=v_2(W_1)=1$. The sum of the cubes is $35\cdot18162^3$, with valuation one at 5, so this is a control with two exact powers. The replay also verifies (1) on every primitive sum with $X<Y$ and $H\le72$ by rational point addition at all three translates. [Exact replay](verify_fermat_cubic_denominator.py)
