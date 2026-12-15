# A cubic descent for one exponent triple

Suppose $X=A^r$, $Y=B^s$ and $H=C^u$ are positive, pairwise coprime and $X+Y=H$. A candidate is balanced when both summands lie in $[H/3,2H/3]$. Write $XYH=nt^3$ with $n$ cube-free and $t>0$. For squarefree bases this gives

$$
n=A^{r\bmod3} B^{s\bmod3} C^{u\bmod3}.
$$

**Every such $n$ is a sum of two rational cubes.** More precisely, on $E'_n:y^2=x^3+16n^2$ the point

$$
P=\left(-4XY/t^2,\ 4XY(X-Y)/t^3\right)
$$

has $y(P)-4n=(-2/t)^3XY^2$. The rational $3$-descent homomorphism therefore contains the specified class $[XY^2]$ in $\mathbb Q^*/\mathbb Q^{*3}$. A rational cube representation of $n$ also follows directly from $XYH=HX(H-X)$ by Jha–Majumdar–Sury's identity. The curve $E_n:y^2=x^3-432n^2$ is isogenous to $E'_n$ and is the Fermat cubic $v^3+w^3=n$. For cube-free $n>2$ its affine rational points require positive rank. Under the question's hypotheses of three distinct odd prime exponents and squarefree nonunit bases, at least two bases contribute disjoint nonempty prime supports, so $n>2$. Balance is unnecessary. The same conclusion covers a fourth power anywhere, repeated exponents and nonsquarefree bases whenever the actual cube-free part exceeds two. [Lean identities](../lean/ThreePowers.lean) · [Cube-sum identity, Lemma 1.13](https://arxiv.org/pdf/2301.06970#page=7) · [Rational descent, Definition 1.3 and Proposition 1.4](https://arxiv.org/pdf/0903.4963#page=4) · [Rank and torsion](https://sites.math.duke.edu/~dasgupta/papers/clay.pdf)

The point constrains the partition of the support even at positive rank. For $p\mid n$, the quotient $v_p(XY^2)/v_p(n)$ in $\mathbb F_3$ equals $1,2,0$ according as $p$ divides $X,Y,H$. The class of the rational point $(0,4n)$ is $[1/(8n)]$, generating the line of $[n]$. Adding that line cyclically permutes the three labels, and negating interchanges two. If $E'_n$ has rank $d$, the descent image has at most $3^{d+1}$ elements, since it factors through $E'_n(\mathbb Q)/3E'_n(\mathbb Q)$ and the rational $3$-torsion has order three. Projecting to the valuations and then quotienting by the constant line leaves dimension at most $d$. Hence for a fixed $n$ with at least two occupied labels, **at most $(3^d-1)/2$ unordered partitions** of its primes can occur in any primitive additive triple with this cube-free part. Indeed the nonconstant labelings with one partition form exactly one orbit under the six affine permutations of $\mathbb F_3$. A base which is a cube can have primes invisible in this partition. [Rational torsion, Lemma 2.1](https://arxiv.org/pdf/0903.4963#page=5)

## A checkable exclusion independent of the prime support

Let $\operatorname{cf}(m)$ denote the positive cube-free part of $m$. When $n>2$, the root number $w(E_n)=+1$ and $\operatorname{cf}(4n)\not\equiv\pm1\bmod9$, a solution requires **even class number** in $\mathbb Q(\sqrt[3]{4n})$. This is Das–Jha's Proposition C applied to the necessary cube sum. It can rule out one candidate without comparing it with another exponent vector. [Proposition C and root-number formula (0.1)](https://arxiv.org/pdf/2508.05361#page=3)

For example, **none of $17^s+521^u$, $17^s-521^u$ or $521^u-17^s$ is an integer cube for any positive $s,u$ prime to three**. In fact each of the four cubics

$$
x^3+17^i y^3=521^j z^3,\qquad i,j\in\{1,2\},
$$

has points over every completion of $\mathbb Q$ and no rational point. To see global insolubility, the cube-sum condition extends to a rational point with all three coordinates nonzero by moving signs and clearing denominators. The three resulting terms have cube-free product $n=17^i521^j$ up to a rational cube in absolute value. A zero coordinate would require one of $17^i,521^j,17^i/521^j$ to be a rational cube. Both primes are $-1\bmod9$, so $n\equiv\pm1\bmod9$, $w(E_n)=+1$ and $\operatorname{cf}(4n)=4n\equiv\pm4\bmod9$. PARI certifies that the four class numbers divide $27,243,27,27$, respectively, in lexicographic order of $(i,j)$. At either coefficient prime cubing on units is bijective. At $3$ every unit congruent to $\pm1\bmod9$ is a cube in $\mathbb Q_3$. At all remaining finite places the cubic is smooth and the Hasse bound gives a residue point which lifts. Real points exist. The same local argument works for any two distinct primes $-1\bmod9$; their four class numbers decide whether this exclusion applies to all four curves. [Exact certificate](../scripts/verify_cubic_support.gp) · [PARI class-group certification](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#bnfcertify)

## How often the rank test excludes a whole residue pattern

Fix any two coprime squarefree bases $D,E>1$ and their exponent residues $i,j\in\{0,1,2\}$. Fix $k\in\{1,2\}$ for the exponent on the remaining base $V$. Among positive squarefree $V$ coprime to $3DE$ with the parity that makes exactly one base even, **at least one sixth in lower relative density** are excluded for every exponent triple in this residue pattern, in every placement of the terms. This allows additional fixed congruences away from $3$ of positive relative density. There is no bound on the primes dividing any base. The density orders $V$ by size with $D,E$ fixed. It makes no density assertion about the four candidates passing the earlier test.

Put $b=D^i E^j$. Then $n=bV^k$ is cube-free. Write $m$ for the product of the primes other than $3$ in $b$ and $\chi$ for the nontrivial character modulo $3$. The root number is $-w_3(n)\chi(mV)$, with $w_3(n)=-1$ at $n\equiv\pm1,\pm3\bmod9$ and $+1$ otherwise. Opposite unit classes for positive $V\bmod9$ have opposite root numbers. The six classes are equally frequent by the elementary squarefree sieve. [Root-number formula (0.1)](https://arxiv.org/pdf/2508.05361#page=1)

On each positive-sign class the average size of the $2$-Selmer group is three. Apply Alpöge–Bhargava–Shnidman with coefficient $-432b^2$ and parameter $V$ or $V^2$. For clarity about signed parameters, take a single allowed class $a$ modulo the full fixed modulus (including $9$) and its negative. Theorem 1.4 permits the squarefree condition and these progressions, treated separately. Intersect with root number $+1$ as in the proof of Theorem 7.1. Its decomposition by Corollary 6.2 and its uniform bound on the discarded tail continue to apply after intersection with the fixed local data. Since the two positive residue classes have opposite root numbers and $E_{d,-v}=E_{d,v}$, the selected signed parameters are precisely the desired positive $V$ and their negatives. For $n>2$ the curve has no rational $2$-torsion, and proved $2$-parity gives even $2$-Selmer dimension. Nontrivial groups have size at least four. At least one third of each positive-sign class has trivial $2$-Selmer group and hence rank zero. The same argument applies on $[Z,(1+\eta)Z]$ for each fixed $\eta>0$ by subtracting the cumulative Selmer sums and counts at the endpoints. [Theorem 1.4](https://arxiv.org/pdf/2210.10730#page=3) · [Theorems 7.1–7.2](https://arxiv.org/pdf/2210.10730#page=42)

The exclusion reaches balanced inputs. Given any fixed modulus $M$, choose a squarefree even $B$ divisible by every prime of $3M$, including $3$. Take $B/3\equiv1\bmod3$, adjoining an extra prime $2\bmod3$ if needed. Fix a prime $u>3$, and let primes $s\equiv1\bmod3$ tend to infinity with $s\ne u$. Restrict $C$ to the squarefree progression $C\equiv1\bmod 9MB$, so $w(E_{B C^{u\bmod3}})=+1$. Indeed $v_3(B)=1$ and $\chi((B/3)C)=1$. In any fixed relative interval immediately above $(2B^s)^{1/u}$ a positive proportion of $C$ have rank zero on this twist. Take a prime $A\equiv1\bmod M$ immediately below $(C^u/2)^{1/3}$. For large $s$, $A>C,B$ and the bases are pairwise coprime. Shrink the relative intervals successively to zero. Both $A^3/C^u$ and $B^s/C^u$ tend to $1/2$ from below and $A^3+B^s\equiv C^u\bmod M$. The global rank obstruction excludes equality for every choice with the same three exponent residues. $B$ and $u$ can be chosen arbitrarily large before this construction. [Primes in fixed progressions](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf)

## Intersection with the earlier tests

In the earlier character-escaping construction let $\rho<\sigma$ be the fixed left primes, $N,P$ their respective prime bases, and $H=(2q)^T$ with $T>2\sigma$. For large $T$, $N$ is the largest base. At each fixed admissible $q$ and fixed relative prime intervals, a proportion tending to one of the available $N$ **fail even modulo $N$** for every smaller companion $P$ in the balanced interval. For a fixed $P$, the integer $D=H-P^\sigma$ lies strictly between zero and $H$. Each possible divisor $N$ exceeds or equals $(H/3)^{1/\rho}$, so at most $\rho$ distinct such primes divide $D$ once $H>3^{\rho+1}$. There are $O(H^{1/\sigma})$ possible $P$ and $\gg H^{1/\rho}/\log H$ available largest primes in the prescribed fixed progression. Successive choices of narrower intervals and larger $q$ retain the original limits and fixed-modulus tests. [Construction](BalancedCharacters.md#where-the-character-test-can-fail)

There is a stronger barrier throughout the balanced regime. Let $N$ be the largest of any three pairwise coprime bases greater than one, let $e$ be its exponent and $i,j$ the other two. Suppose the balanced triple passes the congruence modulo $N^d$, with $d=\lceil e/2\rceil$. It produces a primitive positive additive triple of height at least $2H/3$ and radical at most

$$
 3H^{1-\delta},\qquad \delta=(d-1)/e-1/i-1/j.
$$

If $N$ is on the left, use the other summand plus its positive difference from $H$ to make $H$. If $N=C$, use the two summands and their actual sum. Pairwise coprimality makes the resulting triple primitive. In both cases a positive term $D\le4H/3$ is divisible by $N^d$, so $\operatorname{rad}(D)\le D/N^{d-1}$ even for composite $N$. The other radicals are bounded by $H^{1/i},H^{1/j}$, and $N^e\ge H/3$. These give the stated constant.

**For three distinct odd primes, every signature except $(3,5,7)$ up to permutation has $\delta\ge7/165$.** The largest base must carry the smallest exponent. Indeed $N\ge5$, and a higher exponent there would make its power more than $N$ times a smaller base's power, whereas the three terms differ by a factor of at most three. For $e=3$ the largest allowable reciprocal sum off the exception is $1/5+1/11$. For $e\ge5$ use $(d-1)/e\ge2/5$ and $1/i+1/j\le1/7+1/11$. At $(3,5,7)$ the margin is $-1/105$. Thus an unbounded family passing just this growing congruence for any of the covered signatures, even with varying primes and no squarefreeness assumption, would contradict rational $abc$ with $\epsilon=1/100$. The earlier prime construction has $T>2\sigma$, so it always lies in the covered range. This is a conditional finiteness implication. The counting proof above is unconditional and allows individual exceptions. For a fourth power or repeated exponents the same radical inequality applies, giving the implication on any range with $\delta$ bounded away from zero on the positive side. [Formulation of abc](https://people.math.wisc.edu/~ellenberg/CongruenceABC.pdf)

One checked instance has $(A,B,C)=(1101164757617,138191,82)$, $(r,s,u)=(3,7,19)$. Both shares are in the middle third, the positive relative gap is less than $1/300$ and the reference congruence holds modulo $64\,487\,424$. The odd parts of $A(A-1)$ and $41\cdot40$ are coprime, giving the character escape at all precisions. Yet $\gcd(A,82^{19}-138191^7)=1$. Independently, $n=82\cdot138191$ has root number $+1$, $\operatorname{cf}(4n)=5665831\equiv7\bmod9$, and the certified class number divides three. This eliminates **every** cube base with these two companion bases and these companion exponent residues. The diagonal cubic is everywhere locally soluble by the preceding local argument, since $2,41,138191$ are all $2\bmod3$ and $82\equiv1\bmod9$. [Certificate](../scripts/verify_cubic_support.gp)

## What survives the global descent

Even rational solubility in the prescribed class can coexist with balance and an arbitrarily prescribed fixed power congruence. Fix $M$. Take distinct primes $u<r<s<2u$, all $1\bmod3$, with $r\ge\max_{p\mid M}v_p(M)$ when $M>1$. Such triples exist with $u$ arbitrarily large by the prime number theorem in progressions. For **each** such triple there are unbounded pairwise coprime squarefree bases with both shares tending to $1/2$, with $A^r+B^s\equiv C^u\bmod M$, and with a rational point on $Ax^3+By^3=Cz^3$. They can be made to fail equality.

Let $Z$ grow and put $X=(Z^u/2)^{1/r}$ and $Y=(Z^u/2)^{1/s}$. Choose a prime $p_0\nmid2M$. By the same prime number theorem choose $k=2Mp_0 K$ and $l$ with $K,l$ distinct large primes, $l\equiv1\bmod 2Mp_0$, and

$$
k\sim (Z/(2X))^{1/3},\qquad l\sim (Z/(2Y))^{1/3}.
$$

Take $A,B$ in relative intervals of width $1/\log Z$ below $X,Y$. Put $C=k^3 A+l^3B$, so $C/Z\to1$. With $d=\operatorname{rad}(2M)$ prescribe $A\equiv d\bmod d^2$, $A\equiv1\bmod p_0$ and $B\equiv1\bmod 2Mp_0$. Then $M\mid A^r$, $B,C\equiv1\bmod M$, and $A,B,C\equiv1\bmod p_0$. The power equation passes at $M$ and fails at $p_0$. The cubic point $(k,l,1)$ gives exactly the required descent class since inserting the cubes $k^3,l^3$ preserves $[AB^2]$.

For the squarefree sieve discard pairs where either $K$ or $l$ divides $AB$. Their fraction is $O(1/K+1/l+1/N_A+1/N_B)=o(1)$, with $N_A,N_B$ the progression counts. At each remaining prime outside $2Mp_0Kl$, exclude square divisors of $A,B,C$ and common divisors of $A,B$. For $C$ with $A$ fixed, $l^3$ is invertible modulo the prime square. As in the two-interval sieve, the total discarded fraction is at most $4\sum_{p\ {\rm odd\ prime}}p^{-2}+o(1)<1$. In detail, each progression count greatly exceeds $\sqrt Z$ since $r,s<2u$. Summing the rounding errors for square divisors up to $O(\sqrt Z)$ gives $o(1)$. For common divisors the rounding errors are $O((1/N_A+1/N_B)\log Z+\min(X,Y)/(N_A N_B))=o(1)$, by those same bounds. The remaining bases are pairwise coprime by the formula for $C$. [Squarefree sieve](ThreePowers.md#testing-the-primes-of-the-right-base) · [Prime number theorem in fixed progressions](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf)

The unproved step is to exclude a point in the prescribed class whose cube factors are the required powers of their own bases. These examples establish that gap even for three arbitrarily large distinct primes. Passing the growing largest-base modulus is a separate condition for which this construction gives no conclusion.

## Isogeny lifts from the three power roots

**Theorem.** Fix $k=\overline{\mathbb Q}$, nonzero $a,b,c\in k$ and an origin on the smooth plane cubic $E$ given by $ax^3+by^3=cz^3$. On the affine cone with the vertex removed, the chart $z\ne0$ has function field $F=k(E)(z)$ with independent scale $z$. Thus $x=(x/z)z$, $y=(y/z)z$ and $P=[x:y:z]\in E(F)$ is the original generic point. For any positive integers $r,s,t$ put

$$ L=F\bigl(\sqrt[r]{ax^3},\sqrt[s]{by^3},\sqrt[t]{cz^3}\bigr). $$

For every $k$-isogeny $\phi:E'\to E$ of degree greater than one, the fibre $\phi^{-1}(P)$ has no $L$-point. This includes prime-degree isogenies, repeated labels and every placement of a cube or fourth power.

**The three coordinate inertia groups.** Write $x_i=x,y,z$, $a_i=a,b,c$ and $d_i=r,s,t$ in matching order. Put $g_i=\gcd(3,d_i)$, $n_i=d_i/g_i$ and $h_i=3/g_i$. Choose $\gamma_i^{n_i}=x_i$. A $d_i$-th root of $a_i x_i^3$ is $a_i^{1/d_i}\gamma_i^{h_i}$, and every other choice differs by a root of unity in $k$. Since $\gcd(n_i,h_i)=1$, Bézout recovers $\gamma_i$ from $x_i$ and $\gamma_i^{h_i}$. Consequently $L=F(\gamma_x,\gamma_y,\gamma_z)$ is Galois, and multiplication on the three radicals embeds its group in $\prod_i\mu_{n_i}$. A cube label contributes $n_i=1$ and a fourth-power label contributes $n_i=4$.

Each coordinate vanishes simply on three distinct lines of the punctured cone. The following equations describe them.

| Vanishing coordinate | Equation for the lines | Coordinates that are units there |
| --- | --- | --- |
| $x$ | $(y/z)^3=c/b$ | $y,z$ |
| $y$ | $(x/z)^3=c/a$ | $x,z$ |
| $z$ | $(y/x)^3=-a/b$ | $x,y$ |

The displayed ratios have three distinct nonzero values in each row. The cone is smooth off the vertex, and setting $x_i=0$ cuts out a reduced divisor by the displayed equation. The discrete valuation at the generic point of each line therefore gives $x_i$ value one. The last row uses the chart $x\ne0$, where the independent scale is $x$.

At any line in row $i$, adjoining the two unit radicals gives an unramified extension $M/F$ at that valuation. Indeed each unit equation $T^{n_j}=x_j$ has invertible derivative at its roots, so the corresponding algebras are finite étale there. At any place of $M$ above the line, $x_i$ is still a uniformizer. The polynomial $T^{n_i}-x_i$ is Eisenstein for $n_i>1$ and gives a totally ramified extension of degree $n_i$. Its automorphisms multiply $\gamma_i$ by every element of $\mu_{n_i}$ and fix the other two radicals. Hence the inertia group in $L/F$ is exactly the $i$-th coordinate subgroup, also when $n_i=1$. These three subgroups generate the full product. In particular every intermediate field unramified at one chosen line in each row is $F$ itself, since the subgroup fixing it must contain all three inertia groups. This also rules out cancellation between equal-order factors. [Étale roots of units, Stacks Project, Lemma 59.28.1](https://stacks.math.columbia.edu/tag/03PK)

**The isogeny fibre.** An isogeny in characteristic zero is separable. Riemann–Hurwitz for the two genus-one curves gives its effective ramification divisor degree zero, so the isogeny is finite étale. Its pullback along the projection of the punctured cone to $E$ stays finite étale. Its generic fibre has field $k(E')(z)$ of degree $\deg\phi$ over $F$, since adjoining a transcendental preserves the degree of $k(E')/k(E)$. An $L$-point above $P$ would embed this field in $L$ over $F$. The image would be unramified at all the lines in the table, forcing $\deg\phi=1$. [Riemann–Hurwitz, Stacks Project, §53.12](https://stacks.math.columbia.edu/tag/0C1B)

**Arithmetic scope.** For a primitive equality $X+Y=H$, removing cubes gives $X=ax^3$, $Y=by^3$ and $H=cz^3$ with positive cube-free coefficients. The three labelled roots are integers. The theorem rules out a generic division formula using those roots. For a particular rational point $P_0$ with a fixed rational origin and isogeny, take any geometric lift $S_0$. Its Galois cocycle $\sigma\mapsto\sigma S_0-S_0$ gives the class of the fibre in $H^1(\mathbb Q,\ker\phi)$. A rational lift exists exactly when that class vanishes, or equivalently when the finite étale algebra of the fibre has a degree-one factor. A descent would still need that arithmetic vanishing and a smaller positive primitive equality in three powers. Starting at the image $\phi(S)$ already supplies a preimage $S$ and changes the point being tested. [Earlier lift on the Fermat cubic](FermatCubicDenominator.md#the-rational-lift-and-its-index)

## Finiteness at fixed cube-free product

**Theorem.** Fix a positive cube-free integer $n$. There are only finitely many primitive positive term triples $X+Y=H$ in three powers of independently reduced exponents with $XYH=nt^3$. The bases, their prime supports and their multiplicities are unrestricted. For each $n$ one can bound effectively at least one actual label $e\ge4$. The final finiteness of the heights uses Darmon–Granville's fixed-exponent theorem.

Write the terms as $a x^3,b y^3,c w^3$ in absolute value, with positive cube-free coefficients. Each prime power of $n$ belongs to exactly one coefficient, and $abc=n$. There are at most $3^{\omega(n)}$ ordered assignments. Place any chosen term on the right and absorb the sign of a moved term in its cube coordinate. This gives
$$
             F(x,y)=a x^3+b y^3=cw^3=Z^e,\qquad w,Z>0.                 \tag{1}
$$
Primitivity gives $\gcd(x,y)=1$ and $\gcd(abxy,wZ)=1$. A prime $s\mid c$ divides $Z$, and $e$ cannot be 3, because $v_s(c)$ is 1 or 2. Thus selecting a divisor of $n$ selects an actual noncubic label on a uniquely determined term. This works when the designated term is either summand or the right side, and when other labels repeat or equal 4. For $n=1$ the original terms are all cubes and Fermat's theorem at 3 excludes the equality. Unit bases are already excluded by the consecutive-powers theorem. [Unit cases](ReciprocalRadical.md#the-partition)

### The comparison at a divisor of the designated power

Here $\Delta_F=-27(ab)^2$ and the finite primes in Bennett–Dahmen's $S_F$ are exactly the divisors of $6ab$. Their Theorem 1.1 requires an irreducible cubic with no integral $S_F$-unit value. Both axes give unit values in this ring. For an irreducible cubic their Theorem 8.4, with index 2 and multiplier 1, instead gives the effective exponent bound (41) or a residual isomorphism with a rational elliptic curve from an $S_F$-unit specialization, at the precise lowered conductor and with the specified twist. At index 2 the companion family is the same. The existence of an axis model alone gives no isomorphism on $p$-torsion. For coprime cube-free $a,b$, reducibility means $a/b$ is a rational cube, equivalently $a=b=1$. Proposition 8.1 applies to every nondegenerate binary cubic, including this one. [Bennett–Dahmen, Theorem 1.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=3) · [Theorem 8.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=28)

Suppose (1) has prime label $p>163$ and a known prime $q\ge5$ divides $Z$ with $q\nmid ab$. Set
$$
 N_*=2^8 3^5\prod_{\substack{l\mid ab\\l\ge5\ \mathrm{prime}}}l^2,
 \qquad d_* = \max\{1,\dim S_2(\Gamma_0(N_*))\}.
$$
For the twist of the covariant Frey curve $E_0$ supplied by Proposition 4.2, reduction at $q$ is multiplicative and $v_q(\Delta_{\min})=2p v_q(Z)$. Its conductor $N_0$ therefore contains $q$. Proposition 8.1 supplies a weight-two newform $f$ of trivial character and level $N_1=\prod_{l\mid6ab}l^{v_l(N_0)}$ dividing $N_*$. The bound on the conductor exponents includes 2 and 3. For $q\ne p$, (38) of that proposition gives $a_q(f)\equiv\pm(q+1)$ at one coefficient prime above $p$. Every conjugate has absolute value at most $2\sqrt q<q+1$. The nonzero integral norm of the difference is divisible by $p$. The degree of the coefficient field is at most $d_*$ by Galois conjugation and inclusion of the levels. The genus formula bounds $d_*$ by the explicit index $N_*\prod_{l\mid N_*,\ l\ {\rm prime}}(1+1/l)$. Hence
$$
                      p\le(q+1+2\sqrt q)^{d_*}.                        \tag{2}
$$
The bound also includes $q=p$ directly. For a rational comparison curve the exponent in (2) is one. This excludes every actual residual match above the bound, including boundary models. The bound is effective and includes nonrational newforms. [Bennett–Dahmen, Propositions 4.2, 8.1, 8.3 and (38), (42)](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=25)

If $n$ has a prime factor $q\ge5$, designate its term. Then $q\mid c$ and $q\nmid ab$ by primitivity. Formula (2), together with the fourth power and the primes up to 163, bounds this label in terms of $n$. No upper bound on the primes of $t$ enters.

### The nine cube classes supported on two and three

A different source of $q$ covers the nine remaining $n=2^i3^j$, $0\le i,j\le2$. From the **same** signed equality (1) take
$$
 \xi=-\frac{abxy}{w^2},\qquad
 \zeta=\frac{ab(a x^3-b y^3)}{w^3}.
$$
Squaring gives $\zeta^2=4\xi^3+n^2$. Put $m=\lfloor n/2\rfloor$, $\epsilon=n-2m$ and $\eta=(\zeta-\epsilon)/2$. Then $P=(\xi,\eta)$ lies on the integral model
$$
       J_n:\quad \eta^2+\epsilon\eta=\xi^3+m(n-m),\qquad
       \Delta(J_n)=-27n^4 .
$$
All discriminant valuations are below 12, so this integral model is minimal. The reduced denominator of $\xi$ is **exactly** $w^2$ since $\gcd(abxy,w)=1$. This is the marked point in the chart of the designated term. Switching the term changes the numerator and recovers the denominator of that term. [Coordinate identities in Lean](../lean/ThreePowers.lean) · [Earlier marked-point construction](#a-cubic-descent-for-one-exponent-triple)

The following are full algebraic Mordell–Weil groups. The rank is zero for $n=1,2,3,4,18,36$, and every affine torsion point in these six groups has integral abscissa. When $c>1$ this would give $w=1$ and the cube-free integer $c=Z^e$ with $Z>1$, which is impossible. For $n=6,9,12$ the free generators on the displayed model are respectively $(3,6),(-2,3),(-3,3)$. The torsion in each is generated by $T=(0,\lfloor n/2\rfloor)$ of order three. These assertions use Cremona's curves $972\mathrm{c}1,243\mathrm{a}2,972\mathrm{d}1$ for the three positive ranks. Independent two-descent and saturation with mwrank certified all nine ranks and the three free generators modulo sign and torsion. The checker also verifies the torsion orders by exact addition and good reduction at $5,7,13$. [Cremona, tables 1 and 2](https://johncremona.github.io/ecdata/) · [Pinned generator data](https://raw.githubusercontent.com/JohnCremona/ecdata/6fedd3ab463a70e52061ebc0b04832ad19fd2e01/allgens/allgens.00000-09999) · [Exact replay](../scripts/verify_fixed_cube_product.py)

For $s\mid n$ and depth $h\ge1$, let $K_s(h)$ consist of $O$ and the rational points with $v_s(\xi)\le-2h$. This is a subgroup, including at bad reduction. In the formal parameter $-\xi/\eta$ at $O$ it is the subgroup with parameter in $s^h\mathbb Z_s$ intersected with $J_n(\mathbb Q)$. At a good prime $q$, $K_q(1)$ is the kernel of reduction. Write $B(P)=\sqrt{\operatorname{den}(\xi(P))}$ for affine $P$. The table gives the full subgroup for each required pair, with $G$ the indicated free generator. [Formal filtration, Husemöller, Chapter 14 §1](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Husemoller.pdf#page=299)

| $n$ | $s$ | $h$ | $K_s(h)$ | $B(kG)$ for its generator | $q\mid B(kG)$ |
|---:|---:|---:|---|---:|---:|
| 6 | 2 | 3 | $\mathbb Z(4G)$ | 488 | 61 |
| 6 | 3 | 1 | $\mathbb Z(3G)$ | 21 | 7 |
| 9 | 3 | 1 | $\mathbb Z(3G)$ | 438 | 73 |
| 12 | 2 | 2 | $\mathbb Z(4G)$ | 1436 | 359 |
| 12 | 3 | 1 | $\mathbb Z(3G)$ | 39 | 13 |

For each row the [checker](../scripts/verify_fixed_cube_product.py) adds $iG+jT$ for $0\le i\le k$, $0\le j<3$. Exactly $O,kG$ lie in $K_s(h)$ in this range. Subtracting multiples of $kG$ reduces every free coefficient modulo $k$, proving the asserted subgroup at **all** indices. The displayed $q\nmid6n$ is a prime of good reduction, and $kG$ reduces to $O$ there. Thus $K_s(h)\subseteq K_q(1)$. This inclusion forces $q$ into the original $w$ for every marked point with $s^h\mid w$.

Select any $s\mid c$ in (1). The equation gives $3v_s(w)=p v_s(Z)-v_s(c)\ge p-2$ for prime label $p$. Every row requires $h\le3$, so $p>163$ gives $P\in K_s(h)$ and forces its $q\mid w\mid Z^e$. In particular $q\mid Z$ and $q\nmid ab$. Formula (2) now bounds $p$ even for these last three $n$.

At $n=9$ the occupied term has $c=9$ and both companions are genuine cubes. For $x^3+y^3=Z^p$, interchange the two signed cube roots if needed to make $xZ$ even. For prime $p\ge17$, Kraus's comparison, as stated in Chen–Siksek, Proposition 2.1, gives the rational target $72\mathrm{a}1$ and the congruence at every prime $q\ge5$ dividing $Z$ with $q\ne p$. At the forced prime 73 the rational trace bound gives $p\le74+2\sqrt{73}<92$. This eliminates the match for $p>163$. Chen–Siksek's Theorem 2 covers every remaining label from 4 to 163. The same argument covers the assignments $a=b=1$ for $n=6,12$ using the rows at 3. Other assignments at $n=6,12$ retain the finite-exponent conclusion from (2). [Chen–Siksek, Theorem 2 and Proposition 2.1](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3)

### From the exponent bound to finiteness

For any fixed $n$ the assignments and placements are finite. The proof bounds one available $e$ by an effective number depending only on $n$, by taking the maximum of 163 and (2) over the designated coefficients and supplied primes. For each resulting $a,b,e$ the signed equation $a x^3+b y^3=Z^e$ has only finitely many proper solutions by Darmon–Granville, Theorem 2, since $2/3+1/e<1$. Primitivity in (1) gives proper solutions even when $F$ factors. Each determines the three original absolute terms, hence its height. No separate bound on either companion label is used. The three original power conditions guarantee an integer root on whichever occupied term the proof selects. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

It follows that along any sequence of hypothetical counterexamples with $H\to\infty$, the largest prime of $n$ must tend to infinity. A bound on that prime leaves only finitely many cube-free $n$. The last use of Faltings gives finiteness without an effective general height cutoff. The proof leaves the individual heights in those finite sets and the possibility of isolated counterexamples unresolved. [Research record](../research/results/cubes.md#finiteness-at-fixed-cube-free-product)

## A prime beyond three in the cube-free product

**Theorem.** Every primitive positive equality $X+Y=H$ in three integer powers with independently reduced exponents has a prime $q\ge5$ with $3\nmid v_q(XYH)$. This includes a single equality at any height, arbitrary multiplicities, fourth powers and repeated labels.

Write $XYH=nt^3$ with $n$ cube-free. The preceding classification leaves only $n=6,12$ if $n$ has no prime above three. In either case, put a minus sign on the largest term and absorb the three signs into signed cube coordinates. After reordering, the equation is
$$
                 2^\nu u^3+3v^3+w^3=0,\qquad \nu=1\ \text{or}\ 2.
$$
Primitivity gives $3\nmid uw$. The term $3|v|^3$ is an actual power of exponent $e\ge3$, so $1+3v_3(v)$ is a positive multiple of $e$. Thus $3\mid v$. Modulo 9 both $u^3$ and $w^3$ are $\pm1$, so the equation requires $2^\nu\equiv\pm1\bmod9$. Neither 2 nor 4 has this residue. In fact every primitive signed point on either of these diagonal cubics has $v_3(3v^3)=1$. Requiring the original power just on that term already excludes it. [Earlier classification](#the-nine-cube-classes-supported-on-two-and-three) · [Signed integer lemma in Lean](../lean/ThreePowers.lean) · [Research record](../research/results/cubes.md#prime-beyond-three-in-the-cube-free-product)

Such a $q$ divides the cube-free coefficient of a unique term. Designating it in (1) selects an actual exponent $e\ne3$. For prime $e>163$ distinct from $q$, the removed-prime comparison (2) now applies at a divisor of that coefficient in every counterexample. If $e\le163$ or $e=q$, the bound $e\le\max(163,q)$ is immediate. The size of $q$ and the other two cube-free coefficients can grow. [Trace bound and its dependence](#the-comparison-at-a-divisor-of-the-designated-power)

### The two denominators on the same marked curve

Let $(c_0,c_1,c_2)=(2^\nu,3,1)$, $(u_0,u_1,u_2)=(u,v,w)$, $M_i=c_i u_i^3$ with the subscript cyclic, $n=c_0c_1c_2$ and $m=n/2$. For $(i,j,k)$ in cyclic order mark the chart with denominator $|u_i|^2$ on $J_n:\eta^2=\xi^3+m^2$ by
$$
  \xi_i=-c_jc_k u_j u_k/u_i^2,\qquad
  \eta_i=-m(M_j-M_k)/M_i,\qquad P_i=(\xi_i,\eta_i).
$$
These are the signed coordinates from (1) with $-u_i$ on the right. Coprimality gives the reduced denominator exactly. Put $T=(0,m)$. Since $M_i+M_j+M_k=0$, the slope from $T$ to $P_i$ is $b=(\eta_i-m)/\xi_i=-c_k u_k^2/(u_i u_j)$. The chord rule gives $b^2-\xi_i=\xi_j$ and $-m-b\xi_j=\eta_j$, hence **$P_j=P_i+T$**. All coordinates $u_i$ are nonzero. Reversing the order of the two companions negates the marked point. Reversing the cyclic convention changes the translation to $-T$. A simultaneous change of signs of all cube roots fixes the points. This accounts for each placement of the positive terms without choosing the two points independently. [Chord identities in Lean](../lean/ThreePowers.lean)

Use the [certified groups](#the-nine-cube-classes-supported-on-two-and-three) $J_n(\mathbb Q)=\mathbb ZG\oplus\langle T\rangle$ with $3T=O$. Write $P_0=kG+jT$, $j\bmod3$. Its abscissa is nonzero, so $k\ne0$ since the only torsion points are $O,\pm T$. The following table gives the **exact** depths $h_2=v_2(u)$ and $h_3=v_3(v)$ for the marked coordinates. Each depth is zero outside the indicated condition.

| $n$ | Condition for $h_2>0$ at $P_0$ | $h_2$ | Condition for $h_3>0$ at $P_1=P_0+T$ | $h_3$ |
|---:|---|---|---|---|
| 6 | $2\mid k,\ j=0$ | $1+v_2(k)$ | $3\mid k,\ j=2$ | $v_3(k)$ |
| 12 | $2\mid k,\ j=0$ | $v_2(k)$ | $3\mid k,\ j=2$ | $v_3(k)$ |

For the proof, let $B(P)$ denote the square root of the reduced abscissa denominator, and recall that the points with $s\mid B(P)$, together with $O$, form a subgroup $K_s(1)$. With $G=(3,6)$ at $n=6$ and $G=(-3,3)$ at $n=12$, the pairs $(B(2G),B(3G))$ are $(4,21)$ and $(2,39)$ respectively. Thus $6G$ belongs to both subgroups. Exact addition on all $kG+jT$ for $0\le k<6$, $0\le j<3$ gives $K_2(1)=\mathbb Z(2G)$ and $K_3(1)=\mathbb Z(3G)$ in both groups. These are complete coset representatives modulo $6G$, so the test covers every positive and negative index. [Exact replay](../scripts/verify_fixed_cube_product.py)

To obtain all positive depths, use the integral formal group parameter $z=-\xi/\eta$ on $K_s(1)$, with $v_s(z)=v_s(B(P))$. On these short models negation sends $z$ to $-z$. The multiplication series $[a](z)$ therefore has integral coefficients, linear term $az$, and zero quadratic term. At depth $h\ge1$ its higher terms have valuations at least $3h>h+1$. Multiplication by $s$ increases the depth by exactly one, and multiplication by an integer prime to $s$ preserves it. Applying this to $2G$ and $3G$ with the denominators above proves the table. [Silverman, Chapters IV and VII §2](https://www.math.brown.edu/johsilve/AECHome.html)

The signed diagonal cubic itself picks out exactly **$j=0$ and $k\equiv1\bmod3$** in the indicated even-term chart, before imposing either additional power. Negating the chart sends $k$ to $-k$. Indeed the rational 3-descent homomorphism is $\alpha(P)=[\eta-m]\in\mathbb Q^\times/\mathbb Q^{\times3}$ off $O,T$, with $\alpha(T)=[1/n]$. On both curves $\eta(G)-m=\pm3$, whereas $\eta_0-m=n M_2/M_0=3(w/u)^3$. Hence $[3]^k[n]^{-j}=[3]$. The valuations at 2 and 3 give the two asserted congruences, and these imply the class equality. [Cohen–Pazuki, Definition 1.3 and Proposition 1.4](https://arxiv.org/pdf/0903.4963#page=4)

Conversely take any such $P=(\xi,\eta)$, and choose $b\in\mathbb Q$ with $3b^3=\eta-m$. This nontorsion point has $b\xi\ne0$. Put $w/u=b$ and $v/u=-\xi/(3b)$. Then $(v/u)^3=-(\eta+m)/9$ and $2^\nu+3(v/u)^3+(w/u)^3=0$. The even-term chart recovers $\xi,\eta$. Clear denominators to relatively prime coordinates taken together. If a prime divides two terms, it divides all three. Outside 2 and 3 it would divide all coordinates. At 2 it divides $v,w$, so $8\mid 2^\nu u^3$ forces $2\mid u$. At 3 it divides $u,w$, so $27\mid 3v^3$ forces $3\mid v$. Thus the terms are pairwise coprime. These are primitive signed additive triples, with no further power condition imposed.

On an actual equality the two occupied labels $e_2,e_3$ divide $\nu+3h_2$ and $1+3h_3$ respectively, and both exceed three. Hence $h_2,h_3\ge1$. At $h_2=1$ the divisibility allows only label 4 for $n=6$ and 5 for $n=12$. At $h_3=1$ it allows only 4. Simultaneous positive depths would require $6\mid k$ with both $j=0$ and $j=2\bmod3$. In the reversed convention the latter condition is $j=1$, with the same exclusion. On the actual signed cubic even the single requirement $h_3>0$ fails throughout the coefficient class. [Joint denominator record](../research/results/cubes.md#joint-denominator-depths-at-six-and-twelve)
