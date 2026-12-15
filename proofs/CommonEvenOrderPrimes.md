# A common order prime on the even term

Let $M_1+M_2=M_3=H$ be a positive primitive equality in nonunit powers. Write $M_a=d_a z_a^2$ with $d_a$ squarefree, $D=d_1d_2d_3$ and $A=(d_1,d_2,-d_3)$. The $d_a$ are pairwise coprime. Write $E=M_k=w^s$ for the unique even term, with $s=4$ or an odd prime. Choose distinct odd prime labels $p,q$ on the two odd terms $M_i,M_j$. If $H$ is odd, name the summand label $p$ and the height label $q$. Put $K_i=\mathbb Q(\sqrt{-A_jA_k})$ and $\chi_i(\ell)=(-A_jA_k/\ell)$, and interchange $i,j$ for $K_j,\chi_j$. The symbol is $+1$ for a square radicand.

**Theorem.** Take $p,q>\max(5,3D)$. Suppose the intrinsic ratio of each odd term is a power of its own label in its intrinsic field. The imaginary ratio and any rational split case satisfy this hypothesis automatically. Let $J$ be the product, **with full multiplicities in $E$**, of its primes $\ell\nmid 2Dpq$ satisfying
$$
              p\mid\ell-\chi_i(\ell),\qquad q\mid\ell-\chi_j(\ell).
$$
Set $E_{2D}=\prod_{\ell\mid 2D}\ell^{v_\ell(E)}$, $\mu=\operatorname{lcm}(2,s)$, $\rho_r=1+2\mathbf1_{r\mid E}/(\mu-2)$ for $r=p,q$, and $\tau=1$ if $E=H$, $\tau=p/(p-1)$ if $H$ is odd. Then
$$
 J\ \ge\ G\ \ge\ E_{2D}\,E^{\,1-\rho_p/p-\tau\rho_q/q}>1.              \tag{1}
$$
Here $G$ is the full product on primes of the two ordinary trace cofactors in common. It is a $\mu$th power, and its primes have the simultaneous exact depths in (5) below. In particular this gives an actual prime on $w$ in either placement, even if $E$ is the smaller summand. The exponents and all prime supports can vary. From the two actual trace roots onward the proof only needs $p,q\ge5$ and $\gcd(pq,D)=1$.

## Which roots the equality supplies

For cyclic $(i,j,k)$ the ratio is $R_i=(A_jz_j+\lambda z_k)/(A_jz_j-\lambda z_k)$, $\lambda^2=-A_jA_k$. Changing the sign of $\lambda$ inverts the ratio. Interchanging the two companions gives the same ratio up to inversion and sign, since one can multiply the two linear forms by $\lambda/A_j$ and reverse one sign. For odd $r$ these operations preserve having an $r$th root. Use the normalization $m=2\operatorname{lcm}_a h(K_a)$, taking $h(\mathbb Q)=1$. Indeed $h(K_a)\le 3D$ for every allocation. The quadratic discriminant has magnitude at most $4D$. Each ordinary ideal class has an integral representative of norm $\le 2\sqrt D$ by Minkowski. The number of ideals of norm $n$ is at most the divisor count of $n$ by prime ideal decomposition, hence at most $n$. Summing gives $h\le 2D+\sqrt D\le 3D$. Thus $p,q$ are prime to $mD$. [Minkowski bound, Milne, Theorem 4.3](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=72)

For an odd isolated term of label $r$, $R_i^m=u\beta^r$ with $u$ an ordinary unit. The dyadic correction is one. At a prime over 2 the valuation of $R_i$ is zero even if both linear forms have valuation one at a ramified prime. At a split 2 both places have valuation zero. The unequal dyadic valuations belong to an *even isolated term*. By Bézout, $[R_i^m]=0$ iff $[R_i]=0$ in $K_i^\times/K_i^{\times r}$. In an imaginary field the unit contributes zero for $r\ge5$. In a real nonsplit field, write the unit as a sign times $\nu_i^{\kappa_i}$ modulo $r$th powers for an ordinary fundamental unit $\nu_i$. The criterion is exactly $\kappa_i=0\pmod r$. [Intrinsic ideals and units](IntrinsicFactorMultipliers.md#ordinary-units-and-the-exact-finite-list-criterion)

For an odd summand $B^r=H-X$ write $H=WZ^2$, $X=Fx^2$. The integral generator $\xi=W^{(r-1)/2}(WZ+x\sqrt{WF})$ has norm $(WB)^r$. Its ideal is an $r$th power. Each prime of $B$ selects one split prime to depth $r v_\ell(B)$, and at each ramified prime over $W$ the scaling gives depth $r$, including at 2 if $W$ is even. The norm accounts for every remaining prime. Its ratio with its conjugate is the intrinsic ratio up to the preceding signs and inversions. In the quotient modulo $r$th powers,
$$
                 [\xi/\bar\xi]=2[\xi].
$$
Thus a root of the normalized ratio gives an actual $\eta^r=\xi$ in $K_i$. Both embeddings of $\eta$ are positive. If $WF=1$ both square classes are one. The positive odd integers $Z+x,Z-x$ are coprime, since $Z,x$ are coprime and of opposite parity. Their product is $B^r$, so both have positive integral roots. This gives both components of the split generator. For an odd height $C^q=F x^2+F' y^2$, the corresponding integral generator is $F^{(q-1)/2}(F x+y\sqrt{-FF'})$ of norm $(FC)^q$. The same class calculation applies with complex conjugation. Its $q$th root exists above the stated cutoff. We may put the even summand in the $F'y^2$ coordinate. [Two real orderings](LeastHeightDescent.md#the-two-real-orderings-of-the-same-pair) · [Imaginary generator](ComplementaryLehmerPowers.md#a-common-integral-generator)

## The two factorizations on the same integer

For each extracted label $r=p,q$, write $E=N_r T_r^2$ with $N_r=d_k f_r^2>0$. Here $T_r$ is the signed integral trace quotient on the $E$ coordinate. For the real extraction put $\alpha=\eta/\sqrt W$, $\beta=\bar\eta/\sqrt W$. Then $\alpha>\beta>0$, $\alpha\beta=B$, $\alpha^r=\sqrt H+\sqrt X$, $\beta^r=\sqrt H-\sqrt X$. The choices on $H,X$ respectively are
$$
          N_r=((\alpha\pm\beta)/2)^2,\qquad
          T_r=(\alpha^r\pm\beta^r)/(\alpha\pm\beta).
$$
In the split case $\alpha,\beta$ are the two positive integral roots. In the imaginary extraction the two prefactors are $F f^2,F'g^2>0$ with sum $C=H^{1/q}$. The same trace quotients use $\alpha=f\sqrt F+g\sqrt{-F'}$, $\beta=\bar\alpha$, with the minus sign on the chosen even coordinate. In particular $N_q<C$. Integrality and the square classes of the prefactors follow from the cited integral generators. [Real trace identities](LeastHeightDescent.md#the-two-real-orderings-of-the-same-pair) · [Imaginary trace identities](ComplementaryLehmerPowers.md#a-common-integral-generator)

Put $\epsilon_r=\mathbf1_{r\mid E}$ and
$$
       N_r^*=r^{2\epsilon_r}N_r,\qquad T_r^*=|T_r|/r^{\epsilon_r}.
$$
Then $E=N_r^*(T_r^*)^2$ and $\gcd(N_r^*,T_r^*)=1$. To check the corrections, the trace polynomial of odd degree quotient $r$ in $S=(\alpha\pm\beta)^2$ and signed norm $b=\pm\alpha\beta$ has leading term $S^{(r-1)/2}$, terminal term $r(-b)^{(r-1)/2}$, and intermediate coefficients divisible by $r$. The minus quotient uses $\alpha,-\beta$. On this coordinate $S=\pm4N_r$ and $b$ is coprime to $E$. At a prime dividing $N_r$ only $r$ can divide $T_r$, and then its valuation is exactly one since $(r-1)/2\ge2$. Modulo $r$, $T_r\equiv S^{(r-1)/2}$, so $r\mid E$ iff $r\mid N_r$. Both trace quotients are odd by the integral trace identities (at 2 a unit ratio cannot have order $r$ in a residue field of size at most four). All of $E_{2D}$ belongs to both corrected prefactors. Indeed the coefficient primes on $E$ divide $d_k$ and the other two square classes are coprime to $E$. [Exact correction](ComplementaryLehmerPowers.md#the-exact-power-test) · [Real trace polynomial](RealQuadraticTraces.md#varying-even-right-bases)

The whole power $E=w^s$ now forces $N_r^*$ to be an $s$th power and $T_r^*$ an $s/\gcd(2,s)$th power. If $r\mid E$ then $r\nmid D$ and $v_r(E)$ is divisible by $\mu$. Hence $v_r(N_r)=v_r(E)-2\ge\mu-2$ and in both correction cases
$$
                            N_r^*\le N_r^{\rho_r}.                         \tag{2}
$$
This uses the actual depth at the label, including when $s=r$. [Corrected power allocation](DescendedLehmerObstructions.md#allocation-on-the-actual-roots)

The two coprime factorizations give the exact common product
$$
   G=\gcd\big((T_p^*)^2,(T_q^*)^2\big)
    =\frac{E}{\operatorname{lcm}(N_p^*,N_q^*)}
    =\frac{E\gcd(N_p^*,N_q^*)}{N_p^*N_q^*}.                              \tag{3}
$$
Each prime of $G$ has its original depth and avoids $2Dpq$, even if one label occurs in the other trace cofactor. Each depth is divisible by $\mu$. Thus $G$ is a fourth power for $s=4$ and a $2s$th power for an odd label $s$.

## Size in both placements

At even height the power mean gives $N_r\le E^{1/r}$ from the plus trace for each label. At odd height $H=B^p+E=C^q$ the real minus trace gives $(\alpha-\beta)^p\le\alpha^p-\beta^p=2\sqrt E$, hence $N_p\le E^{1/p}$. Pairing the terms of $T_p=\sum_{j=0}^{p-1}\alpha^{p-1-j}\beta^j$ with their reverses gives $T_p\ge p B^{(p-1)/2}$. In particular $E\ge p^2 B^{p-1}$ since $N_p\ge1$. This controls the imaginary prefactor even for a small even summand. In detail $B\ge3$ and $E\ge2 B^{p-1}$ give
$$
        H=E+B^p\le BE,\qquad
        H^{p-1}\le B^{p-1}E^{p-1}<E^p,\qquad
        N_q<H^{1/q}<E^{p/(q(p-1))}.                                       \tag{4}
$$
In (3), $E_{2D}\mid\gcd(N_p^*,N_q^*)$. Substitute (2) and the size estimates to obtain (1). For $p,q\ge5$ one has $\rho_p,\rho_q\le2$, $\tau\le5/4$, and the exponent on $E$ is at least $1-2/5-1/2=1/10$. In particular the two ordinary cofactors must overlap. The previous two-real-trace bound used a common divisor of the square coordinate at even height. Equation (3) retains the original valuations, removes both characteristics, and (4) extends the comparison to a real and an imaginary trace. [Earlier common-trace bound (5)](RealQuadraticTraces.md#varying-even-right-bases)

## Splitting signs, depths and the surviving unit

For $\ell\mid G$, let $t_r=\alpha/\beta$ in the associated quadratic field, or take either reciprocal ratio in the rational split case. The numerator and denominator are units at $\ell$. Their reductions satisfy $t_r^r=-1$ on the plus quotient and $t_r^r=1$ on the minus quotient. The reduced ratio differs from both $1$ and $-1$ since the two coordinate prefactors are units there (the opposite coordinate is coprime to $E$). Thus it has order $2r$ or $r$ respectively. Frobenius fixes or inverts $t_r$ in the split or inert case. For $r=p$ use $\chi_r=\chi_i$, and for $r=q$ use $\chi_r=\chi_j$. In either case $2r\mid\ell-\chi_r(\ell)$ since the group order is even. This proves $G\mid J$ and $\ell\ge2\max(p,q)-1$.

At either place over a split prime or the unique inert place, normalize $v_{\mathfrak l}(\ell)=1$. The units $t_r\pm1$ show $v_{\mathfrak l}(t_r^{2r}-1)=v_\ell(T_r)$ by the trace quotient. Raising $t_r^{2r}$ to the exponent $(\ell-\chi_r(\ell))/(2r)$, a unit at $\ell$, preserves that depth. For the two actual generators at this same rational prime,
$$
 v_{\mathfrak l_r}(t_r^{\ell-\chi_r(\ell)}-1)
       =\frac{v_\ell(E)}{2}\ \in\ \frac{s}{\gcd(s,2)}\mathbb Z_{>0}
       \qquad (r=p,q).                                                      \tag{5}
$$
In particular both reductions lift to this common depth, which the even exponent can make arbitrarily demanding as $s$ grows. On *every* $\ell\mid E$ outside $2D$, the equality gives $-A_i A_j\equiv (A_i z_i/z_j)^2\pmod\ell$. Thus $\chi_i(\ell)\chi_j(\ell)=(-1/\ell)$. The signs agree at $\ell\equiv1\pmod4$ and are opposite at $\ell\equiv3\pmod4$. In both cases $pq\mid\ell^2-1$.

At odd height only the real class for the odd summand can obstruct this proof. In particular (1) follows without a unit hypothesis when $H$ and $E$ are squares. At even height each nonsplit odd summand needs its own zero residue. At most one field can split there, since splitting of both would make the even height a square equal to a sum of two odd squares, which is $2\bmod4$. There is also a test on the actual support. The original companion powers imply that $R_i$ is a local $p$th power at every place over their primes. Away from $p$ it reduces to $\pm1$ and Hensel applies. At $p$ the companion has depth at least three, giving congruence to $\pm1$ to depth at least $e_{\mathfrak p}+1$ for ramification index $e_{\mathfrak p}\le2$. Thus a fundamental unit detected as a local nonpower at any such place forces $\kappa_i=0$. The same test applies with $q$. The unconditional odd-height primitive-divisor result already precludes a pure power of two on the even summand for $q>30$. It concerns the height trace alone. [Single-trace primitive divisors](ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality) [Full local depths and exact unit test](IntrinsicFactorMultipliers.md#what-the-two-companion-powers-impose)

There is a limitation to testing a second real unit at primes of the first cofactor. Suppose $\ell\nmid2Dpq$ already satisfies the $q$ condition but fails the $p$ condition. Then *every* ordinary unit of the real $K_i$ is a local $p$th power there. Its square reduces into the norm-one group, of order $\ell-\chi_i(\ell)$ coprime to $p$. At either split place the same assertion follows in $\mathbb F_\ell^\times$. A square which is a $p$th power gives a $p$th power for the unit itself by Bézout, and Hensel lifts at $\ell\ne p$. Thus an ordinary $q$-cofactor prime missing the other order cannot detect its real unit. Interchange the two roles if needed.

Consequently failure of the common-prime conclusion requires a nonsplit odd summand with **nonzero** residue whose fundamental unit is a local power on its entire companion support. In this case write $\xi=u\gamma^r$ after principalizing its ideal root. The remaining unit has $[u/\bar u]=2[u]\ne0$ since $N(u)=\pm1$. The two polynomials $uX^r\pm\bar uY^r$ have no linear trace factor over $K_i$. In fact their dehomogenizations are irreducible there. For a root $t^r=\mp\bar u/u$, degree $n<r$ would give $(\mp\bar u/u)^n=N(t)^r$, forcing $\mp\bar u/u$ to be an $r$th power by Bézout. Thus replacing this unit by an $r$th root changes the field by degree $r$ and loses the split/inert order argument in the intrinsic field. This is irreducibility of the polynomial. Its particular value at an integer point can still have a prime of $E$ satisfying the requested congruences. The earlier Pell control has exact addition and one odd prime power. Its two companion terms have maximal exponents two and one. It leaves open what the two other *global* powers impose here. No bound on $p,q$ or unrestricted exclusion of a Beal equality follows. [Corrected integer control](IntrinsicFactorMultipliers.md#a-primitive-integer-control-with-arbitrary-real-unit-residue)

## Verification

The four new Lean declarations check the exact gcd, the integer implication in (4), the $1/10$ margin and the conic identity for the signs. The two trace scripts replay the earlier real and imaginary examples. The PARI script checks both dyadic places and the corrected Pell control. These arithmetic examples are scoped to their individual descents. [Lean source](../lean/CommonEvenOrderPrimes.lean)

```sh
lean CommonEvenOrderPrimes.lean
python3 -B verify_real_quadratic_traces.py
python3 -B verify_complementary_lehmer.py
uv run --python 3.13 --with cypari==2.5.7 python -B verify_intrinsic_factor_multipliers.py
uv run --with-requirements research/requirements.txt python -B verify_research_records.py
```

[Common-prime question](../research/results/covers.md#a-common-order-prime-on-the-even-term) · [Proved common cofactor bound](../research/results/support.md#common-cofactor-mass-on-the-even-term)
