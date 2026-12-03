# A cubic descent for one exponent triple

Suppose $X=A^r$, $Y=B^s$ and $H=C^u$ are positive, pairwise coprime and $X+Y=H$. A candidate is balanced when both summands lie in $[H/3,2H/3]$. Write $XYH=nt^3$ with $n$ cube-free and $t>0$. For squarefree bases this gives

$$
n=A^{r\bmod3} B^{s\bmod3} C^{u\bmod3}.
$$

**Every such $n$ is a sum of two rational cubes.** More precisely, on $E'_n:y^2=x^3+16n^2$ the point

$$
P=\left(-4XY/t^2,\ 4XY(X-Y)/t^3\right)
$$

has $y(P)-4n=(-2/t)^3XY^2$. The rational $3$-descent homomorphism therefore contains the specified class $[XY^2]$ in $\mathbb Q^*/\mathbb Q^{*3}$. A rational cube representation of $n$ also follows directly from $XYH=HX(H-X)$ by Jha–Majumdar–Sury's identity. The curve $E_n:y^2=x^3-432n^2$ is isogenous to $E'_n$ and is the Fermat cubic $v^3+w^3=n$. For cube-free $n>2$ its affine rational points require positive rank. Under the question's hypotheses of three distinct odd prime exponents and squarefree nonunit bases, at least two bases contribute disjoint nonempty prime supports, so $n>2$. Balance is unnecessary. The same conclusion covers a fourth power anywhere, repeated exponents and nonsquarefree bases whenever the actual cube-free part exceeds two. [Lean identities](ThreePowers.lean) · [Cube-sum identity, Lemma 1.13](https://arxiv.org/pdf/2301.06970#page=7) · [Rational descent, Definition 1.3 and Proposition 1.4](https://arxiv.org/pdf/0903.4963#page=4) · [Rank and torsion](https://sites.math.duke.edu/~dasgupta/papers/clay.pdf)

The point constrains the partition of the support even at positive rank. For $p\mid n$, the quotient $v_p(XY^2)/v_p(n)$ in $\mathbb F_3$ equals $1,2,0$ according as $p$ divides $X,Y,H$. The class of the rational point $(0,4n)$ is $[1/(8n)]$, generating the line of $[n]$. Adding that line cyclically permutes the three labels, and negating interchanges two. If $E'_n$ has rank $d$, the descent image has at most $3^{d+1}$ elements, since it factors through $E'_n(\mathbb Q)/3E'_n(\mathbb Q)$ and the rational $3$-torsion has order three. Projecting to the valuations and then quotienting by the constant line leaves dimension at most $d$. Hence for a fixed $n$ with at least two occupied labels, **at most $(3^d-1)/2$ unordered partitions** of its primes can occur in any primitive additive triple with this cube-free part. Indeed the nonconstant labelings with one partition form exactly one orbit under the six affine permutations of $\mathbb F_3$. A base which is a cube can have primes invisible in this partition. [Rational torsion, Lemma 2.1](https://arxiv.org/pdf/0903.4963#page=5)

## A checkable exclusion independent of the prime support

Let $\operatorname{cf}(m)$ denote the positive cube-free part of $m$. When $n>2$, the root number $w(E_n)=+1$ and $\operatorname{cf}(4n)\not\equiv\pm1\bmod9$, a solution requires **even class number** in $\mathbb Q(\sqrt[3]{4n})$. This is Das–Jha's Proposition C applied to the necessary cube sum. It can rule out one candidate without comparing it with another exponent vector. [Proposition C and root-number formula (0.1)](https://arxiv.org/pdf/2508.05361#page=3)

For example, **none of $17^s+521^u$, $17^s-521^u$ or $521^u-17^s$ is an integer cube for any positive $s,u$ prime to three**. In fact each of the four cubics

$$
x^3+17^i y^3=521^j z^3,\qquad i,j\in\{1,2\},
$$

has points over every completion of $\mathbb Q$ and no rational point. To see global insolubility, the cube-sum condition extends to a rational point with all three coordinates nonzero by moving signs and clearing denominators. The three resulting terms have cube-free product $n=17^i521^j$ up to a rational cube in absolute value. A zero coordinate would require one of $17^i,521^j,17^i/521^j$ to be a rational cube. Both primes are $-1\bmod9$, so $n\equiv\pm1\bmod9$, $w(E_n)=+1$ and $\operatorname{cf}(4n)=4n\equiv\pm4\bmod9$. PARI certifies that the four class numbers divide $27,243,27,27$, respectively, in lexicographic order of $(i,j)$. At either coefficient prime cubing on units is bijective. At $3$ every unit congruent to $\pm1\bmod9$ is a cube in $\mathbb Q_3$. At all remaining finite places the cubic is smooth and the Hasse bound gives a residue point which lifts. Real points exist. The same local argument works for any two distinct primes $-1\bmod9$; their four class numbers decide whether this exclusion applies to all four curves. [Exact certificate](verify_cubic_support.gp) · [PARI class-group certification](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#bnfcertify)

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

One checked instance has $(A,B,C)=(1101164757617,138191,82)$, $(r,s,u)=(3,7,19)$. Both shares are in the middle third, the positive relative gap is less than $1/300$ and the reference congruence holds modulo $64\,487\,424$. The odd parts of $A(A-1)$ and $41\cdot40$ are coprime, giving the character escape at all precisions. Yet $\gcd(A,82^{19}-138191^7)=1$. Independently, $n=82\cdot138191$ has root number $+1$, $\operatorname{cf}(4n)=5665831\equiv7\bmod9$, and the certified class number divides three. This eliminates **every** cube base with these two companion bases and these companion exponent residues. The diagonal cubic is everywhere locally soluble by the preceding local argument, since $2,41,138191$ are all $2\bmod3$ and $82\equiv1\bmod9$. [Certificate](verify_cubic_support.gp)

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
