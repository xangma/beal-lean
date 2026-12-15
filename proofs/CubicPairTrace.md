# Height separation by the trace of a cubic quotient

[Record](../research/results/phase.md#height-separation-by-the-trace-of-a-cubic-quotient) · [Mixed contact limitation](CubicMixedContact.md) · [Replay](../scripts/verify_cubic_pair_trace.py)

**What can two candidates tell us?** On the branch with exponent 23, taking a quotient cancels a factor common to both candidates. Its trace gives a minimum separation between their sizes, even when their complex arguments differ. Here height means $H=\log V$. A separation bound still allows one isolated candidate.

## Pair obstruction

Use two distinct candidates on the [surviving branch](CubicCrossPhase.md#one-candidate-in-a-common-size-interval), including either sign independently. Write $P=8388607$, $\theta=\sqrt[3]P$ real, $F=\mathbb Q(\theta)$, and for each candidate
$$
 j\ge1,\quad a=1+69j,\quad h=\pm P^j,\quad V^3+Ph^{69}=Z^{23},
 \qquad (1+\theta)c^{23}=V+h^{23}\theta,\quad c\in F,\quad N(c)=Z/2.
$$
Here $V,P,Z$ are positive pairwise coprime, $H=\log V>2.01X$, $X=a\log P/3$, $T=H/23$. Order by $T_1\le T_2$. Then
$$
 \boxed{\min_i(H_i-X_i)+3\min_i X_i+4\log b
 <6(T_1+T_2)+\log 2}                                             \tag{1}
$$
with $b$ the matched common divisor defined below. In particular **if both $V_i^3\ge P^{5a_i}$ then $H_2/H_1>31/15$**. Indeed the first term is at least $(92/5)T_1$ and $3\min X_i>\log 2$. Thus every closed interval $[L,(31/15)L]$ of positive log heights contains at most one such candidate across all phases. More generally if $H_i\ge\lambda X_i$ for both, $\lambda>1$, the same argument gives $H_2/H_1>23(1-1/\lambda)/6-1$.

Two consequences apply beyond that large cube range.

* By [the earlier uniqueness interval](CubicCrossPhase.md#one-candidate-in-a-common-size-interval), there is at most one candidate with $H\le(46/19)X$. After setting it aside, **every pair has $H_2/H_1>5/4$** by taking $\lambda=46/19$. Thus the log heights of any $n\ge2$ remaining candidates span a factor strictly greater than $(5/4)^{n-1}$.
* If $a_1\le a_2$ and $H_2\ge(23/11)X_2$, then **$H_2/H_1>17/6$**. Indeed $H_2-X_2\ge12T_2\ge6(T_1+T_2)$, so it cannot realize the minimum in (1). The left side is then at least $23T_1+2X_1$, with $2X_1>\log 2$. This applies in particular to every pair in the preceding item with nondecreasing exponents.

This uses all three conjugates at once. It goes beyond [termwise orders in two oriented ratios](CubicMixedContact.md#what-the-comparison-can-certify). The common twist cancels in $r=c_1/c_2$, and $r^3/N(r)$ approaches one at the real place even when the complex phases differ.

## Clearing only the necessary ideal denominators

Put
$$
 D=h_1^{23}V_2-h_2^{23}V_1,\qquad
 b=\prod_{q\mid\gcd(Z_1,Z_2),\ q\mid D}q^{\min(v_q Z_1,v_q Z_2)},\qquad
 z_i=Z_i/b.
$$
Here $D\ne0$ since the reduced signed fractions $h_i^{23}/V_i$ determine their candidates. The integral ideals
$\mathfrak a_i=(c_i)\mathfrak p_2$, with $\mathfrak p_2$ the linear prime above 2, have norms $Z_i$. Indeed $(1+\theta)=\mathfrak p_2^{23}$ by the [integral basis and dyadic calculation](CubicReferenceDifference.md#two-small-integers-and-the-denominator), so $\mathfrak a_i^{23}=(V_i+h_i^{23}\theta)$.

No prime of $P$ divides $Z_i$ and $3\nmid Z_i$ since otherwise $V_i^3\equiv\pm4\pmod9$. Each $q\mid Z_i$ therefore selects exactly one degree-one prime of $F$, at $\theta\equiv-V_i/h_i^{23}\pmod q$, by simple reduction of the cubic. This includes 2 and 23. Its exponent in $\mathfrak a_i$ is $v_q Z_i$. Thus $b$ is exactly the norm of the common ideal removed in $(r)=\mathfrak a_1/\mathfrak a_2$. The remaining numerator and denominator ideals have norms $z_1,z_2$ and are coprime even if the integers are not. In particular $z_2,z_1$ are the least positive integers clearing $r,r^{-1}$ respectively, since every supporting prime has degree and ramification index one.

Put $A=z_2\operatorname{Tr}(r)$, $B=z_1\operatorname{Tr}(1/r)$, both integers. With $w=r^3/N(r)$ one has
$$
 J=(z_1 z_2)^2 N(w-1)=z_1 A^3-z_2 B^3\in\mathbb Z.                 \tag{2}
$$
Indeed for three conjugates with elementary symmetric functions $S,E,N$, the product of $r_i^2-r_jr_k=S r_i-E$ over the three choices of $i$ equals $S^3N-E^3$. Divide by $N^2$ and use $N=z_1/z_2$. This gives a clearing factor for the norm without asserting it is minimal after trace cancellation.

## Exact depths and a real saving

Write $t_i=\theta h_i^{23}/V_i$ and $f(t)=(1+t)^3/(1+t^3)$. The cubic and norm equations give
$$
 w^{23}=f(t_1)/f(t_2),\qquad |t_i|=e^{X_i-H_i}<1/100
$$
at the real embedding. There $w>0$ and $(\log f)'=3/(1+t)-3t^2/(1+t^3)$ lies strictly between 0 and 4 throughout this interval. Thus $w\ne1$ and $J\ne0$.

At $p=47,178481$, normalize $v(p)=1$. The three conjugates of $r$ reduce to the same unit by total ramification and the integral basis. Hence $w\equiv1$ at the unique cubic place. Since $f(t)=1+3t+\cdots$ has integral coefficients and $t_i$ have positive depth, the difference quotient is a unit. Raising $w$ to power 23 preserves its depth from one. Consequently
$$
 v(w-1)=1/3+v_p(D),\qquad v_p(J)=1+3v_p(D).
$$
Define $D_P=\prod_{p\mid P}p^{v_p(D)}$. Then $|J|\ge P D_P^3\ge e^{3\min X_i}$, with the first divisor exact on this support even when $j_1=j_2$.

At infinity $|\log w|\le4|t_1-t_2|/23<0.004$. Thus $|w-1|\le(5/23)|t_1-t_2|$ at the real embedding. The other two conjugates are complex conjugates of modulus $w^{-1/2}$ by norm one, so each differs from one by less than $2.01$. Finally $Z_i=e^{3T_i}(1+t_i^3)^{1/23}$ at the real place. Since $(5/23)(2.01)^2(1+10^{-6})^{4/23}<1$, (2) gives the stronger inequality
$$
 P D_P^3\le |J|< b^{-4} e^{6(T_1+T_2)}\frac{\theta |D|}{V_1V_2}.
$$
Using $|t_1-t_2|\le2e^{-\min_i(H_i-X_i)}$ proves (1).

The real approximation controls alone do not identify $r^{23}$, the matched ideals or the exact finite depths. The proof needs the displayed branch hypotheses but no extra overlap of norms or phase relation. This necessary spacing excludes close pairs in the stated range. It leaves widely separated candidates and a single candidate open, with no improvement to the absolute count of 22.
