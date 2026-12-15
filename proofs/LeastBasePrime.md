# The least of the three largest base primes

[Open double logarithm](../research/results/abc.md#least-largest-base-prime-at-positive-radical-exponent) · [Proved rates](../research/results/support.md#triple-log-height-from-the-least-largest-base-prime) · [Signed normalization](PerfectPowerGap.md#a-height-cutoff-from-any-one-base)

## What holds at all heights

Let $X+Y=H$ be a primitive positive sum of three nonunit powers, including any least counterexample. All exponents may vary independently, with any integer labels at least three. Write $R_i$ for the radical of term $i$, $R=\operatorname{rad}(XYH)=\prod_i R_i$, $h=\log H$, and $\log_j$ for $j$ iterations of natural logarithm. Put
$$
 \rho=\frac{\log R}{h},\qquad
 \Delta=1-\frac{\max_i\log R_i}{\log R}.
$$
Thus $\Delta$ measures the share of the log radical on the two terms other than its largest contributor. We have $0<\rho\le1$ since $R_i\le H^{1/3}$, and $0<\Delta\le2/3$ by disjoint nonempty supports.

Choose **any** term $N=U^a$. Put $P=P(U)$, the largest prime dividing $U$, $R_0=\operatorname{rad}U$ and $d=\log R_0$. Let $P_*$ be the minimum of the three largest base primes.

**Theorem.** Uniformly, with no lower bound assumed for $\rho$ or $\Delta$,
$$
 \log_3 H\le 32768\,\rho^{-2}d,\qquad
 \log_2 H\le 36288\,\Delta^{-3}\rho^{-7}d.                              \tag{1}
$$
In particular
$$
 \log_3 H\le 2^{16}\rho^{-2}P_* ,\qquad
 \log_2 H\le 2^{16}\Delta^{-3}\rho^{-7}P_* .                            \tag{2}
$$

The first inequality forces the largest prime of **each** base to tend to infinity whenever $\rho^2\log_3 H\to\infty$. For fixed effective $c>0$ and $b\ge0$, the requested double logarithm holds with $A=7+3b$ and $C=2^{16}c^{-3}$ throughout $\Delta\ge c\rho^b$. For example $\rho\ge\gamma>1/3$ gives $\Delta\ge1-1/(3\gamma)$ just from the powers. This extends the range of a linear estimate in $P_*$ beyond the [stronger rate on the radical exceptions](PerfectPowerGap.md#prime-growth-in-each-base-on-the-radical-exceptions). It does not require a smaller summand separated from the height by a power of $H$.

## The cost of the other exponent

Write the two companions as $V^k,Z^m$ with $3\le k\le m$. We first prove
$$
 \log m\le680 k^2 d,\qquad
 \log_2 H\le56m^3 k^4 d,\qquad
 \log_3 H\le2048 k^2 d.                                                 \tag{3}
$$
In particular the double logarithm retains the **actual** $m$. For independently reduced labels the [bound from two binomial roots](BinomialUnitHeight.md) improves the dependence on $m$ and the power of $\Delta^{-1}$ in (1).

Take $S$ to consist of infinity and exactly the primes of $U$, and $t=|S|=1+\omega(U)$. Divide each depth on $N$ by $k$ with remainder to write $N=WD^k$, $1\le W\le R_0^{k-1}$. For $H=N,V^k,Z^m$ in that order the sign pair $(\epsilon,\eta)$ is $(+,-),(-,+),(+,+)$. Use
$$
 Z^m=\epsilon N+\eta V^k,\quad x=V/D,\quad
 f(T)=\epsilon W+\eta T^k,\qquad f(x)=D^{-k}Z^m .
$$
The fraction is reduced and $Z>1$ is a nonunit in $\mathbb Z[1/R_0]$ by primitivity. The multiplier has $S$-norm one, including for $D=1$. The polynomial has $k$ distinct roots, multiplicative height $W$, and every root parameter in the superelliptic bound equals $m$. In particular two such parameters have gcd at least three. The field degree and absolute discriminant are one, $P_S=P$ and $Q_S=R_0$. With $\log^* u=\max(1,\log u)$, [Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, v1, Theorems 2.2 and 2.1(ii), (2.9)](https://arxiv.org/pdf/2310.09704v1#page=4) therefore give
$$
\begin{aligned}
 m&\le 2J\log J,\qquad
 J=4^{12k^2t}(10k^2t)^{38kt}W^{12k}P^{k^2}(\log^*P)^{3kt},\\
 \log\max(V,D)&\le T_0,\qquad
 T_0=(6kt)^{14m^3k^3t} W^{8m^2k^3}R_0^{3m^2k^2}.
\end{aligned}                                                           \tag{4}
$$
Recovery in every placement uses $H\le N+V^k\le(1+W)\max(V,D)^k$.

To eliminate the number of primes without charging an extra $\log P$, observe that $R_0\ge t!$ since its $j$th smallest prime is at least $j+1$. Pairing $j$ with $t+1-j$ gives $(t!)^2\ge t^t$. Hence
$$
 t\log t\le2d,\qquad t\le3d,\qquad
 t\log\log^*P\le t\log t+\log^*P-t\le3d.
$$
Here $t\ge2$ and $\log P\le d$. Also $t\log(10k^2t)\le7kd$ since $\log 10\le k$ and $2\log k\le k$. Using $\log4<3/2$ and $\log W\le(k-1)d$ in (4) gives $\log J\le340 k^2d$. Now $2\log J\le J$ gives the first bound in (3).

For the second, $\log(1+W)\le kd$, $d\le T_0$ and $t\log(6kt)\le(3k+2)d$ since $\log(6k)\le k$. Thus
$$
\begin{aligned}
 \log h&\le\log(2k)+\log T_0\\
 &\le\log(2k)+14m^3k^3(3k+2)d
       +m^2\big(8k^3(k-1)+3k^2\big)d
 \le 56m^3k^4d .
\end{aligned}
$$
Taking another logarithm gives $\log_3 H\le\log56+3\log m+4\log k+\log d\le2048k^2d$, using $k\ge3$ and $d\ge\log2$. This proves (3).

## How much of the radical each term supplies

Coprimality and the upper bounds for both companion powers imply
$$
 \rho h-d=\log\operatorname{rad} V+\log\operatorname{rad} Z
     \le h/k+h/m\le2h/k.
$$
If $2d\ge\rho h$ then $h\le2d/\rho$ already. Otherwise $k<4/\rho$ and (3) gives the first inequality of (1).

For the second, $2d\ge\Delta\rho h$ again gives the stronger elementary bound $h\le2d/(\Delta\rho)$. Otherwise $d<\rho h/3$ so $k<3/\rho$. The $V$-term contributes at most $(1-\Delta)\rho h$ to $\log R$, whence
$$
 h/m\ge\log\operatorname{rad} Z\ge\Delta\rho h-d>\Delta\rho h/2.
$$
Substituting $m<2/(\Delta\rho)$ in (3) yields $56\cdot3^4\cdot2^3=36288$ in (1).

Finally $d\le P\log4$ by the elementary primorial bound $\prod_{\ell\le n,\ \ell\ {\rm prime}}\ell\le4^n$. For $n=2j$ the primes in $(j,2j]$ divide $\binom{2j}{j}\le4^j$. For $n=2j+1$ the primes in $(j+1,2j+1]$ divide $\binom{2j+1}{j}\le4^j$ by the two equal central coefficients. Induct from $n=1$. Applying this at a minimizing base proves (2).

For comparison, the [median theorem](MedianBasePrime.md#a-linear-bound-at-positive-radical-exponent) has two supports bounded by the same prime threshold. Its binomial value estimate can then use just one remaining exponent. Here only one support is controlled. The [Catalan change of variables](PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) can instead have field degree divisible by the large companion prime if it misses even one depth on $N$. Neither change supplies a second bounded label.

## A control for the numerical inequalities

For a fixed lower bound on $\rho$, any putative sequence with $\log_2 H/P_*\to\infty$ must have $\Delta\to0$. At a minimizing base it must have $d/h\to0$, bounded $k$, and $m\to\infty$ by (3). The radical then concentrates on $V^k$ and $\rho\le1/k+o(1)$. For varying $\rho$, (2) gives the obstruction to the double-logarithmic argument explicitly in $\Delta^{-3}$. A concentration case remains even when the summands are comparable.

The following construction tests the information in (4) and the recovery inequalities **after** they have been deduced from the polynomial equation. It satisfies them in both companion orders for every choice of term. It deliberately fails the polynomial equation itself.

Take primes $P\to\infty$, a reduced $3\le k\le\log P$, and primes
$$
 P<m<2P,\qquad \exp(P^2)<a<2\exp(P^2).
$$
Put $H=P^a$, $h=\log H$. Take a prime $V$ in $(H^{1/k}/4,H^{1/k}/2)$, put $M=(H-V^k)^{1/m}$ and take a prime $\ell$ in $(\sqrt M,2\sqrt M)$. All four prime choices use Bertrand's postulate. For large $P$, $P<\ell<M<V$. Put $Z=2\ell t'$ with $t'$ one of the first three odd integers strictly above $M/(2\ell)$. Choose $t'$ so
$$
 P\nmid Z,\qquad P\nmid V^k+Z^m.
$$
The three residues are distinct. At most two are excluded since raising to $m$ permutes the nonzero residues modulo $P$.

Here $0<Z-M\le12\ell$, so $(Z/M)^m-1=O(P/\sqrt M)=o(4^{-k})$ uniformly in this range, using $\log M\ge(h-\log2)/(2P)$. Consequently
$$
 0<V^k+Z^m-H=o(V^k),\qquad V^k,Z^m<H.
$$
Thus $H$ really is the largest and is at most the sum of the other two. For fixed $k$ both smaller terms have size comparable to $H$. Since $V$ is prime, $Z<V$ and $P\nmid Z$, the three terms are pairwise coprime. They have unique reduced labels $k,m,a$ respectively, using $V,P$ prime and $v_2(Z)=1$. The minimum largest prime is $P$, and
$$
 \rho=\frac{\log(P V\operatorname{rad} Z)}h
     =1/k+\Theta(1/P),\qquad \Delta=\Theta(k/P).
$$
Indeed $\log V=h/k+O(1)$ and $\log\ell\le\log\operatorname{rad}Z\le\log Z$ with $\log\ell\sim h/(2m)$. In particular $\log_2 H\sim P^2$ exceeds $C\rho^{-A}P$ eventually for any fixed $C,A>0$, even if $k$ grows up to $\log P$.

To check (4), denote the polynomial degree and remaining exponent in any ordering by $k',m'$. When the selected term is $H$, the factor $P^{(k')^2}$ in $J$ exceeds $m'\le2P$. With a different selection the largest selected prime is at least $\ell$, and $\log\ell\gg h/P\gg\log a$ with $\log\ell/\log a\to\infty$. Thus the same exponent inequality holds even for $m'=a$. In every ordering $k'm'\ge3P$ and $t\ge2$, so the first factor of $T_0$ alone gives $\log T_0\ge 28(3P)^3\log 36>\log h$ for large $P$. Each reduced numerator and denominator is at most $H$. This verifies the numerical bounds using the actual supports and depths. All three powers are genuine, but even congruence of the sum modulo $P$ fails. The control demonstrates a loss in (4), without refuting a bound for exact equalities.

## Scope

The remaining step is to control the height when one companion accounts for nearly all the log radical and the other has an independently varying large label. In (4), a bound on $\log m$ enters through $\log T_0$ with a factor $m^3$. The control rules out deducing the requested stronger rate from those numerical consequences alone. This places no restriction on other uses of exact addition. Equations (1)–(2) do not bound the height when all the largest base primes grow freely, and even the requested stronger estimate would allow isolated solutions. No positive lower bound on $\rho$ is assumed.

## Verification

[Lean](../lean/LeastBasePrime.lean) checks the polynomial costs in the exponent and height estimates after the elementary logarithm bounds, and both radical splits from their real inequalities. The signed polynomial identity and height recovery are [earlier Lean declarations](../lean/ThreePowers.lean). The applications of the cited theorems, prime-support estimates and infinite control are written proofs. The second command replays only the two relevant declarations from that earlier file.

```sh
lake env lean lean/LeastBasePrime.lean
{ printf 'import Mathlib.Tactic\nnamespace Beal\n'; sed -n '/^theorem power_gap_signed_normalization /,/^$/p; /^theorem power_gap_signed_height_recovery /,/^$/p' lean/ThreePowers.lean; printf '#print axioms power_gap_signed_normalization\n#print axioms power_gap_signed_height_recovery\nend Beal\n'; } | lake env lean --stdin
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```
