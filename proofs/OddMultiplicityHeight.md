# Height with bounded primes of odd multiplicity

**Theorem.** Fix an integer $L\ge5$. There are only finitely many heights of primitive positive equalities $X+Y=H$ in three nonunit powers satisfying $H\le R^3$ and $P\le L$. Here $R=\operatorname{rad}(XYH)$ and $P$ is the largest prime $\ell\ge5$ of odd multiplicity in $XYH$. The square-branch theorem guarantees its existence in this range. Consequently $P\to\infty$ whenever $H\to\infty$ in the range. The proof gives explicit height bounds on the subranges below and uses an ineffective finiteness theorem on the complement. [Effective question](../research/results/support.md#height-from-the-largest-odd-multiplicity-prime) · [Finiteness record](../research/results/support.md#finite-heights-with-bounded-odd-multiplicity-primes) · [Existence of $P$](SquareBranchCubeRadical.md)

## The three squarefree parts

For the three positive terms $M_i$, write $d_i$ for the product of the primes of odd multiplicity on $M_i$. Primitivity makes their supports disjoint, hence $D=d_1d_2d_3$ divides $D_L=\prod_{\ell\le L,\ \ell\ {\rm prime}}\ell$. This includes the primes two and three wherever they occur. Choose any reduced exponent on each whole term. If its label $k_i$ is an odd prime, the base is $d_i u_i^2$ and $M_i=(d_i u_i^2)^{k_i}$. If its label is four, put $k_i=2$, $d_i=1$ and take $u_i$ to be its actual fourth root. The same formula holds. Some $u_i$ can be one.

At most one whole term can be a fourth power, even if it has another presentation. On opposite sides two would give $x^4-y^4=z^n$ with coprime positive $x>y$ and $n\ge3$, excluded by the fourth-power difference theorem. On the same side they give $x^4+y^4=z^n$ with positive coprime nonunit roots. For $n=3$ this is Lucas's case of Poonen's Theorem 2. Poonen identifies this case as already unconditional; the modularity assumption in his general statement is also now a theorem. For every $n\ge4$, use $x^4+(y^2)^2=z^n$ in Bennett–Ellenberg–Ng's Theorem 1, equation (1). Its coefficient is one and $\gcd(x,y^2)=1$. Their exceptional $1^4+2\cdot11^2=3^5$ has coefficient two. These cases include three fourth powers. [Bennett, introduction](https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1) · [Poonen, Theorem 2 and historical cases](https://doi.org/10.4064/aa-86-3-193-205) · [Bennett–Ellenberg–Ng, Theorem 1](https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1)

Write $a\le b\le c$ for the sorted indices $k_i$ and $\sigma=1/a+1/b+1/c$. Then $a\ge2$ and $b\ge3$. Since the two summands are strictly below $H$,
$$
 R=\operatorname{rad}(D u_1u_2u_3)\le D u_1u_2u_3,\qquad
 R^2\le D\prod_i M_i^{1/k_i}<D H^\sigma .
$$
Combining this with $H\le R^3$ gives $H^{2/3-\sigma}<D$. This calculation allows arbitrarily large primes of even multiplicity on every term.

## Explicit subranges

If $b\ge13$, then $\sigma\le1/2+2/13=17/26$, so $H<D^{78}$. More generally, **if any actual reduced presentation has $\sigma<2/3$, then $H<D^{1806}\le D_L^{1806}$.** To see the uniform gap it remains to consider $b<13$. There are fourteen pairs $a\le b$ in $\{2,3,5,7,11\}$ with $b\ge3$. Write $g=2/3-1/a-1/b$. When $\sigma<2/3$, one has $g>0$ and $c\ge\max(b,\lfloor1/g\rfloor+1)$. The difference $g-1/c$ increases with $c$, so checking just that lower endpoint over the fourteen pairs suffices, even allowing composite $c$. Its minimum is $1/1806$ at $(2,7,43)$. The indices attain the arithmetic gap; this does not assert the existence of a solution there. [Effective subrange record](../research/results/support.md#effective-height-below-two-thirds-for-square-root-indices) · [Exact rational calculation](../scripts/verify_odd_multiplicity_height.py)

The same check describes precisely where this inequality gives no height bound. The pairs with $g\le0$ are $(2,3),(2,5),(3,3)$. Among the other pairs only $(2,7),(2,11),(3,5)$ have $1/g\ge b$, with $1/g=42,66/5,15/2$, respectively. They require $b\le c\le1/g$ to escape the effective subrange. No allowed $c$ gives equality at $\sigma=2/3$. Thus the only unbounded-label families left by the reciprocal estimate have two original labels $(4,3),(4,5)$ or $(3,3)$. Other signed Diophantine restrictions still apply to these candidates.

## A finite list for every prime cutoff

For $H\ge D_L^{78}$ the two smaller indices $a,b$ lie among the fourteen bounded pairs. Reorder the three terms into these index slots, retaining their signs $\epsilon_i$ from $X+Y-H=0$. Primitivity gives a proper integer solution of
$$
 \epsilon_1 d_1^a u_1^{2a}+\epsilon_2 d_2^b u_2^{2b}
       =-\epsilon_3 d_3 w^2 .
$$
For an odd third index $c$, $w=d_3^{(c-1)/2}u_3^c$. For a fourth power its square coordinate would be $u_3^2$. Each root divides its own original term, so $u_1,u_2,w$ are pairwise coprime, including at the coefficient primes. All coefficients are fixed nonzero integers once $d_i,a,b$ and the height slot are specified. Each prime up to $L$ has four choices, absence or one of the three slots. There are at most $42\cdot 4^{\pi(L)}$ equations using the fourteen pairs and three height slots, and one may omit choices with $d_i\ne1$ at $k_i=2$.

For every such signed equation the reciprocal sum is at most $1/4+1/6+1/2=11/12<1$. Darmon–Granville's Theorem 2 gives finitely many proper triples. Each triple fixes the three term magnitudes on the display and their maximum $H$. Relaxing the third label to a square and allowing a unit root therefore preserves finiteness. Together with the explicitly bounded range $H<D_L^{78}$ this proves the theorem. Repetition of an equality or of a presentation does not affect the set of heights. More precisely, every fixed $L$ occurs as an upper bound for $P$ at only finitely many distinct heights. An unbounded set of heights has unbounded $P$, and a sequence with $H\to\infty$ has $P\to\infty$. [Darmon–Granville, introduction and Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3) · [Formal arithmetic](../lean/OddMultiplicityHeight.lean)

## Why a height algorithm is still missing

The finiteness proof uses Faltings. Even an upper bound for the number of triples gives no stopping height when fewer than that many are found. To obtain a terminating procedure from this reduction, it would suffice to bound the coordinates of the eligible proper points on the displayed equations effectively in their coefficients and indices. Their maximum term heights and $D_L^{78}$ would then give a computable answer.

For example, take the two true cube slots and an odd third label $p\ge5$. On this same equation put $t=u_1/u_2$ and $y=w/u_2^3$. They satisfy
$$
 \epsilon_1d_1^3 t^6+\epsilon_2 d_2^3=-\epsilon_3d_3 y^2.
$$
The reduced denominators are exactly $u_2$ and $u_2^3$. At $\ell>L$ dividing $u_2$ the original multiplicity on its cube is $6v_\ell(u_2)$, which passes the hypothesis on $P$. In fact the original powers and $H\le R^3$ give
$$
 H^{1/3}\le R\le D\,\operatorname{rad}(u_2)u_1u_3
       \le D\,\operatorname{rad}(u_2) H^{1/6+1/(2p)} .
$$
Thus $\operatorname{rad}(u_2)\ge H^{1/15}/D$, and the same holds for $u_1$. If $H>D_L^{30}$, these two charts would each have a denominator prime above $L$. The equation therefore does not furnish the fixed set of allowed denominator primes needed for an integral-point bound in these charts. This is a conditional restriction on genuine solutions; the argument constructs none. The height ceiling from $P$ alone and the range $H>R^3$ remain outside the effective conclusion.
