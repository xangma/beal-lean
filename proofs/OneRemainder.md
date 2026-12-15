# One cube or fourth power outside a fixed set

[Question](../research/results/remainders.md#finiteness-from-one-cube-or-fourth-power-remainder) · [Finite branches](../research/results/remainders.md#one-controlled-remainder-and-a-bounded-companion) · [Paired forms](../research/results/remainders.md#paired-binary-forms-for-one-controlled-remainder) · [Missing primes](../research/results/remainders.md#missing-trace-primes-with-one-controlled-remainder)

Let $X+Y=H$ be any primitive equality in three positive nonunit powers. Each term can independently use any reduced label (4 or an odd prime) it actually admits. Write $e(W)$ for the least such label. Put $D=\operatorname{sf}(XYH)$ modulo squares, $P(D)$ its largest prime divisor with $P(1)=1$, and
$$
 P_j(W)=\max(\{1\}\cup\{\ell\text{ prime}:j\nmid v_\ell(W)\}),\qquad
 m(W)=\min(P_3(W),P_4(W)).
$$
Fix $L\ge5$ with $P(D)\le L$. Choose **one** term $I$ satisfying $m(I)\le L$, and call the companions $U,V$. This choice is an extra restriction. Use
$$
 d=4\ \text{if }P_4(I)\le L,\qquad d=6\ \text{otherwise}.
$$
Indeed primitivity makes every depth above $L$ even on every term. Thus $d$ divides every such depth on $I$. Allow either parity of $I$ and every height slot.

## When a companion supplies a bound

**Proved.** At fixed $L$ and any fixed $B$, there are only finitely many heights with $\min(e(U),e(V))\le B$. This holds in particular when either companion has an odd prime divisor at most $B$ for $d=4$, or a prime in $[5,B]$ for $d=6$, with the label bound then replaced by $F(\max(L,B))$.

For the divisor assertion put $I$ first and the remaining term second in the [quartic or mixed estimate](MedianTarget.md#the-even-target). The square coefficient costs at most $P(D)$, so the indicated divisor suffices, with [the explicit function $F$](OddQuarticExponents.md#exponents-on-both-odd-terms-from-the-fourth-power-free-part). This includes even targets. In the mixed estimate 3 is retained when it divides the target, and 2 is retained on an even target in both comparisons. Neither gives the missing removed prime in those cases.

For the label assertion there are two cases.

* A whole fourth power **anywhere** gives [finiteness at fixed $L$](RemainderMedian.md#a-whole-fourth-power-gives-two-bounded-labels). This resolves the possible boundary $(4,4,2)$. With $d=6$ even the direct projection $(6,4,2)$ is strict.
* Otherwise let $r\le B$ be an odd prime label on a companion, say $U$. Use $(2r,d,2)$ on $U,I,V$. Writing $U=b^r$ gives $b=A u^2$, $A=\operatorname{sf}(U)$, so $U=A^r u^{2r}$. The reciprocal sum is at most $1/6+1/4+1/2=11/12$.

The last case uses at most $3\pi(B)(d+2)^{\pi(L)}$ signed equations for a given $d$, with $\pi$ the prime counting function. Each prime through $L$ has the zero choice or one nonzero coefficient depth on just one term, with respectively $1,d-1,1$ options. There are three height slots, with the height negative in the zero sum. Roots divide their own terms, hence are pairwise coprime even at coefficient primes. Unit roots are allowed. A fixed positive ratio determines its coprime coordinates. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3) and [properness on p. 518](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=6) give finiteness as in [the prior projection](RemainderMedian.md#a-finite-list-of-proper-equations). This proof gives no effective height cutoff.

## What must escape together

On any sequence in the setting with $H\to\infty$, **both** $e(U),e(V)$ tend to infinity. So do both least eligible prime divisors, with absence read as infinity. In fact each companion has primes above three eventually. By [the median finiteness theorem](RemainderMedian.md#consequences-for-unbounded-heights) $m(U),m(V)\to\infty$ since $m(I)\le L$. This also makes $I$ the unique controlled term eventually. If $d=6$ and $P_4(I)$ is bounded on a subsequence, use the quartic argument at the enlarged cutoff there.

For an exact reduction discard the finitely many heights covered by a whole fourth power or by $\min(e(U),e(V))\le F(L)$. Choose $U$ odd, and set
$$
 U=A x^2,\qquad V=B y^2,\qquad I=C z^d,
$$
where $A,B$ are squarefree (now $B$ denotes a coefficient), $C$ is $d$th-power-free and supported through $L$, and the coordinates are positive. With $\delta,\sigma$ as below the same equation is
$$
                 A x^2-\delta B y^2=\sigma C z^d.                   \tag{1}
$$

| Height | $\delta$ | $\sigma$ |
|---|---:|---:|
| $I$ | $-1$ | $1$ |
| $U$ | $1$ | $1$ |
| $V$ | $1$ | $-1$ |

The absence of eligible primes through $L$ gives
$$
 A\text{ odd},\qquad (A,B)=1,\qquad AB\mid
 \begin{cases}2 & d=4,\\6 & d=6.\end{cases}                          \tag{2}
$$
In particular all primes of $D$ above three lie on $I$. For $d=4$ this holds even at 3. If $I$ is even, $8\mid I$ and the possible residues of $U,V$ modulo eight are 1 and 3, at most one 3. Thus $A=B=1$, $\delta=1$ and $I$ is their difference. If $I$ is odd, $V$ is even and $C\equiv\sigma A\bmod8$. Every odd prime dividing $I$ sees $\delta AB$ as a nonzero square by (1) and coprimality.

The exact conditions still required on (1) include
$$
 x=A^{(r-1)/2}a^r,\qquad y=B^{(s-1)/2}b^s,\qquad
 f\mid v_\ell(C)+d\,v_\ell(z)\quad\text{for every prime }\ell .     \tag{3}
$$
Here $r,s$ are the actual least labels on $U,V$, both prime and above $F(L)$, and $f$ is any actual odd prime label on $I$. There is no distinctness assumption. The first identity follows by writing the base as $A a^2$, the second likewise. The third retains the full power on $I$, including 2 and 3. If $f\nmid d$, every prime outside $C$ has depth in $z$ divisible by $f$, and each prime of $C$ has a single required depth class modulo $f$ in $z$. For $f=3,d=6$ the sole requirement is that $C$ be a cube. A small label on $I$ itself does not supply the label on a different term needed in the finite projection.

## A finite list of pairs of binary forms

For the rest of the question one can give a finite list **independent of $r,s,f$**. For each fixed $L$ it suffices to test
$$
 x=F_1(M,N),\quad y=F_2(M,N),\quad z=|R(M,N)|,\qquad (M,N)=1,
$$
where $F_1,F_2$ are rational binary forms of degree $d$ and $R$ is an integral quadratic form. The identity
$$
          A F_1^2-\delta B F_2^2=\sigma C R^d                       \tag{4}
$$
holds as a polynomial identity. The tests (3) use **one and the same pair** $(M,N)$. Here is a construction giving both necessity and recovery.

### Rational factors

If $\delta AB=1$ then $A=B=\delta=1$. Let $h=2$ for $I$ even and $h=1$ otherwise. Then
$$
 j=(x+y)/h,\qquad k=|x-y|/h,\qquad j>k>0,\qquad I=h^2jk.
$$
These integers are coprime. An odd common prime divides both $x,y$. At 2 the factors are both odd when $h=1$ and of opposite parities when $h=2$. Write $j=c_+ M^d,k=c_-N^d$ with $d$th-power-free $c_\pm$ supported through $L$ and positive coprime $M,N$. Take
$$
 F_1=h(j+\sigma k)/2,\qquad F_2=h(j-\sigma k)/2,\qquad
 h^2c_+c_-=C c_0^d,\qquad R=c_0 MN.
$$
Here $j,k$ denote the indicated monomials in the forms. The factor $c_0$ retains any carry at 2. When $h=1$, the power on $I$ makes both $j,k$ whole $f$th powers. When $h=2$ the odd and even factors $J,K$ among $j,k$, in either order, must have
$$
 J=v^f,\qquad K=2^{f-2}u^f,\qquad I=(2uv)^f .
$$
Indeed $2+v_2(K)$ is divisible by $f$, and away from 2 the support separates. These restrictions allow unit roots.

### Quadratic factors

Otherwise $t=\delta AB$ lies in $\{-1,\pm2,\pm3,\pm6\}$ and $I$ is odd by (2) and the parity argument following it. Work in the full ring of integers of $K=\mathbb Q(\rho)$ with $\rho^2=t$. Set
$$
 \theta=Ax+\rho y,\qquad N_{K/\mathbb Q}(\theta)=A\sigma C z^d.
$$
The norm is odd. Every prime of $I$ splits, including 3 if present. No place over such a prime divides both conjugates since the prime misses $2ABxy$. Exactly one prime ideal then occurs in $(\theta)$ with the full original depth. A prime of $A$ (only 3 is possible) ramifies and contributes depth one by the norm. No prime of $B$ occurs. Thus
$$
 (\theta)=\mathfrak a\mathfrak b^d,\qquad
 \mathrm N\mathfrak a=AC,\qquad\mathrm N\mathfrak b=z,
$$
by taking ideal exponents modulo $d$. The $d$th-power-free ideal $\mathfrak a$ lies over primes through $L$. Its support may meet that of $\mathfrak b$.

For these fields every ideal class has order dividing two. Indeed [Minkowski's bound, Theorems 14.18 and 14.20](https://math.mit.edu/classes/18.785/2021fa/LectureNotes14.pdf#page=7) gives an integral representative of norm at most $\sqrt{24}/2<3$ in the real fields. The primes above 2 there are ramified and principal by $\sqrt2,1+\sqrt3,2+\sqrt6$ respectively. In the imaginary fields other than $t=-6$ the bound is at most $2\sqrt8/\pi<2$. For $-6$ it is $2\sqrt{24}/\pi<4$, and the ramified primes above 2 and 3 have principal squares and product $(\rho)$.

Consequently $\mathfrak a$ is principal since $d$ is even. Make $\mathfrak b\mathfrak c=(\gamma)$ principal using $\mathfrak c=\mathcal O_K$ or, only at $t=-6$, $(2,\rho)$. Put $h_0=\mathrm N\mathfrak c=1$ or $2$, so $\mathfrak c^2=(h_0)$. We get
$$
 \theta=\alpha\gamma^d/h_0^{d/2},\qquad
 (\alpha)=\mathfrak a,\qquad N_{K/\mathbb Q}(\alpha)=\sigma AC.
$$
For each principal $\mathfrak a$ take a generator times representatives of the units modulo $d$th powers. Absorb the remaining unit power in $\gamma$ and retain the displayed norm sign. There are at most $2d$ choices by [Dirichlet's unit theorem, Theorem 15.12](https://math.mit.edu/classes/18.785/2019fa/LectureNotes15.pdf#page=8). The list is computable. In a real field find a unit of absolute first embedding $>1$ by enumeration, then the smallest such one by bounding both embeddings (their absolute product is one). Multiply any ideal generator by a unit to put its absolute first embedding between 1 and this fundamental unit. Its other embedding is then bounded by the ideal norm. In an imaginary field the norm bounds both immediately. This gives a finite principal-ideal test by lattice enumeration.

Take $\gamma=M\omega_1+N\omega_2$ in a basis of $\mathfrak c$, namely $1,\rho$ for the ring except $1,(1+\rho)/2$ at $t=-3$, and $2,\rho$ for the norm-two ideal used at $-6$. Set
$$
 A F_1+\rho F_2=\alpha\gamma^d/h_0^{d/2},\qquad
 R=N_{K/\mathbb Q}(\gamma)/h_0.
$$
Every coefficient of the right side in the first identity is integral over $\mathbb Z$ by $\mathfrak c^d=(h_0^{d/2})$. Thus $2AF_1,2F_2$ have integral coefficients, and $R$ does too by the displayed bases. Taking norms proves (4). If a rational prime $l$ divided both parameters then $\gamma\in l\mathfrak c$, so $\theta\in l^d\mathcal O_K$ and $l^d$ would divide both $2Ax$ and $2y$. This contradicts $(Ax,y)=1$ even at $l=2$.

### Recovery and scope

For each $d$ allow at most six pairs $A,B$ and three signs. There are at most $d^{2\pi(L)}$ choices of the ideal $\mathfrak a$ (hence of $C$) and at most $2\cdot 2d$ further choices per ideal. The rational case needs at most $2d^{2\pi(L)}$ choices for the same fixed $d,A,B$ and signs. Thus at most
$$
           72\left(4^{2\pi(L)+1}+6^{2\pi(L)+1}\right)
$$
pairs suffice, including spare choices. Keep the integral positive values $x,y,|R|$, with $j>k>0$ and the stipulated $h$ in the rational case. Require that $Ax^2,By^2,C|R|^d$ be pairwise coprime and greater than one, $U$ odd, and that the original rules for $d$, signs and coefficients hold. Impose (3), the least labels above $F(L)$ on the companions, and no whole fourth power. Then (4) gives exactly a primitive equality in the remaining range. Conversely every such equality is obtained. Fixed magnitudes give only finitely many parameters since in the rational case they fix $j,k$, and in the quadratic case $\theta$ fixes $\gamma^d$ for the chosen template.

Forgetting (3) leaves $(2,2,d)$ with reciprocal sum greater than one. Keeping just one varying companion index in the earlier projection leaves infinitely many signatures. There is also a specific obstacle to using a Klein form theorem directly on either $F_i$. Over $\overline{\mathbb Q}$ each becomes $\lambda Z^d+\mu W^d$ with $\lambda\mu\ne0$, using the two independent conjugate linear forms, or the two rational parameters. Vanishing of the fourth transvectant is invariant under this invertible linear change. [Bennett–Dahmen, equations (5)–(8)](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=8) require $12\lambda\mu=0$ in degree four or, from the last equation of (8), $50\lambda\mu=0$ in degree six. Neither individual form qualifies. This calculation concerns those two forms only.

## A control for missing target primes

Even at $D=2$ one cannot force a bounded odd prime onto **either** companion using just exact addition, the global power on $I$, the two square conditions and these local power tests. We adapt the [earlier missing-prime controls](MedianTarget.md#what-the-absence-of-small-primes-tests) to both degrees $d$, keeping both halves nonunit and the required remainder small.

Fix any cutoff $T\ge L$ and distinct primes $f,r,s>F(T)$. Test all primes through $T$ and all three labels. Let $n=df,\ \kappa=2^{f-2}$. Choose $u>0$ divisible by arbitrarily high powers of every tested prime, and divisible exactly once by one further prime $P>T$ outside the test. Take
$$
 J=v^n,\qquad K=\kappa u^n,\qquad
 I=4JK=(2(uv)^d)^f,\quad U=(J+K)^2,\quad V=(J-K)^2.
$$
Choose $v\equiv1\bmod u$ large enough that $J>K+1$. Then $I+V=U$ is primitive, since $J,K$ are coprime of opposite parity. We have $D=2$ and the maximal exponent on $I$ is exactly $f$ by the gcd of $v_2(I)=f(1+d v_2(u))$ and $v_P(I)=df$. In degree four $P_4(I)\le2$ and $P_3(I)>T$, and in degree six $P_3(I)\le2$ and $P_4(I)>T$. Both companions are arbitrarily close to 1 at every tested prime. In particular they are units and local $r$th and $s$th powers there, even at the characteristics by Hensel's inequality at 1 (choose depth greater than twice the derivative valuation).

We can simultaneously make both global companion exponents exactly two. The integers $u^n/\kappa+1,u^n/\kappa-1$ are coprime odd nonunits for $u$ sufficiently large. Pick a prime $Q_\pm$ of each respectively. They miss $u$ and $n$, since the odd primes of $n$ divide $u$. At $v=u^2$ the polynomial $v^n\pm\kappa u^n$ has a simple zero modulo $Q_\pm$. Choose a lift avoiding the unique zero modulo $Q_\pm^2$ for each, and combine both with $v\equiv1\bmod u$ by CRT. Thus $Q_\pm>T$ occur at exact depth two on the respective companions, giving $m(U),m(V)>T$ and preventing any genuine label there. There are arbitrarily large choices of $v$. The construction retains a single whole power of exponent greater than two. It **cannot** refute finiteness for the three-power problem.

## Remaining implication and checks

For arbitrary sequences of the original equalities with $H\to\infty$ and any choice of $I$ at each step,
$$
       \max\{P(D),m(I),\min(e(U),e(V))\}\longrightarrow\infty.
$$
The same holds with the last entry replaced by the lesser of the two least prime divisors above three (absence counts as infinity), or using $P_4(I)$ instead of $m(I)$ and the least **odd** divisors. Otherwise a bounded subsequence belongs to a finite branch. This leaves growth of $P(D)$ unrestricted. At fixed $L$ it remains to prove finiteness for the simultaneous global powers (3) on the finite list (4), when the two companion labels and least eligible primes can both escape. The reduction supplies neither such a theorem nor an effective height cutoff, and it leaves possible isolated equalities.

`lake env lean lean/OneRemainder.lean` checks the [reciprocal inequality, odd residues, norm and reconstruction identities, primitive-parameter implication and control identity](../lean/OneRemainder.lean). `python3 -B scripts/verify_one_remainder.py` checks [all 24 signed choices before local filtering](../scripts/verify_one_remainder.py), four split and twenty nonsplit. It verifies the norm identity and coefficient denominators in the 22 nonsplit basis choices by rational polynomial arithmetic. The two basis elements of the generator lattice and their sum suffice by homogeneity and polarization. The ideal and unit arguments, modular inputs, global power conditions, CRT construction and finiteness inference are written proofs. No search over exponents or points is used.
