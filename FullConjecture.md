# What reaches the full Beal conjecture?

In `conjecture_iff_reduced`, each of $r,s,u$ independently ranges over $4$ and the odd primes. A counterexample is a positive primitive equality $X+Y=H$ with $X=A^r$, $Y=B^s$, $H=C^u$. Put $R=\operatorname{rad}(ABC)$, the product of the distinct primes dividing $XYH$. Every such counterexample must satisfy

$$
H\ge 2^{80},\qquad R^{105}<H^{71},\qquad R>10^7,\qquad
\text{some prime }\ell\mid R\text{ satisfies }\ell\ge59.
$$

The height cutoff comes from a published search. The last two conclusions follow from a new filter on two complete published $S$-unit tables. The upper bound on $R$ in terms of $H$ comes from the exponents. [Lean reduction](Beal.lean) · [Sikora, §2](https://arxiv.org/pdf/2410.21552#page=2) · [von Känel–Matschke, Theorem B](https://arxiv.org/pdf/1605.06079#page=8)

## How far the existing covers reach

For $A^3+B^5=C^p$ with $3\mid BC$ and $5\mid AC$, the project excludes $p=11,19$. The proof at 19 uses Wang’s automorphy preprint and a certified Artin $L$-value bound. For every prime $p\ge13$ in this case, $65708269123530\mid C$ and $A\bmod220\in\{1,89,131,219\}$. Some prime divisor of $C$ is at least $2p-1$ and is $\pm1\bmod p$. The two cyclotomic lines allow only finitely many parameters for each fixed $p$, and a density-$5/8$ set of primes requires $p\mid C$. In the separate case $15\mid A$, every prime $p\ge11$ requires $30\mid A$, $p\nmid C$ and the fixed level-135 CM comparison. Every prime factor of $B$ avoids $7,13\bmod15$, leaving a density-zero set of positive $B$. Here $B\bmod9\in\{\pm1,\pm2\}$, narrowed to $\pm1$ when $p$ is inert in $\mathbb Q(\sqrt5)$, and $p\mid B$ requires $p\equiv-1\bmod15$. Other divisibility cases and the varying exponents remain open in this approach. [Exponent 11](CuspExclusion.md) · [Exponent 19](TorusClass19.md) · [Parameter finiteness](EvenRightBase.md#finitely-many-global-parameters-for-each-exponent) · [Exponent density](VaryingPrime.md) · [Level 135](Level135.md)

**Obstruction to changing the parameter.** Set $z=-Y/X$. At the marked points $0,1,\infty$, the power equation guarantees contact orders divisible by $s,u,r$ respectively. Indeed $1-z=H/X$ and the bases are pairwise coprime. Write $n(P)$ for these multiplicities, with $n(P)=1$ elsewhere. The residual Frey line cover has projective inertia orders $5,p,3$ at $0,1,\infty$ for $p\ge11$. At the two semisimple cusps the eigenvalue ratios have orders 5 and 3. The third generator is unipotent and is nonidentity because the product of the three generators is one. Its order in characteristic $p$ is $p$. [Pacetti–Villagra Torcomian, §2.1](https://arxiv.org/html/2512.17845v1#S2.SS1) · [Project monodromy calculation](EvenRightBase.md#finitely-many-global-parameters-for-each-exponent)

Suppose a nonconstant rational change $t=f(z)$ over $\overline{\mathbb Q}$ kills all three inertia groups using just the source multiplicities. For each point $P$ over a target cusp of order $m$ this requires $m\mid e_P n(P)$, where $e_P$ is the ramification index of $f$. Indeed a local loop maps to the $e_P$-th power of the target loop. Let $d=\deg f$. The three fibres contain at least $d+2$ distinct points, since their total ramification is at most $2d-2$. In the fibre of order $m$ the number $k_m$ of unmarked points satisfies $m k_m\le d$. Consequently

$$
d+2\le3+k_3+k_5+k_p\le3+d(1/3+1/5+1/p).
$$

This gives $d\le2$. Degree two would force all $k_m=0$ while the fibres need at least four points. In degree one the three source multiplicities are divisible by the matched target primes. A reduced exponent divisible by an odd prime equals that prime. **Thus the source signature must already be $(3,5,p)$ up to permutation.** The proof concerns automatic ramification cancellation on the parameter line. Using additional global conditions or a source curve of positive genus is a different problem. [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B) · [Lean counting and divisibility lemmas](Beal.lean)

The same count limits any finite list of fixed pairs of cusp orders. For three target orders $m_i$ with $\sum_i1/m_i<1$, at least $2+d(1-\sum_i1/m_i)>2$ preimages have $m_i\nmid e_P$ in their respective fibres. Each needs a source multiplicity sharing a prime with $m_i$. Choose three distinct source primes avoiding all the fixed pair orders. Even if the third target order is a freely chosen prime, at most one source multiplicity can share it. Such a list of hyperbolic covers misses every one of these signatures. What does transfer is a local existence theorem. For pairwise coprime exponents, every parameter other than 0 and 1 is attained by nonzero solutions over every field. Testing the power equation over a finite field therefore preserves every such parameter. [Lean parameter theorem](Beal.lean)

## A height estimate that would suffice

Put $\sigma=1/r+1/s+1/u$. Then $R\le ABC<H^\sigma$ since $X,Y<H$. The published small-signature results give $\sigma\le71/105$ for a counterexample. In increasing order, the only reduced triples strictly above that threshold are $(3,3,n)$ for $n<105$ and $(3,4,4),(3,4,5),(3,4,7),(3,5,5),(4,4,4),(4,4,5)$. A largest exponent of at least 105 gives $\sigma\le 2/3+1/105=71/105$. Exact integer comparison leaves 33 unordered triples below that exponent cutoff with $\sigma>71/105$. Equality in the threshold occurs at $(3,5,7)$. [Lean radical inequality](Beal.lean) · [Laishram–Shorey, §5](https://www.isid.ac.in/~shanta/PAPERS/ABCExplicitI.pdf)

- Chen–Siksek cover the two cubes throughout the required range. Siksek–Stoll cover $(3,4,5)$. For $(3,4,7)$, the complete list for $x^2+y^3=z^7$ has $|x|\in\{3,71,2213459,15312283,21063928\}$ when $xyz\ne0$, and none is a square. Odd powers can absorb sign changes. [Chen–Siksek, §1](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=2) · [Siksek–Stoll](https://arxiv.org/abs/1103.1979) · [Poonen–Schaefer–Stoll, Theorem 1.1](https://arxiv.org/pdf/math/0508174#page=1)
- Poonen covers two fifth powers summing to a cube and two fourth powers summing to a cube. Two fourth powers summing to a fifth power would give $x^4+(y^2)^2=z^5$. A difference of two coprime positive fourth powers cannot be a nontrivial perfect power. These account for both placements of the even exponents. Fermat’s theorem covers $(4,4,4)$. [Poonen, Theorem 2](https://doi.org/10.4064/aa-86-3-193-205) · [Bennett–Ellenberg–Ng, Theorem 1](https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf) · [Bennett, introduction](https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf)

Sikora’s exhaustive range covers $H<2^{80}$ for these reduced exponents. Each nonunit base then has exponent below 80 and a unit can be written as a cube. Each of the ten listed Fermat–Catalan equalities has a term with a prime of multiplicity exactly two. [Published search range](https://arxiv.org/pdf/2410.21552#page=2) · [Multiplicity witnesses](verify_full_support.py)

One sufficient **unproved** estimate is $H\le2^{16}R^{7/6}$ for positive coprime $X+Y=H\ge2^{80}$ where every prime dividing $XYH$ occurs at least three times and at least two terms are perfect powers with exponents $\ge3$. A counterexample satisfies these hypotheses. The estimate would give $H^{90}\le2^{1440}R^{105}<2^{1440}H^{71}$, hence $H<2^{1440/19}<2^{80}$. More generally an effective $H\le K R^\kappa$ with $0<\kappa<105/71$ gives the finite range $H<K^{1/(1-71\kappa/105)}$, which must then be discharged. Ordinary $abc$ gives an unspecified cutoff. The unconditional Stewart–Yu estimate $\log H\ll R^{1/3}(\log R)^3$ does not bound $H$ after substitution, even for $(3,4,11)$ where $\sigma=89/132$. [Lean cutoff implication](Beal.lean) · [Pasten, §1, including Stewart–Yu and refinements](https://arxiv.org/pdf/2312.03566#page=2)

The common elliptic curve for all signatures is $E:y^2=x(x-X)(x+Y)$, with discriminant $16(XYH)^2$. Test it at $(3,4,11)$. For every prime $\ell\ne2,11$, take $A=1+\ell$, $B=\ell$ and lift $C\equiv1\bmod\ell$ by Hensel. At $\ell$ the invariant $c_4=16(X^2+XY+Y^2)$ is a unit and the discriminant has valuation 8. Tate uniformization gives nontrivial inertia on $E[q]$ for every odd prime $q\ne\ell$. Thus even the actual local power equation permits arbitrarily large primes in the residual conductor. To obtain a constant level from this elliptic curve one would already need a global restriction on the prime divisors of the fourth-power base or their multiplicities. [Tate-curve inertia criterion](https://eprints.whiterose.ac.uk/132166/1/FLT_version6.pdf)

Zhou’s IUT-based reduction also retains $(3,4,11)$ among its 2,446 remaining signatures. The height and support inequalities above use independent inputs. [Zhou, Corollaries B and 4.9](https://arxiv.org/html/2510.05448v1)

The four necessary height and support conditions at the top of this note are simultaneously attained by Rubin’s coprime equality

$$
5^{22}\,79\cdot45949+3^2\,13^{18}\,61^3=2^{23}\,17^4\,251^2\,1733^3.
$$

Here $R=638585132439633990$ and $H^6>2^{96}R^7$. The first term has valuation one at 79. This rules out the proposed estimate even on the high-quality tail if the power assumptions are dropped. The proposed restricted domain also has inputs above the cutoff. Start from $a+b=c$ with $(a,b,c)=(2^3 3^5 73^3,271^3,919^3)$. Cohn’s doubling gives
$(271(a+c))^3+(919(a-b))^3=a(b+c)^3>2^{100}$. This primitive cube-full triple satisfies the proposed inequality. The third term has valuations 6 and 5 at 2 and 3, so it is not a perfect power. [De Smit’s abc tables](https://pub.math.leidenuniv.nl/~smitbde/abc/?set=4) · [Nitaj](https://doi.org/10.1112/blms/27.4.317) · [Cohn’s doubling formula](https://pub.math.leidenuniv.nl/~smitbde/edu/bachsem/3-powerful_abc-triple.pdf) · [Exact checks](verify_full_support.py)

## What the complete support tables decide

Von Känel–Matschke determine all positive coprime $X+Y=H$ with $R\le10^7$ or with all prime factors of $R$ at most 53. For each solution in these two tables, $R^3\nmid XYH$. There are 432,408 and 1,663,449 entries, with 50,626 in common. This excludes **2,045,231 distinct triples** and both entire prime-support ranges, at every height. Run `python3 -B verify_full_support.py` to download the pinned tables and check their hashes, the exact radicals and the divisibility test. Completeness comes from the authors’ Theorem B. [Theorem B](https://arxiv.org/pdf/1605.06079#page=8) · [Authors’ data](https://bmatschke.github.io/solving-classical-diophantine-equations/) · [Verifier](verify_full_support.py)

Using the three powers gives an unconditional restriction on the even base and, for bases of bounded prime multiplicity, a polynomial bound for $\log H$ in terms of $\log R$. An independent argument with the common Frey curve excludes some patterns of prime multiplicities with unbounded prime support. The sufficient height bound above remains open. A family at $(3,4,11)$ locates the gap even for squarefree bases. [Proofs and tests](ThreePowers.md)

The exponent-31 checkpoint is `1e422d0`. Every one of its 15 candidate division fields passes the tests at 31 and 683 for some cubic base. Both finite jobs finished. The genus-eleven cover at $p=11$, $15\mid A$ still needs a test for eligible nonboundary points. Neither calculation is running. [Exponent-31 certificate](VaryingPrime.md#a-condition-on-the-actual-cubic-base-at-31-and-683) · [Genus-eleven cover](Level135.md#an-explicit-global-cover-at-exponent-11)
