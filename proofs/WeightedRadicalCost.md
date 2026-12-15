# The radical cost of the weighted support test

[Research record](../research/results/division.md#radical-cost-of-the-weighted-support-test) · [Source of the full mass budget](SplitYaoSupport.md#full-mass-including-shallow-depths)

## Necessary conditions before any choice of primes

Take any primitive $X+Y=H$ in three nonunit powers $N_1=X,N_2=Y,N_3=H$, with $N_i=w_i^{e_i}$ and independent exponents $e_i\ge3$. This includes any least counterexample. Use natural logarithms and write
$$
 h=\log H,\quad \lambda=1+\log h,\quad U=\frac{2(h+\log9)}{\log2},\quad B=12\log U.
$$
Let $R_i=\operatorname{rad}(N_i)$, $R=R_1R_2R_3$, and $p_1>p_2$ be the two largest **actual** primes of $R$. Put $R_- = R/(p_1p_2)$. These primes exist and $p_2\ge3$ since the three nonunit terms have disjoint supports.

Give the test the whole budget $B$ and freedom to omit **any** subset $O$ of the primes $\ell\ge7$ of $R$ subject to
$$
 \sum_{\ell\in O}r_\ell\log\ell\le B,\qquad r_\ell=v_\ell(XYH).
$$
Keep $2,3,5$ even if absent. The retained set $S=\{P_1>P_2>\cdots>P_t\}$ comprises these three and all remaining actual primes. Write
$$
 W(S)=\log P_1\log P_2\prod_{j=3}^t P_j,\qquad
 L_i=\log\frac{R_i}{\gcd(R_i,30)},\qquad L=\sum_i L_i=\log\frac{R}{\gcd(R,30)}.
$$

**Theorem.** Set $V=4\log U$ and $V_i=B/e_i$, or use the smaller depth-dependent bounds below. With $x_+=\max(x,0)$, $F=(L-V)_+$, $F_i=(L_i-V_i)_+$, every such choice satisfies
$$
 W(S)\ge 6\log5\,F,                                                   \tag{1}
$$

$$
 W(S)\ge e^{-V} R_- \log p_1\log p_2,                                \tag{2}
$$

$$
 W(S)\ge 30\sum_{i<j}F_iF_j,\qquad
 W(S)\ge 15F(F-\log p_1)_+.                                           \tag{3}
$$
In particular these hold for the [split quotient sets](SplitYaoSupport.md#the-smaller-support-test). No prime is assumed omitted. These inequalities use only the original multiplicities, disjoint supports and the omitted-mass budget. They are independent of any height bound from a unit equation.

## Exact costs and the two retained leaders

On $N_i$ the actual depth $r_\ell$ is a multiple of $e_i$. Write $C_i$ for the sum of $\log\ell$ over omissions on that term and $C=\sum C_i$. Hence
$$
 \sum_i e_i C_i\le B,\qquad C_i\le B/e_i,\qquad C\le B/\min_i e_i\le 4\log U.
$$
Every $\ell$ with $\ell^{r_\ell}>U^{12}$ must stay. For a sharper bound on a block of primes, let $A$ be those in the block that are individually eligible ($\ell\ge7$, $\ell\mid R$, $\ell^{r_\ell}\le U^{12}$). For every $z\ge0$ its omitted distinct logarithms sum to at most
$$
 zB+\sum_{\ell\in A}(1-zr_\ell)_+\log\ell .
$$
Indeed pay $zr_\ell\log\ell$ at each omission and bound the remaining positive parts using all of $A$. The minimum of these piecewise linear bounds occurs at zero or at some $1/r_\ell$. One can take that minimum for $V$ on the full support and $V_i$ on a single term. The bounds below still use just one total budget.

There is also an exact expression for the optimum if all depths are given. Put $S_0=\{2,3,5\}\cup\{\ell\text{ prime}:\ell\mid R\}$. For each proposed pair $P>Q$ in $S_0$, all primes above $Q$ except $P$ must be omitted. Reject the pair if this removes a mandatory prime or costs more than $B$. For each remaining pair let $D_{P,Q}$ be the largest product of a subset of primes $7\le\ell<Q$ in $S_0$ affordable at their full depths with the **remaining** budget. The empty product is allowed. The least weight equals
$$
 \min_{P,Q}\ \frac{\log P\log Q}{D_{P,Q}}\prod_{\ell\in S_0,\ \ell<Q}\ell .
$$
This follows by fixing the leaders before choosing the other omissions. It makes no assumption that the optimal leaders are the original ones.

For a bound uniform in the pair, write $g(x)=\log(x)/x$, decreasing on $[3,\infty)$. Then $W(S)=(\prod_{\ell\in S}\ell)\,g(P_1)g(P_2)$. Each retained leader is at most the corresponding leader of $S_0$, so $W(S)\ge e^{-C}W(S_0)$. Adjoining primes only increases the weight, since each ordered logarithm and the product below the two leaders are nondecreasing. Thus $W(S_0)\ge R_-\log p_1\log p_2$, proving (2) even when a mandatory prime overtakes an actual one.

## Distribution across the terms

For the retained primes above five put $x_\ell=\log\ell$, $f=\sum x_\ell=L-C$ and $\sigma=\sum x_\ell^2$. We claim
$$
 W(S)\ge 6\log5\, f,\qquad W(S)\ge15(f^2-\sigma).                       \tag{4}
$$
Both are immediate with zero or one such prime. With one, the weight is exactly $6\log5$ times its logarithm. Otherwise write $a\ge b$ for the two largest such logarithms and $c$ for the sum of the others. Thus $a,b>1$, $c\ge0$ and $W(S)=30ab\exp(c)$. Since $2ab\ge a+b$ and $\exp(c)\ge1+c$, $2ab\exp(c)\ge a+b+c$. This gives the first inequality since $15>6\log5$.

For the second, $f^2-\sigma\le2ab+2(a+b)c+c^2$. At $c=0$ this suffices. If $c>0$ then $a\ge b\ge\log11>2$, so $ab\ge a+b$ and $ab\ge4$. Hence
$$
 2ab+2(a+b)c+c^2\le 2ab(1+c/2)^2\le 2ab\exp(c).
$$
Now $f\ge F$ gives (1). Grouping the retained primes by term gives $f_i=L_i-C_i\ge F_i$ and $\sigma\le\sum_i f_i^2$, proving the first bound of (3). Also $\sigma\le f\log p_1$ whether or not $p_1$ stays. If $F>\log p_1$, then $f(f-\log p_1)\ge F(F-\log p_1)$, proving the other bound. In fact for $f>0$ the same proof gives
$$
 f-\max_{\ell\in S,\ \ell>5}\log\ell\le W(S)/(15f).                     \tag{5}
$$

## What the proposed upper bound would require

Suppose **in addition** that $W(S)\le w=T h/\lambda^{2+\eta}$ for fixed effective $T\ge1$, $\eta>0$. The following are necessary conditions directly from (1)–(5).

* With the **actual** $\rho=\log R/h$,
$$
 \rho\le\frac{\log30+V}{h}+\frac{T}{6\log5\,\lambda^{2+\eta}}.           \tag{6}
$$
  Thus even a changing radical exponent must be $O_{T,\eta}(\lambda^{-2-\eta})$. For a fixed $\gamma>0$, the test and $R\ge H^\gamma$ together imply
$$
 h\le \max\left\{(32/\gamma)^2,\quad
       \exp\!\left((T/(3\gamma\log5))^{1/(2+\eta)}-1\right)\right\}.     \tag{7}
$$
  Indeed $H\ge16$, $U<6h$ and $\log30+4\log(6h)\le16\sqrt h$ using $\log h\le\sqrt h$. Above the first threshold the first term of (6) is less than $\gamma/2$. This proves (7) without the conditional height criterion.
* The original tail must satisfy
$$
 R_-\le \frac{e^V w}{\log p_1\log p_2}
       \le \frac{6^4 T h^5}{\lambda^{2+\eta}\log p_1\log p_2}.           \tag{8}
$$
  Thus superpolynomial tail growth in $h$, or even $R_-\ge h^5$ at arbitrarily large heights, is incompatible. With $e=\min e_i$ one may replace $6^4h^5$ by $6^{12/e}h^{1+12/e}$. At least one whole $R_i$ divides $R_-$. If both largest primes are on one term, the product of the other two radicals divides it. If they are on separate terms, the tail includes the entire third radical and the remaining primes of each of the first two.
* At least two distinct terms satisfy $L_i\le V_i+\sqrt{w/30}$ by (3). Whenever $F>0$ we also have
$$
 \log(R/p_1)\le \log30+V+w/(15F).                                      \tag{9}
$$
  In particular if $\log R/\sqrt w\to\infty$ along a putative unbounded sequence, then $\log p_1/\log R\to1$, since $V=O(\log h)=o(\sqrt w)$. The owner of $p_1$ must satisfy $e_i\le r_{p_1}\le h/\log p_1$ using its actual power.
* Near the upper scale in (6), suppose $\rho\lambda^{2+\eta}\ge c_0>0$. For all sufficiently large $h$, $F\ge c_0h/(2\lambda^{2+\eta})$. By (5), all retained primes above five except the largest have product at most $\exp(2T/(15c_0))$. The largest retained logarithm is at least $F-2T/(15c_0)>V$ eventually, so this prime must be $p_1$ since any omitted prime has logarithm at most $V$. In particular the other two terms together have radical at most $30 U^4\exp(2T/(15c_0))$. All these thresholds are effective by the displayed inequalities.

The [positive radical exponent comparison](MedianBasePrime.md#a-linear-bound-at-positive-radical-exponent) controls a median prime under a lower bound on $\rho$. The [three-support divisor estimate](BalancedOutsidePrimes.md#height-from-all-three-prime-supports) has its own large divisor-count hypotheses. Neither is assumed here. In particular (7) limits the heights at which the **test** can work in the positive-exponent range. It does not bound genuine equalities in that range independently of the test. A strategy using only this weighted target would need independent exclusions wherever these necessary conditions fail. Even when they hold, they supply neither the upper bound nor the right to realize an optimal deletion by the actual split quotients. No Beal equality is excluded by these inequalities alone.

## Verification

[WeightedRadicalCost.lean](../lean/WeightedRadicalCost.lean) checks the finite-sum prices, monotonicity of the logarithmic discount, the linear and quadratic estimates for the ordered logs, the two distribution inequalities and the positive-exponent calculation after bounding the lower-order term. The ordered-set reductions, owner assignments and asymptotic consequences have written proofs above. No numerical search or conditional height cutoff enters.

```sh
lake env lean lean/WeightedRadicalCost.lean
lake env lean lean/SplitYaoSupport.lean
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```
