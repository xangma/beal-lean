# A finite list of rational Frey comparisons

**Theorem.** Fix an integer $B\ge3$ (take the integer part for a real bound). Let $X+Y=H$ be a primitive positive sum of three nonunit powers with independently reduced labels $4$ or odd primes. Put $T=XYH$. Suppose some prime above $B$ divides $T$ and a prime $p>B$ divides $v_\ell(T)$ for every such prime $\ell$. This last hypothesis includes $\ell=p$ if it occurs. Define
$$
 A_B=\prod_{3\le q\le B,\ q\ {\rm prime}}q,\qquad
 d_B=2\prod_{q\mid A_B}(q+1),\qquad
 P_0(B)=\max\{4B,(1+\lceil\sqrt{d_B}\rceil)^{2d_B}\}.
$$
For $p>P_0(B)$ the normalized classical Frey curve $E$ has $E[p]\simeq F[p]$ over $\mathbb F_p$ as $G_{\mathbb Q}$-modules for a member of a computable finite list of elliptic curves $F/\mathbb Q$ depending only on $B$. The comparison has full rational 2-torsion and good reduction above $B$. It is nonisogenous to $E$, which is multiplicative at every $\ell>B$ dividing $T$. The theorem holds at every height, also for $p$ different from all three labels. The rational comparison is an application of Kraus's theorem.

## Exact level and effective removal of nonrational forms

Order $(X,Y,-H)$ as $(a,b,c)$ with $b$ even and $a\equiv-1\bmod4$. The two odd terms have opposite residues modulo four. Put $E:y^2=x(x-a)(x+b)$ and $k=v_2(T)\ge3$. At an odd $\ell\mid T$ the reduction is multiplicative and $v_\ell(\Delta_{\min})=2v_\ell(T)$. At $k=3$ the even term is an actual cube, $v_2(\Delta_{\min})=10$, and the conductor exponent at two is three for both $E$ and $E[p]$. Indeed, extracting signed $p$th powers from the three terms gives pairwise coprime remainder coefficients prime to $p$ with prime valuations below $p$. At depth three the even coefficient has valuation three and its extracted root is odd, exactly Kraus's Lemma 2(c) and Lemma 3(d). For $k\ge4$, the change $x=4x'$, $y=8y'+4x'$ gives odd $c_4'=a^2+ab+b^2$ and $\Delta'=T^2/2^8$, hence good reduction at depth four and multiplicative reduction at greater depths. [Kraus, §4, (13)–(16) and Lemmas 2–3](https://doi.org/10.4153/CJM-1997-056-2) · [Normalized model](FreyDivisionFields.md#the-common-exponent-outside-two-and-three)

At a multiplicative $\ell\ne p$ the Tate representation has nontrivial inertia exactly when $p\nmid v_\ell(\Delta_{\min})$, also after the unramified quadratic splitting twist. At $p$ the curve is semistable. Good reduction gives a finite flat $E[p]$. In the multiplicative case the Tate parameter has valuation $2v_p(T)\equiv0\bmod p$. Its Kummer class is represented by a unit, giving finite flatness, including after unramified descent. The determinant is cyclotomic at $p$. The full rational 2-torsion rules out a rational $p$-line for $p\ge5$ by the cyclic $4p$-isogeny argument. Complex conjugation has distinct rational eigenlines, so irreducibility is absolute. Modularity over $\mathbb Q$ and weight-two level lowering now give a newform of trivial character at the exact prime-to-$p$ conductor
$$
 M=2^\alpha S,\qquad S=\prod_{\substack{\ell\mid T,\ \ell\ {\rm odd}\\p\nmid v_\ell(T)}}\ell\ \mid A_B,\qquad
 \alpha=\begin{cases}
 3& k=3,\\
 0& k\ge4,\ p\mid k-4,\\
 1& k\ge4,\ p\nmid k-4.
 \end{cases}
$$
Here the ramification index at $p$ is $1<p-1$ and $\mathbb Q(\zeta_p)^+$ has degree $(p-1)/2>1$. Kraus's comparison is in $S_2(\Gamma_0(M))$. [Irreducibility and modularity](FreyDivisionFields.md#the-common-exponent-outside-two-and-three) · [Freitas–Siksek, Theorem 7 and (11)](https://arxiv.org/pdf/1307.3162#page=7) · [Kraus, §§3–4, Lemmas 3–5](https://doi.org/10.4153/CJM-1997-056-2)

Write $\mu(m)=m\prod_{q\mid m}(1+1/q)$ and $g=\dim S_2^{\rm new}(\Gamma_0(M))$. Both $M$ and $\operatorname{lcm}(4,M)$ divide $8A_B$, and $\mu(8A_B)/6=d_B$. The weight-two Sturm bound gives $g\le\lfloor\mu(M)/6\rfloor\le d_B$. For a nonrational newform $f$, Kraus's Lemma 1 gives a prime $t\le\mu(M)/6$ with $a_t(f)\notin\mathbb Q$. Bad-level coefficients are $0,\pm1$, so $t\nmid M$ and $t<p$. The residual comparison gives $a_t(f)\equiv c_t\bmod\lambda$ for a prime $\lambda\mid p$. At good $E$, $c_t=a_t(E)$, and at removed multiplicative reduction $c_t=\pm(t+1)$. This exhausts the possibilities even for $t=2$. All conjugates of $a_t(f)$ satisfy the Weil bound. Hence the nonzero integer
$$
 \big|N_{\mathbb Q(f)/\mathbb Q}(a_t(f)-c_t)\big|
 \ \le\ (1+\sqrt t)^{2[\mathbb Q(f):\mathbb Q]}\ \le\ P_0(B)
$$
would be divisible by $p$. This eliminates every nonrational target, at every coefficient prime. Kraus's Theorem 4 gives the stated rational $F$ of **exact conductor $M$ with full rational 2-torsion**, since $P_0$ dominates both bounds (7) and (8) of that paper. [Kraus, Lemma 1, Theorems 3–4 and (6)–(9)](https://doi.org/10.4153/CJM-1997-056-2)

## Computing the list from the prime bound

Sort the rational roots of a monic cubic model of $F$ and translate the middle root to zero. The two gaps have common positive rational scale times coprime integers $u,v>0$. Up to rational isomorphism the model is $y^2=x(x-du)(x+dv)$, with $d$ the scale modulo rational squares, taken squarefree. Write $h=u+v$. Its $j$-invariant is $2^8(u^2+uv+v^2)^3/(uvh)^2$. Every odd prime of $uvh$ gives a pole, hence divides $M$. Also no odd prime $q$ divides $d$. If $q\mid d$ but $q\nmid uvh$, the discriminant has valuation six. If $q\mid d$ and $q\mid uvh$, the $c_4$-valuation is two. In both cases the model is minimal at $q$ and additive, contrary to squarefree odd conductor. We may enumerate $u\le v$ and $d\in\{1,-1,2,-2\}$ since exchanging the gaps amounts to twisting by $-1$. Cyclically permuting the signed terms translates the root set. A transposition also negates it, so adjoining the same $-1$-twists covers other orderings. The exact level formula above is for the normalized ordering.

The positive rationals $u/h,v/h$ add to one and have numerator and denominator supported on primes $\le B$. Put $D=2^7\prod_{q\le B,\ q\ {\rm prime}}q$. Von Känel's bound gives $\log h\le(3/2)D(\log D)^2+65$, since the fraction $u/h$ is reduced. In particular $h\le2^J$ with $J=3D\lceil\log_2D\rceil^2+130$. Enumerating those smooth triples up to this bound and the four twists gives the required finite list. Every listed model has good reduction above $B$ by its discriminant $16d^6(uvh)^2$. For the three-power inputs the program discards triples with no prime at least five in $uvh$, as justified below. One can filter further by the possible exact conductors using Tate's algorithm. This construction needs no completeness assumption on a database. [Von Känel, Corollary 7.2](https://doi.org/10.1112/tlms/tlu003) · [Threshold and list algorithm](../scripts/fixed_frey_targets.py)

## What the comparison forces on the same equality

For $p>P_0(B)$ one has **$p\nmid T$**. Otherwise $E$ is multiplicative and $F$ good at $p$. The ordinary Tate characters exclude supersingular good reduction on $F$. The unramified ordinary quotient then gives $a_p(F)\equiv\pm1\bmod p$, with the sign allowing nonsplit reduction. As $2\sqrt p+1<p$, one gets $a_p(F)=\pm1$, whereas $4\mid \#F(\mathbb F_p)$ makes $a_p(F)$ even. This uses the comparison *at its characteristic*. [Kraus, §5, Lemma 7 and (32)](https://doi.org/10.4153/CJM-1997-056-2)

At each removed odd $\ell\mid T$, the good trace of $F$ is congruent to $\epsilon_\ell(\ell+1)$ modulo $p$. For $\ell$ on $a,b,c$, respectively, the tangent cone at the double root gives $\epsilon_\ell=(b/\ell),(-a/\ell),(a/\ell)$ in Legendre symbols. The order of $F$ or of its quadratic twist over $\mathbb F_\ell$ is positive and divisible by $4p$, by full rational 2-torsion. Consequently
$$
                       4p\le(1+\sqrt\ell)^2.
$$
In particular every odd prime $\le B$ dividing $T$ is retained, and every $\ell>B$ dividing $T$ satisfies $\ell\ge(2\sqrt p-1)^2>p$. If $k>4$ with $p\mid k-4$, good $F$ at two would have $|a_2(F)|\le2$ and $a_2(F)\equiv\pm3\bmod p$, impossible. Thus the surviving $\alpha$ is respectively $3,0,1$ at depths $3,4,>4$. [Tate trace comparison, Kraus (6)](https://doi.org/10.4153/CJM-1997-056-2)

Through the omitted-prime inequality the comparison used only a primitive sum with $8\mid T$ and the common multiplicity hypothesis. The three original powers give $\gcd_{\ell\mid T,\ \ell\ge5}v_\ell(T)\in\{1,2\}$. Therefore at least one prime $5\le\ell\le B$ divides $M$, where $F$ is multiplicative. In particular $F$ is non-CM. Inertia at this retained prime gives a transvection, so absolute irreducibility and the full cyclotomic determinant give $\operatorname{im}(F[p])=\mathrm{GL}_2(\mathbb F_p)$. For $B=3,4$ the hypotheses are impossible at every $p>B$.

On a term $U^e$ every retained odd prime has $p\nmid e v_\ell(U)$, so none lies on a $p$-labelled term. The original labels also constrain the same $F$ locally. At odd $t\le B$ with $t\nmid M$, both curves are good and the Hasse interval has length $4\sqrt t<p$. Thus $a_t(F)$ must equal the trace of $y^2=x(x-a)(x+b)$ for a **single** triple $a+b+c=0\bmod t$ of nonzero signed $e_i$th powers with the actual labels and signs. At each retained odd prime the splitting signs agree and the common Weil-pairing multiplier has square class $v_\ell(\Delta_{\min}(F))/(2e v_\ell(U))$ modulo $p$. These are tests on one reference. The torsion isomorphism gives no equality of its characteristic-zero root differences with the three original powers. [All-height multiplicity theorem](FreyDivisionFields.md#the-common-exponent-outside-two-and-three) · [Transvection and full image](FreyDivisionFields.md#the-equality-supplies-a-transvection) · [Multiplier comparison](JointMultiplicities.md#why-one-isomorphism-constrains-three-primes)

**Assuming the Frey–Mazur conjecture** with constant $C_{\rm FM}$, different conductors would exclude the branch for $p>\max(P_0(B),C_{\rm FM})$. Unconditionally the result gives the fixed list and the restrictions above. It supplies neither an upper bound on the primes of all remaining nonisogenous matches nor a large common prime exponent for every primitive equality.
