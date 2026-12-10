# A joint restriction on the three power multiplicities

Let $X+Y=H$ with $X,Y,H$ nonzero, pairwise coprime integers. Put $T=|XYH|$ and $n_\ell=v_\ell(T)$. In a Beal equality each $n_\ell$ equals the exponent of the unique term containing $\ell$ times the valuation of its base. For an auxiliary prime $p$, write $\chi_p$ for the Legendre symbol and $S_p=\prod_{\ell\text{ odd prime},\ p\nmid n_\ell}\ell$ for the product of the retained odd primes.

**Theorem.** Suppose $p\ge7$, $n_2\ge3$, and **3 and 5 are exactly the odd primes for which $p\nmid n_\ell$**. The primes occurring to multiples of $p$ can be arbitrarily large or numerous. Every equality satisfies the following necessary conditions.

| Multiplicity of 2 | Lowered level | Necessary condition |
| --- | ---: | --- |
| $n_2\ge5$, $n_2\not\equiv4\bmod p$ | 30 | $\chi_p(n_2-4)=\chi_p(3n_3)=\chi_p(n_5)$ |
| $n_2\ge5$, $n_2\equiv4\bmod p$ | 15 | Impossible |
| $n_2=4$ | 15 | $\chi_p(n_3)=\chi_p(n_5)$ |
| $n_2=3$ | 120 | $\chi_p(n_3n_5)\in\{1,\chi_p(2)\}$ |

**An explicit family with three varying exponents.** For every prime $p\ge7$ and $r,s\ge3$, a primitive equality
$$
(3a^p)^r+(5b^p)^s=C^p
$$
requires $\chi_p(-3r)=\chi_p(-s)=1$. There is no bound on $a,b,C$ or their prime factors. Indeed whichever term is even has $p\mid n_2$. When $p\nmid rs$ we have $S_p=15$, $n_3\equiv r$ and $n_5\equiv s\bmod p$. The first row gives both conditions. If $p\mid rs$, the possible levels are $2,6,10$, whose weight-two newspaces vanish. Thus, for primes $r,s\ne p$, only one quarter of the ordered nonzero residue classes for $(r,s)$ survive. With $r=4$, quadratic reciprocity gives $\chi_p(-3)=1$ exactly when $p\equiv1\bmod3$. This excludes every $p\equiv2\bmod3$ in range for every $s\ge3$. With $s=4$, $p\equiv1\bmod4$ is necessary. Repetition $r=s$ requires $\chi_p(3)=1$, and either $r=p$ or $s=p$ is impossible.

**A different placement of the even term.** Take $A=2a^p$, $B=3b^p$, $C=5c^p$, with pairwise coprime positive bases, and consider $A^r+B^s=C^u$. If $r,s,u\ge5$ are primes different from $p$, then $n_2\equiv r$, $n_3\equiv s$, $n_5\equiv u\bmod p$. The first two rows require $r\not\equiv4$ and $\chi_p(r-4)=\chi_p(3s)=\chi_p(u)$. Of the $(p-1)^3$ ordered triples of nonzero exponent residues, the fraction passing is $(p-2)/(4(p-1))$. For each of the $p-2$ allowed residues of $r$, exactly half the choices for $s$ and half the choices for $u$ give the required signs. At $p=7$ this excludes **171 of the 216 residue triples** in this family. Dirichlet's theorem allows each exponent to run independently through arbitrarily large primes in its class.

The table has no distinctness requirement. For example take $A^p+B^p=(15D^p)^u$ with $D$ odd and $p\nmid u$. The two left bases can have unrestricted prime factors. Here $n_2\equiv0$ and $n_3\equiv n_5\equiv u\bmod p$. A primitive solution requires both $\chi_p(3)=1$ and $\chi_p(-u)=1$. If $p\mid u$, Fermat's last theorem applies. For an even fourth power in the preceding $A=2a^p$ family, $r=4$ and $p\nmid su$ require $a$ odd and $\chi_p(s)=\chi_p(u)$. Fourth powers in an odd term use its actual multiplicities in the same table.

## Why one isomorphism constrains three primes

Permute the terms of $X+Y-H=0$ and choose the overall sign to obtain $a+b+c=0$, $a\equiv-1\bmod4$, $b$ even. The Frey curve is $E(a,b):y^2=x(x-a)(x+b)$. Its root differences have absolute values $|a|,|b|,|c|$. This is where exact addition enters. After extracting $p$th powers from $a,b,c$, the remaining coefficients are prime to $p$ because $p\ge7$ and $p\mid n_p$. Kraus's conductor, weight and irreducibility lemmas give a weight-two irreducible representation, of the exact level in the table and trivial nebentypus. Modularity and level lowering produce a newform at that level. At $\ell=3,5$ the reduction is multiplicative and $v_\ell(\Delta_{\min}(E))=2n_\ell$. If $n_2\ge5$ it is also multiplicative at 2, with $v_2(\Delta_{\min}(E))=2(n_2-4)$. [Kraus, §§3–4, especially (16) and Lemmas 2–5](https://doi.org/10.4153/CJM-1997-056-2) · [Modularity over $\mathbb Q$](https://math.stanford.edu/~conrad/papers/tswfinal.pdf)

The newspaces at $15,30,120$ have dimensions $1,1,2$. Modularity identifies their forms with the following curves $F=E(a,b)$. The two at 120 have different $a_5$. Thus the list exhausts the possibilities and $E[p]\simeq F[p]$ globally for one listed $F$. Irreducibility makes the isomorphism valid before semisimplification. [Level 15](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/15/2/a/) · [Level 30](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/30/2/a/) · [Level 120](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/120/2/a/)

| Conductor of $F$ | $(a,b)$ | $v_2,v_3,v_5$ of $\Delta_{\min}(F)$ | $a_2,a_3,a_5$ |
| ---: | --- | --- | --- |
| 15 | $(15,-16)$ | $(0,2,2)$ | $(-1,-1,1)$ |
| 30 | $(27,-32)$ | $(2,6,2)$ | $(-1,1,-1)$ |
| 120 | $(3,-8)$ | $(10,2,2)$ | $(0,1,-1)$ |
| 120 | $(-25,24)$ | $(10,2,4)$ | $(0,1,1)$ |

At a multiplicative prime $\ell\ne p$ where $p\nmid v_\ell(\Delta_{\min}(E))$, the square class of the Weil-pairing multiplier of any isomorphism $E[p]\to F[p]$ is the ratio of the two minimal discriminant valuations, up to inversion. Indeed, in Tate bases with the same pairing the same tame inertia element has upper right entries $n=v_\ell(\Delta_{\min}(E))$ and $n'=v_\ell(\Delta_{\min}(F))$ modulo $p$, diagonal entries one and lower left entry zero. An unramified quadratic twist leaves inertia unchanged. An intertwiner $M$ must have lower left entry zero and satisfies $\det(M)n=n'd^2$, where $d$ is its lower right entry. A global isomorphism has one multiplier at every place. Applying this at $2,3,5$ gives the first row and at $3,5$ gives the last two. In the second row, $E$ is multiplicative at 2 and $F$ has good reduction there. Its trace $-1$ would be congruent to $3$ or $-3\bmod p$, impossible for $p\ge7$. [Freitas–Kraus, Theorem 13](https://arxiv.org/pdf/1607.01218#page=19) · [Lean determinant identity](../lean/ThreePowers.lean) · [Kraus, congruence (6)](https://doi.org/10.4153/CJM-1997-056-2)

At level 120 one can select the curve using split reduction. At a multiplicative prime with nontrivial residual inertia, the quotient by the unique inertia-fixed line has unramified character taking Frobenius to $a_\ell=\pm1$. Thus $E$ must split at 3. If $a_5(E)=-1$, the square class $\chi_p(n_3n_5)$ is $1$. If $a_5(E)=1$, it is $\chi_p(2)$. [Tate representation, Freitas–Kraus, Proposition 12](https://arxiv.org/pdf/1607.01218)

The table can be reproduced in PARI/GP.

```gp
print(apply(N->mfdim(mfinit([N,2],0)),[2,6,10,15,30,120]))
curves = [[15,-16],[27,-32],[3,-8],[-25,24]];
for(i=1,#curves, [a,b]=curves[i]; E=ellinit([0,b-a,0,-a*b,0]); \
  D=ellminimalmodel(E).disc; print([ellglobalred(E)[1], \
  apply(l->valuation(D,l),[2,3,5]), apply(l->ellap(E,l),[2,3,5])]))
```

## An exclusion that every fixed modulus misses

The smooth projective curve
$$
8x^7+729y^7=25z^7
$$
**has points over every completion of $\mathbb Q$ and has no rational point.** A rational point on a coordinate axis would equate a ratio of two coefficients to a signed seventh power, which their valuations forbid. Scale a putative remaining point to primitive integers. At each of $2,3,5$ only the term with the corresponding coefficient can be divisible by that prime. Otherwise both other variables would be divisible and the valuation of the coefficient term, with unit variable, would be strictly between zero and seven. Outside these primes, divisibility of two terms forces a common factor of all three variables. Thus the terms are pairwise coprime and $(n_2,n_3,n_5)\equiv(3,6,2)\bmod7$.

If $x$ is even, $n_2\ge10$. The first row would require $-1$ and $3\cdot6\equiv4\bmod7$ to have the same square class. If $x$ is odd, $n_2=3$, while $6\cdot2\equiv5\bmod7$ is a nonsquare and $2$ is a square. This contradicts the last row. [Lean square-class checks](../lean/ThreePowers.lean)

For local solubility all three coordinates can be units at every finite place. At $2,3,5$ the seventh-power map on units is bijective. Set $z=1$ and solve for a unit opposite the term with divisible coefficient, fixing the other unit to one. At 7 the Lean certificate gives a solution with $z=1$ modulo $343$. The derivative in $y$ has valuation one, so Hensel's lemma gives a 7-adic solution. At a good prime $\ell\not\equiv1\bmod7$ the seventh powers permute the nonzero residues, so one can choose two nonzero summands with the prescribed nonzero sum. For every prime $\ell<1000$ with $\ell\equiv1\bmod7$, Lean verifies that the same two integers work modulo $\ell$ with $z=1$ and are units there. These good points lift by Hensel's lemma. At larger good primes the genus is 15 and the Hasse–Weil lower bound $\ell+1-30\sqrt\ell$ exceeds 21, the maximum number of points on the three coordinate axes. There is a positive real point. [Lean local certificates](../lean/ThreePowers.lean) · [Kraus on local points and the Weil bound for Fermat curves, §2](https://arxiv.org/pdf/2505.08363#page=2)

Consequently, for all positive exponents $(r,s,u)\equiv(3,6,2)\bmod7$ the bases $A=2a^7$, $B=3b^7$, $C=5c^7$ cannot give equality. Substituting $x=2^{(r-3)/7}a^r$, $y=3^{(s-6)/7}b^s$, $z=5^{(u-2)/7}c^u$ would give a rational point. In particular $(17,13,23)$ is one of infinitely many triples of independent prime exponents excluded on these bases.

For such prime exponents and **every fixed $M$**, there are nevertheless infinitely many triples of distinct primes $a,b,c>5$ of this shape with
$$
0<C^u-A^r-B^s=o(C^u),\qquad M\mid C^u-A^r-B^s .
$$
To see this, start with an all-unit point over $\mathbb Z_\ell$ of $2^r U^7+3^s V^7=5^u W^7$ at each $\ell\mid M$. Away from $2,3,5$ this is the displayed septic by scaling its coordinates by units. At $2,3,5$ the same unit argument works with the new coefficients. One common unit $\lambda$ makes $\lambda U,\lambda V,\lambda W$ respectively $r$th, $s$th and $u$th powers. Indeed take $\lambda=U^{i}V^{j}W^{k}$ where $i\equiv-1\bmod r$, $i\equiv0\bmod su$, with $j,k$ given by cyclic permutation. Pairwise coprimality of $r,s,u$ gives these integers. Hence the desired bases have invertible residue classes for $a,b,c$ modulo $M$. Take unbounded primes $c$ in their class. For $H=(5c^7)^u$, choose primes $a,b$ in their classes just below $\big((H/2)^{1/r}/2\big)^{1/7}$ and $\big((H/2)^{1/s}/3\big)^{1/7}$. The prime number theorem in fixed progressions gives the limits. Distinct growth rates ensure pairwise coprimality for large $c$. The previous support tests also allow these triples at every auxiliary prime. At least one of $3,5$ retains its multiplicity because $s,u$ are distinct primes. The height test allows them since the logarithms of both odd bases grow proportionally to $\log H$. [Earlier tests and prime-in-progression argument](ThreePowers.md#a-test-at-a-surviving-signature)

## A progression for every odd support

**Theorem.** Fix any odd squarefree $S>1$. There is an explicit positive-density progression of primes $p$ such that, whenever $S_p=S$ and $n_2\ge3$, all $\chi_p(n_\ell)$ for $\ell\mid S$ are equal. When $n_2\ge5$ a primitive equality further requires $n_2\not\equiv4\bmod p$ and
$$
\chi_p(n_\ell)=\chi_p(n_2-4)\qquad(\ell\mid S).
$$
In particular if $p\mid n_2$, **every retained odd multiplicity must be a quadratic nonresidue**. The progression depends only on $S$, independently of all three exponents and the primes removed in level lowering.

Here is one choice. Put $d=256S$,
$$
J(S)=\left\lceil\frac{(3/2)d(\log d)^2+65}{\log 2}\right\rceil,\qquad
D(S)=8\prod_{3\le q\le J(S),\ q\ {\rm prime}}q .
$$
Take all primes $p\equiv-1\bmod D(S)$ above $\max(5,K(S),K(2S),K(8S))$, with $K$ the explicit Kraus threshold. This progression has prime density $1/\varphi(D(S))$. Since $J(S)>S$, we have $p\nmid S$. Quadratic reciprocity makes every positive integer at most $J(S)$ a square modulo $p$. Indeed $\chi_p(2)=1$, and for each odd prime in the product the two signs from $p\equiv-1\bmod q$ and $p\equiv3\bmod4$ cancel. Also $\chi_p(-1)=-1$. [Threshold $K$](ThreePowers.md#a-modular-restriction-on-prime-multiplicities) · [Kraus, Theorem 4](https://doi.org/10.4153/CJM-1997-056-2)

The lowered level $N$ is $8S$ when $n_2=3$, $S$ when $n_2\equiv4\bmod p$, and $2S$ otherwise. Kraus's theorem gives a curve $F$ of precisely this conductor with full rational 2-torsion and $F[p]\simeq E[p]$. If $n_2>4$ and $n_2\equiv4\bmod p$, $F$ has good reduction at 2. Its trace has absolute value at most $2\sqrt2$ and cannot equal $\pm3\bmod p$. This last exclusion holds for every $p>\max(5,K(S))$ with $p\nmid S$, independently of the progression. Scale the distances between its ordered rational roots to coprime positive adjacent distances $v,w$, with total $h=v+w$. The invariant
$$
j(F)=2^8(v^2+vw+w^2)^3/(vwh)^2
$$
has negative valuation at every odd prime of $vwh$. Hence $v/h,w/h$ are units outside the primes of $2S$ and sum to one. Von Känel's unconditional bound gives $\log h\le(3/2)d(\log d)^2+65$, since the prime product is $2S$. Each prime divides at most one of $v,w,h$, so its multiplicity in $vwh$ is at most $J(S)$. At every $\ell\mid S$, and also at 2 when $N=2S$, the conductor exponent of $F$ is one, so the reduction is multiplicative. Its minimal discriminant valuation is $-v_\ell(j(F))$, equal to $2v_\ell(vwh)$ at these odd primes and $2(v_2(vwh)-4)$ in the multiplicative case at 2. At every place used this is twice a positive integer at most $J(S)$, so all the comparison valuations have the same square class. The multiplier comparison proves the theorem. [Von Känel, Corollary 7.2](https://doi.org/10.1112/tlms/tlu003) · [Freitas–Kraus, Theorem 13](https://arxiv.org/pdf/1607.01218#page=19)

**A squarefree-base consequence.** For each integer $L\ge3$, one explicit positive-density progression excludes
$$
A^4+B^s=C^p,\qquad A>1\ \text{odd and squarefree},\quad B\ \text{odd},
\quad \operatorname{rad}(AB)\le L
$$
for every $s\ge3$ and all coprime bases. Use $D(L)$ given by the same formula and the maximum of the finitely many $K(2S)$ for odd squarefree $1<S\le L$ (only level $2S$ occurs here). Here $C$ is even, $p\mid n_2$ and $S_p\mid\operatorname{rad}(AB)$. Every prime of $A$ remains with square multiplicity $4$. The contradiction holds also when $s=p$, in which case $\operatorname{rad}(A)\le L$ suffices and $B$ can have arbitrary prime factors. More generally for odd squarefree $A,B>1$ and $p\nmid rs$, the same progression forces $\chi_p(r)=\chi_p(s)=-1$ in $A^r+B^s=C^p$ with $\operatorname{rad}(AB)\le L$. The size of the even base and its prime divisors are unrestricted.

## What remains for full Beal

Only finitely many auxiliary primes force comparison to a curve of smaller conductor. With $n_2\ge5$ and $p\nmid S_p$, if $p$ divides neither $n_2-4$ nor any positive odd-prime multiplicity, the original Frey curve already has the lowered conductor. Its identity isomorphism then passes every multiplier comparison. An exclusion at that level would need an independent restriction on curves of the original conductor. At $n_2=3$ or $4$ the dyadic conductor is unchanged, so only the odd multiplicities can produce a drop. For squarefree bases of reduced exponents $r,s,u$ with even-term exponent $k\ge5$, this confines the candidates for strict lowering in weight two to prime divisors of $(k-4)rsu$. For $k=3,4$ they divide $rsu$. Infinitely many primes in a progression therefore need not give one usable prime for a particular triple. [Kraus, §3, Remark 1 and §4](https://doi.org/10.4153/CJM-1997-056-2)

For example, in the earlier squarefree near equalities $A^3+B^4\approx(2q)^{11}$ with $A,B,q$ distinct primes greater than 11, the only candidates $p\ge5$ for strict lowering in this weight-two argument are 7 and 11. If an equality had those factorizations, the level at 7 would drop by the factor 2 to $ABq$, and at 11 by the factor $q$ to $2AB$. Both levels grow without bound and the explicit thresholds exceed the prescribed primes. For the other primes covered by the progression theorem, the retained multiplicities are at most 11 and are all squares modulo $p$ by construction. A general exclusion here needs control of the matching newforms at these actual primes and growing levels, or another source of global information. [Near equalities at a surviving signature](ThreePowers.md#a-test-at-a-surviving-signature)

For a squarefree even base $2q$, any auxiliary prime $p\ge5$ removing 2 divides $u-4$. Replacing the required multiplicity $u$ at $q$ by $1$ then preserves both its presence in $S_p$ and its square class, since $u\equiv4\bmod p$. An actual two-power equality realizes this ambiguity.
$$
1663^3+223^4=2^{11}\cdot3453181.
$$
All three odd numbers are prime. At $p=7$ the Frey curve $E(1663^3,-2^{11}\cdot3453181)$ has conductor $2N$, $N=1663\cdot223\cdot3453181=1280608720669$. Its minimal discriminant valuation at 2 is 14. It is split there since the integral model obtained by $x=4x',\,y=8y'+4x'$ reduces to $y'^2+x'y'=x'^3$ with two distinct tangent lines. Level lowering therefore **produces** a newform at $N$ with $a_2(f)\equiv3\bmod\lambda$ for some $\lambda\mid7$. This coefficient is nonrational, since a rational newform coefficient at 2 is integral with absolute value at most $2\sqrt2$. The two left powers, level, trace condition at 2 and square classes of the odd multiplicities all survive this test. The right odd prime $q=3453181$ occurs once. Characteristic 11 distinguishes the two multiplicities at $q$. In the example $v_q(\Delta_{\min})=2$ gives nontrivial inertia on $E[11]$. A right term $(2q)^{11}$ would give valuation 22 and trivial inertia there. Enforcing this removal of $q$ at the prescribed characteristic, together with the constraints from the same curve at 7, remains open at unbounded levels. [Lean identity and primalities](../lean/ThreePowers.lean) · [Kraus, §3, congruence (6)](https://doi.org/10.4153/CJM-1997-056-2)

Halberstadt and Kraus prove a related positive-density result for each **fixed triple of odd pairwise coprime coefficients** in a diagonal Fermat equation. For squarefree bases an odd-coefficient reduction forces $p\mid k$, selecting a single possible odd prime when $k$ is odd and none when $k=4$. Their density theorem also leaves membership of this specified prime unresolved. [Halberstadt–Kraus, pp. 169–170 and §2](https://doi.org/10.1515/crll.2002.058)

A complementary restriction with arbitrary support follows from Pastén's divisor bound. Set $R=\operatorname{rad}(T)$. For each $\epsilon>0$ every primitive equality satisfies
$$
\prod_{\ell\mid T}(1+n_\ell)=\tau(T)<K_\epsilon R^{8/3+\epsilon}.
$$
If $n_\ell\ge\ell^3$ at every $\ell\mid T$ outside a fixed squarefree $F$, the left side is at least $(R/\gcd(R,F))^3$. Taking $\epsilon=1/6$ gives $R<K_{1/6}^{6}F^{18}$. No numerical value of $K_{1/6}$ is needed for this exclusion of unbounded support. For positive Beal equalities with squarefree bases, even with growing exponents, the earlier height estimate already gives $\tau(T)\le R^{2+o(1)}$ as $R\to\infty$. Indeed put $h=\log R$ and $m=\omega(R)$. Then $\log H\le h^{3+o(1)}$, $R\ge(m+1)!$ gives $m\le(1+o(1))h/\log h$, and AM–GM gives $\log\tau(T)\le m\log(1+3\log H/(m\log2))$. This last bound increases with $m$ at fixed $H$. Substitution gives $(2+o(1))h$. Thus neither the divisor estimate nor the fixed-coefficient comparison covers the remaining squarefree cases. [Pastén, Theorems 1.10–1.11](https://arxiv.org/pdf/1705.09251#page=9) · [Height bound](ThreePowers.md#a-height-restriction-from-the-even-term)
