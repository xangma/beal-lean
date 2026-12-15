# What the one-target abc argument costs for Beal

[Search question](../research/results/abc.md#effective-abc-at-the-beal-search-threshold) · [Conditional cutoff](../research/results/abc.md#smaller-conditional-abc-cutoff-for-three-powers) · [Necessary probe size](../research/results/abc.md#minimum-size-for-the-one-target-abc-probes)

A better choice of parameters in the external argument still gives a tower. Even after relaxing its parameter requirements, **the particular integer probes and replacement estimates below require a height above $2^{5376}$**. This is a lower bound on where that proof can be applied. It gives no new lower bound for counterexamples. The conclusion concerns a specified proof mechanism, with no lower bound on the complexity of other proofs or searches.

All external references below are to [OpenAI's repository at 0a7d702](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). We read the sources without rebuilding the external development. The cutoff results assume the indicated external implications. The obstruction uses only explicit definitions and inequalities and is independent of the truth of abc.

## The conditional interval

Let $X+Y=H$ be any positive primitive equality in three nonunit powers. Take $X\le Y$ and write $h=\log H$, $R=\operatorname{rad}(XYH)$, $r=\log R$, with natural logs. These $h,r$ are called $H,R$ in the [formal rational triple](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/Base.lean#L16-L36). Primitivity gives pairwise coprimality. The [existing reductions](FullConjecture.md#a-height-estimate-that-would-suffice) give $h\ge80\log2$, $r<71h/105$, and $R>10^7$ on the surviving range. No label, order of labels or prime support is fixed.

Write $\mathcal T_0(x)=x$, $\mathcal T_{i+1}(x)=2^{\mathcal T_i(x)}$. With increment $1/3$, [the paper's Theorem A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L123-L136) gives $H\le\mathcal T_6(4\cdot10^{15})$ because $R^{4/3}<H^{284/315}$. The [separate strict log theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L20-L28) permits $\eta=34/105\in(0,1/2)$ directly. Its conclusion $r>(1-\eta)h$ contradicts the radical bound even with equality at the **height** threshold. By [the formal definitions](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Statement.lean#L28-L49) this gives
$$
 h<2^{D^3},\qquad D=2^{W^{50}},\qquad
 W=2^{\lceil64000\cdot105/34\rceil}=2^{197648}.
$$
Thus $D=2^{2^{9882400}}$. This is a cutoff on **log** height. The conversion from a multiplier increment to a deficit in that file is unnecessary for the strict theorem. The finite search for a least multiplier [enumerates ordinary sums below a further cutoff](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Statement.lean#L75-L105).

### A smaller cutoff from the intermediate statements

The [rational deduction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Deduction.lean#L101-L147) builds an example from any [Case](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Case.lean#L22-L30) using [line nonvanishing](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Line/Nonvanishing.lean#L13-L26). The [one-target criterion](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/OneTarget.lean#L10-L12) rules out that example. **Assume these implications**, including the private construction in the deduction. They let us replace [the outer sufficient choices](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/ParameterChoice.lean#L114-L150) while retaining every hypothesis of the intermediate statements.

Use $s$ for the internal Witt length, $k$ for the digit parameter, $x$ for the auxiliary real scale, $q$ for a positive integer and $T$ for the degree parameter. They differ from the outer $W,D$. By [Params](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Params.lean#L13-L35) and Case, the required conditions are
$$
\begin{aligned}
 &0<\epsilon\le 1/100,\quad 40\le\epsilon\log s,\quad r\le(1-100\epsilon)h,\\
 &s\ge10^{10},\quad k\text{ a power of two},\quad \log k\ge s^{300},\\
 &h=x^{1000},\quad \log x\ge k^{10000},\quad
 h^3\le q\le h^4,\quad T=k^6q/s^3 .
\end{aligned}
$$
The degree is integral with the choices below. Set
$$
 \epsilon=\frac{34}{10500},\qquad s=2^{17822},\qquad
 k=2^{2s^{300}},\qquad x=h^{1/1000}.
$$
Indeed $17821\log2<420000/34<17822\log2$, and $2\log2>1$.
If $h\ge\mathcal T_3(5346615)$ then
$$
 \log h\ \ge\ (\log2)\,2^{32768s^{300}}
   >1000\cdot 2^{20000s^{300}}=1000 k^{10000},
$$
since $5346615=300\cdot17822+15$. Take $q=s^3\lceil h^3\rceil$ and $T=k^6\lceil h^3\rceil$. Here $h\ge2s^3$, so $q\le 2s^3h^3\le h^4$. All conditions hold, a contradiction. Thus conditionally
$$
 80\log2\le h<\mathcal T_3(5346615).
$$
This strictly improves the displayed formal cutoff, which exceeds $\mathcal T_3(9882401)$. It still supplies no feasible enumeration. The upper bound concerns every reduced signature simultaneously. All exponents are bounded by $h/\log2$ and the integer bases by $H^{1/3}$, giving a finite list in principle.

For comparison, keeping this uniform $\epsilon$ requires $s>2^{17821}$, $\log k\ge s^{300}$ and $\log h\ge1000 k^{10000}$, so $h>\mathcal T_3(5346300)$ is **necessary to enter these parameter inequalities**. Even granting the full individual deficit, $100\epsilon\le1-r/h<1$ forces $\log s>4000>5770\log2$, hence $h>\mathcal T_3(1731000)$. These floors come from the interface. We next drop those scale assumptions entirely.

## A necessary cost even without the tower parameters

Here is an elementary test on a **subset** of the conditions. It uses actual constant Taylor coefficients and integer congruences. We do not infer necessity from a large sufficient estimate for a norm or a number of primes.

### The target rows limit the saving

Let $t_0=X,t_1=Y,t_2=H$. For each term allow **any** grouping
$$
 t_i=\prod_e g_{ie}^e,\qquad 1\le g_{ie}< b^{n_{ie}},
 \qquad K_i=\sum_e e n_{ie},\quad N_i=\sum_e n_{ie},\quad K\ge\max_i K_i ,
$$
with positive integers $e,n_{ie}$, integer $K$, and integer base $2\le b\le H$. The indices run over finite lists, which need not have the same length. This includes the [bounded-exponent grouping](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/ProbesGrouping.lean#L79-L97) and [ordinary digit construction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/ProbesRecord.lean#L56-L96), with [base](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/ProbesDigits.lean#L49-L59) $b=\lceil\exp(h/k)\rceil$. The base itself is one of the coordinates. [The code](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/ProbesCodes.lean#L75-L94) charges the number of digits for each factor. Also allowed here are unpadded digits and just one root per term with its true exponent. This last allowance tests the necessary inequalities, without claiming the external certificates for a modified code.

Let $s,T\ge1$ be integers. The digit polynomials $g_{ie}(Z)$ have integer coefficients and take the values $g_{ie}$ at the target $z$. At any label the represented entries are $\prod_e g_{ie}(Z)^e$. In block $i$ the probe uses $G_i=\prod_e g_{ie}(Z)^{j_{ie}}$ with
$$
 0\le j_{ie}\le (e-1)T/2,\qquad
 G_i(z)=\prod_e g_{ie}^{j_{ie}}\quad\text{at the target }z.
$$
This cap includes the formal quotas with their further Taylor losses. The [probe definition](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/Form.lean#L34-L86) uses [all monomials up to the cutoff](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Shared/PolyAction/Defs.lean#L27-L37). Thus the constant Taylor column includes the evaluations of $G_i$ and of $G_i$ times the base variable to power $L_i$, where
$$
 L_i\ge T+\mu_iT-\sum_e j_{ie} n_{ie},\quad
 \mu_0\ge(K+K_0)/2,\quad \mu_1=\mu_2=K .
$$
Compare the [paper's blocks](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1541-L1587). Thus $L_0\ge T(1+(K+N_0)/2)$ and $L_i\ge T(1+K/2)$ for every $i$.

Require the [integer saving](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/Saving.lean#L25-L36) used [on this target](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/ProbesMain.lean#L119-L139). There are positive common divisors $d_i$ of each block and each entry in block zero has absolute value at most $d_0d_1d_2\exp(-Th/s)$. By column zero, $d_i\le G_i(z)$ and
$$
 G_0(z)b^{L_0}\le d_0d_1d_2\exp(-Th/s).
$$
Cancel the first block using $d_0\le G_0(z)$. Every prime of $t_i$ divides $\prod_e g_{ie}$, so
$$
 \log G_i(z)\le \frac T2\left(\log t_i-\log\operatorname{rad}(t_i)\right).
$$
Also $K\log b>h$ and $N_0\log b\ge\log\operatorname{rad}(X)$. Combining these inequalities, using $Y<H$ and pairwise coprimality, gives
$$
 \frac hs+\log b+\frac{h+\log\operatorname{rad}(X)}2
 \le \frac{\log Y+h-\log\operatorname{rad}(YH)}2,\qquad
 \boxed{\ \frac1s+\frac1K < \frac1s+\frac{\log b}{h} < \frac{1-r/h}{2}\ } .
\tag{1}
$$

In particular $s\ge3$ and $s(K+2)>24$. For the latter use
$$
 (s-2)(s(K+2)-24)=s\big(K(s-2)-2s\big)+4(s-3)(s-4)>0
$$
by (1) and integrality of $s$. Exact multiplicities divisible by a whole label cannot remove the one copy of each prime lost in this calculation. In fact $R>10^7$ makes the right side of (1) smaller than $(1-7\log(10)/h)/2$. Even ignoring this improvement and letting $r/h$ tend to zero still gives the two displayed restrictions. The prime at least 59 and the label bounds depending on $P_4$ do not relax either inequality.

### The replacements must pay for their congruences

Take distinct auxiliary primes $\ell\in\mathcal P$, with $A=\sum_{\ell\in\mathcal P}\log\ell$. These are proof parameters, unrelated to the primes on the bases. Assume the following for each $\ell$.

* An integer replacement label $z_\ell$ with nonzero entries of the represented sum has base coordinate $v_\ell\equiv b\bmod\ell^s$. We allow either sign, zero in this coordinate, and repetitions across primes.
* At this label every probe entry has absolute value at most $\exp(3Th/\Lambda)$, where $\Lambda>6$ is a ratio of target to helper heights.

These are weaker than [the constructed label conditions](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Replacement.lean#L11-L15) and [their congruence and size requirements](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Estimates.lean#L67-L91) with the separation below. In particular, the represented entries are nonzero products of powers of the same factors, so $|G_i(z_\ell)|\ge1$ by integrality. The constant column at the base monomial gives
$$
 |v_\ell|^{L_i}\le\exp(3Th/\Lambda),\qquad
 |v_\ell|\le Z:=\left\lfloor\exp\left(\frac{6h}{\Lambda(K+2)}\right)\right\rfloor<b .
$$
The strict inequality uses $h<K\log b$. Thus every $\ell^s$ divides a factor of the **same positive integer**
$$
 b\prod_{j=1}^Z(b^2-j^2)\ \le\ b^{2Z+1}.
$$
This product handles arbitrary choices of lifts, even when many primes use the same small integer. The moduli are coprime, so $sA\le(2Z+1)\log b\le 3Zh$ and therefore
$$
 \boxed{\quad h\ \ge\ \frac{\Lambda(K+2)}6\log\left(\frac{sA}{3h}\right).\quad}
\tag{2}
$$
No bound on the number of available digit choices or on the other coordinates was used.

### Applying the actual comparison budgets

The [rational construction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Deduction.lean#L103-L123) uses $T\ge s^6+2$ for [its line certificates](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Certificates.lean#L36-L51). [The scale](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Scale.lean#L35-L48) has $\zeta=1/s$ and $m_*\ge1$. The proof of [the price obstruction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Price/RepeatedTarget.lean#L132-L170) uses both [height separation and prime count](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Price/Budget.lean#L21-L50). Specifically, the target height is $Th$ and the helpers have [assigned height](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Params.lean#L89-L95) $Tx^{995}$, at most $Th/\Lambda$ with
$$
 \Lambda=1+64m_*s .
$$
The [transfer step](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Price/Transfer.lean#L133-L143) takes error $1/(2m_*)$ and a nonnegative width $w$. Its count condition reads
$$
 \#\mathcal P\ge (1+600(w+1)m_*)\,10Th\ge6010Th.
$$
We retain only the last inequality and $\Lambda\ge64s$. Hence $A>3005Th$ and $sA/(3h)>3005\cdot731>2^{21}$. From (1) and (2),
$$
 h>4\cdot64\cdot21\log2=5376\log2.
$$
In particular these conditions cannot be met **anywhere** in $2^{80}\le H\le2^{5376}$, without relying on the published $s,k,x$ floors, their dimension bounds, the auxiliary prime interval, the size of the actual $m_*$ or a lower bound on $\log R/h$. This is an incompatibility of conditions needed to run the proof there. It cannot exclude a triple there unless one can actually produce the required data from it.

Even if the two requirements are reduced to $\Lambda\ge3s$ and **total prime log** $A\ge Th$, with $T\ge s^6+2$ retained, (2) still gives $h>4\cdot3\cdot9\log2=108\log2$ since $sA/(3h)\ge731>2^9$. This last comparison is only a necessary inequality for hypothetical revised budgets. We have no transfer theorem with them. Conversely, changing the probes, the integral congruence construction or the comparison requirements can invalidate this test. No intrinsic lower bound for abc proofs is asserted.

## Which argument the constants belong to

The [paper on abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4938-L4960) also counts occupied height intervals. Such a count cannot locate a last exception. Its [single-target discussion](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4962-L4994) and [explicit bound](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L5037-L5044) use a different implementation in [the Vojta paper, Appendix A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L7887-L7940). For instance, write $X_v$ for that appendix's $X$, with $X_v=K^{20}B$, $K=2^{B^5}$ and $B=2^{2^{s^4}}$ in its own notation. It takes [a constant $C=L^{100}$](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8067) with $L=2^{2^{s^2}}$, so $C+1\le X_v$. Its [helper selection](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8180-L8186) needs at least $\exp(901X_v)$ distinct primes with logarithms at most $e^{-399X_v}(C+1)h$, by [the height normalization](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8117-L8122). Even counting all positive integers below that ceiling requires
$$
 (C+1)h e^{-399X_v}\ge901X_v,\qquad h\ge901e^{399X_v}.
$$
Excluding fewer support primes cannot fix this. The formal one-target construction instead uses [primes between $h^{50}$ and $h^{100}$](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Params.lean#L67-L75) and [simultaneous transport with a repeated price comparison](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/OneTarget.lean#L3-L12). The two parameter systems should not be interchanged.

## Verification and limits

Run `lake env lean lean/AbcProbeBudget.lean` in a configured checkout. The [local declarations](../lean/AbcProbeBudget.lean) check the numerical inequalities, the normalized first-block cancellation, the integer tradeoff $s(K+2)>24$, the signed product and the final separation inequality. The links to the external construction and the remaining logarithmic deductions are written arguments. This file imports mathlib only. It does not certify the external release.

The original claim needs an argument valid from $80\log 2$ onward. Optimizing only the chosen parameters cannot reach this range. A different use of the three global powers or a way to discharge the remaining heights is still needed. No enumeration was run.
