# The even exponent in the classical modular degree

Let $X+Y=H$ be a primitive positive equality of powers of exponents at least three. Keep this order and take the single Frey curve $E:y^2=x(x-X)(x+Y)$, of conductor $N$. Write its unique even term as $W=B^p$, and let $S$ be the set of odd primes dividing $B$. The other terms can have arbitrary reduced exponents, including 4 and repetitions. The argument applies in either placement of $W$ and at every height.

**Theorem.** For every prime $p\ge5$, the classical optimal modular degree satisfies

$$
 v_p(\delta_{1,N})\ \ge\ |S|+\sum_{q\in S}v_p(v_q(B)). \tag{1}
$$

For every even-cardinality $T\subseteq S$, writing $D=\prod_{q\in T}q$ and $M=N/D$, one has the exact identity

$$
 v_p(\delta_{1,N})-v_p(\delta_{D,M})
   =\sum_{q\in T}\bigl(1+v_p(v_q(B))\bigr). \tag{2}
$$

This includes $q=p$ and arbitrary multiplicities. For a power-of-two base the sum is empty. For odd $|S|$ there is also an admissible $D$ containing all of $S$ and one prime of an odd term for which the right side of (2) is the full sum over $S$.

**Normalization and corrections.** The displayed model has $\Delta=16(XYH)^2$ and $c_4=16(X^2+XY+Y^2)$. At each odd $q\mid XYH$, primitivity makes $c_4$ a unit. Thus the model is minimal and multiplicative there, $q\parallel N$, and the geometric component group has order $c_q(E)=2v_q(XYH)$, also for nonsplit reduction. Retain the whole dyadic part of $N$ in $M$. Both odd terms exceed one by the theorem on consecutive powers and have distinct odd prime divisors outside $S$. [Pasten, §3](https://arxiv.org/pdf/1705.09251#page=15) · [Mihăilescu](https://doi.org/10.1515/crll.2004.048)

For each admissible $N=DM$, let $f:J_0^D(M)\to A_{D,M}$ be the connected-kernel quotient in the rational isogeny class of $E$. Pasten defines $ff^\vee=[\delta_{D,M}]$. At $D=1$ this is the degree to the classical optimal curve. Equation (9) gives $\delta_{1,N}/\delta_{D,M}=\gamma\prod_{q\mid D}c_q(E)$. The reduced numerator of $\gamma$ is at most $163^{\omega(D)}$ and is supported at primes at most 163. For $T\subseteq S$ the two outside primes in $M$ give Theorem 6.1(b.2), under which the denominator divides $\kappa^{|T|}$ for an absolute integer $\kappa$ supported at primes at most 163. Hence (2) follows directly for $p>163$, even with additive reduction at 2. [Pasten, arXiv v4, Theorem 6.1](https://arxiv.org/pdf/1705.09251#page=25)

**Switching primes.** We prove (1) and extend (2) to all $p\ge5$. Full rational 2-torsion implies $E[p]$ is irreducible over $\mathbb F_p$. Indeed, for distinct rational order-two subgroups $H_1,H_2$, the composite $E/H_1\to E\to E/H_2$ using the dual first isogeny has cyclic degree four. The dual sends $(E/H_1)[2]$ onto $H_1$, so the composite kernel cannot contain the full 2-torsion. A rational $p$-line on $E$ would transport to $E/H_1$, where together with this kernel it would give a rational cyclic $4p$-isogeny, excluded by the rational isogeny classification. Thus a minimal rational isogeny from $E$ to any $A_{D,M}$ has degree prime to $p$. Its kernel is cyclic, since a noncyclic kernel contains some full prime torsion and the isogeny then factors through multiplication. The isogeny and its dual therefore preserve the $p$-primary component group at each multiplicative prime. [Mazur–Kenku classification, Chiloyan–Lozano-Robledo, Theorem 4.6](https://doi.org/10.1112/tlm3.12024) · [Pasten, Lemma 6.8](https://arxiv.org/pdf/1705.09251#page=29)

Abbreviate $\delta_{F,N/F}$ by $\delta_F$ and $A_{F,N/F}$ by $A_F$. For $F=Dqt$ admissible, $q,t$ distinct new odd primes, Proposition 6.13 gives

$$
 \frac{\delta_D}{\delta_F}
 =\frac{c_q(A_D)c_t(A_F)}{i_q(D)^2 j_t(F)^2}
 =\frac{c_t(A_D)c_q(A_F)}{i_t(D)^2 j_q(F)^2}.
$$

Here $i$ is the order of the image on geometric components and $j$ the order of the cokernel. At a prime exactly dividing $N/D$ the image is Eisenstein. Its order divides $\ell+1-a_\ell(E)$ for every good $\ell\nmid pN$. If $p\mid i$, Chebotarev and the determinant give the characteristic polynomials of $1\oplus\chi_p$ on the entire residual image, contradicting irreducibility by Brauer–Nesbitt. Both displayed orders of comparison now give $v_p(j_q(F))=v_p(j_t(F))$. This holds for any two primes of $F$. [Pasten, Proposition 6.13 and proof of Lemma 6.14](https://arxiv.org/pdf/1705.09251#page=30)

Some odd prime $r_0$ of an odd term has $p\nmid c_{r_0}(E)$. Otherwise both odd terms would be $p$-th powers, and $W=B^p$ would make the equality contradict Fermat's Last Theorem. Whenever $r_0\mid F$, $j_{r_0}(F)\mid c_{r_0}(A_F)$, so every $j_q(F)$ is a $p$-unit. Order the primes of such an $F$ in pairs starting with $r_0$. Every successive product retains it. Summing the pair comparisons gives $v_p(\delta_1/\delta_F)=\sum_{q\mid F}v_p(c_q(E))$. For even $T\subseteq S$, choose another odd outside prime $t\ne r_0$ and apply this to $F=Dr_0t$. Subtract the last comparison from $D$ to $F$ to obtain (2). For odd $|S|$, take $F=r_0\prod_{q\in S}q$ directly. Its extra term has valuation zero. Positivity and integrality of $\delta_F$ give (1). This argument also works when only one odd prime remains in $N/F$. [Fermat’s Last Theorem](https://annals.math.princeton.edu/1995/141-3/p01) · [Pasten, Lemmas 6.12 and 6.15](https://arxiv.org/pdf/1705.09251#page=30)

**Other reduced even-term exponents.** For $W=B^3$ the same proof gives (1)–(2) if $E[3]$ is irreducible. Unconditionally, for $W=B^h$, $h=3$ or $4$, and every even $T\subseteq S$, Theorem 6.1 gives

$$
 v_\lambda(\delta_{1,N})\ \ge\
 \sum_{q\in T}v_\lambda(2h\,v_q(B))-|T|v_\lambda(\kappa).
$$

At $(h,\lambda)=(3,3),(4,2)$ the summands are $1+v_3(v_q(B))$ and $3+v_2(v_q(B))$, respectively. The theorem allows a correction at these characteristics. At every prime $\lambda>163$ the valuation of the ratio is exactly the displayed sum before correction.

**Consequence for varying exponents.** Fix distinct odd outside primes $d,e\ge7$ and an integer $m\ge1$. The forced-divisor theorem puts any $m$ specified odd primes in $B$ for $p>P(d,e,m)$, taking the first $m$ for definiteness. Apply it to the signed equation with $W$ isolated. Then $p^m\mid\delta_{1,N}$ for every such equality. For each fixed $m$ only finitely many primitive equalities for this pair can have $v_p(\delta_{1,N})<m$, by fixed-signature finiteness at the remaining primes. The cutoff is ineffective. [Forced divisors for arbitrary multiplicities](OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

**Limit of the comparison.** Pasten's Theorem 7.2 gives $\log\delta_{D,M}< (1/24+\epsilon)\varphi(D)M\log N$ for sufficiently large $N$. His Theorem 16.7 bounds $\prod_{q\mid XYH}v_q(XYH)$ by $K_\epsilon\operatorname{rad}(XYH)^{8/3+\epsilon}$. Both upper estimates grow with the unrestricted base primes. Equation (2) also leaves the nonnegative $v_p(\delta_{D,M})$ in the classical degree. [Pasten, Theorem 7.2](https://arxiv.org/pdf/1705.09251#page=34) · [Theorem 16.7](https://arxiv.org/pdf/1705.09251#page=69)

In fact fix $d,e\ge7$ distinct, $p\ge5$ prime, and any nonempty even set $T$ of odd primes. The balanced construction gives two global outside prime powers and $v_q(W)=p k_q$ at every $q\in T$. Choose all $k_q=p^j$ for arbitrarily large $j$. A further odd prime $\lambda$ has $v_\lambda(W)=1$. It supplies the unit witness for the switching proof, and an outside base prime supplies the second prime. Hence these actual Frey curves satisfy $v_p(\delta_1/\delta_D)=|T|(1+j)$. The positive rational ratios satisfy $\delta_1/\delta_D\ge (2p^{j+1}/\kappa)^{|T|}$ by Theorem 6.1(b.2). The valuation one at $\lambda$ prevents $W$ from being a global $p$-th power. Thus balance, two global outside powers and all the prescribed local powers permit arbitrarily large ratios even for fixed $D,d,e,p$. An exponent bound for actual equalities still requires an upper comparison using the global third power beyond its valuations on $D$. [Balanced controls in either placement](PrimitiveCubicPoint.md#finitely-many-halves-and-splitting-at-prescribed-primes)

Lean checks the equality of cokernel valuations from the switched formulas, the sum over successive pairs retaining the witness, and the valuation of the component product. The geometric comparison and the isogeny and finiteness results enter through the cited written proofs. [Lean declarations](ThreePowers.lean)

## What one lowered eigenform detects

Let $W=B^p$ be the even term, $p\ge5$ prime. If $3\mid B$, **every** minimal weight-two target $g$ satisfies

$$
 [\mathbb Q(a_3(g)):\mathbb Q]\ \ge\
 \left\lceil\frac{\log p}{\log(4+2\sqrt3)}\right\rceil.                    \tag{3}
$$

The outside exponents, their prime factors and the level may all vary. A rational $a_3(g)$ already forces $p\le7$.

**The target and the prime 3.** For the exact level, order the signed terms as $a+b+c=0$ with $b$ even and $a\equiv-1\bmod4$. This changes the positive ordered Frey curve at most by the quadratic twist by $-1$. At odd primes the twist is unramified. Twisting both forms back multiplies their traces by the same sign and preserves the trace field at 3. The odd component valuations and the switching proof of (1)–(2) apply to either ordering. Write $n_q=v_q(XYH)$. Extracting all $p$-th powers leaves three pairwise coprime coefficients with valuations less than $p$. Dieulefait–Soto then give a characteristic-zero newform of weight two, trivial character and exact minimal weight-two level

$$
 L_{\min}=2\prod_{\substack{q\ {\rm odd},\ q\mid XYH\\p\nmid n_q}}q
$$

whose residual representation matches $E[p]$. At 2 the normalized curve is multiplicative since $v_2(W)\ge5$, with minimal discriminant valuation $2v_2(W)-8\not\equiv0\bmod p$. At $p$ the product retains $p$ in the non-finite-flat case and omits it in the finite-flat case, including $p\mid B$. In particular $3\mid B$ always removes 3. [Dieulefait–Soto, §3, Theorem 3.4 and Proposition B.1](https://arxiv.org/pdf/1811.05957#page=11) · [Exact levels and twists](JointFreyComparisons.md#the-two-lowered-levels)

More generally, fix one normalized weight-two newform $g$ of trivial character and intrinsic level $L$. Let $\lambda$ be a prime of its Hecke field above $p$, put $e_\lambda=v_\lambda(p)$ with $v_\lambda(\lambda)=1$, and suppose $a_\ell(g)\equiv a_\ell(E)\bmod\lambda^m$ at all primes $\ell\nmid pNL$, for one $m\ge1$. Chebotarev gives equality of the two trace functions modulo $\lambda^m$ on $G_{\mathbb Q}$. Suppose $E$ is multiplicative at 3 and $3\nmid L$. Tate uniformization gives the trace $\epsilon_3(3+1)$ of a Frobenius lift, where $\epsilon_3$ is the actual split sign. The bad Hecke coefficient on the original level is $\epsilon_3$. Put $F=\mathbb Q(a_3(g))$, $\mu=\lambda\cap\mathcal O_F$, $e'=e(\lambda/\mu)$ and $f_\mu=[\mathcal O_F/\mu:\mathbb F_p]$. All conjugates of $a_3(g)$ are real of absolute value at most $2\sqrt3$. Thus $4-\epsilon_3a_3(g)$ is totally positive, is divisible by $\mu^{\lceil m/e'\rceil}$ and gives

$$
 p^{f_\mu\lceil m/e'\rceil}
 \ \le\ N_{F/\mathbb Q}(4-\epsilon_3a_3(g))
 \ \le\ (4+2\sqrt3)^{[F:\mathbb Q]}.                                  \tag{4}
$$

Taking $m=1$ gives (3). This uses only the field of the one trace. The same proof applies whenever 3 is multiplicative and removed, including through an odd outside term. [Kraus, congruence (6)](https://doi.org/10.4153/CJM-1997-056-2) · [Dieulefait–Jiménez-Urroz–Ribet, the trace-field norm at a removed prime](https://arxiv.org/pdf/1111.5592#page=3)

**Precision at the omitted primes.** For every odd $q\mid B$ omitted from $L$,

$$
 \frac m{e_\lambda}\ \le\ 1+v_p(v_q(B)).                                \tag{5}
$$

First take $q\ne p$. In a Tate basis there is an inertia element $\tau$ acting as $U=\left(\begin{smallmatrix}1&n\\0&1\end{smallmatrix}\right)$ with $n=v_q(\Delta_{\min})=2p\,v_q(B)$. The $p$-adic tame character is onto, and the unit part of the Tate parameter has all its $p$-power roots over the maximal unramified extension. The nonsplit quadratic character is unramified too. Global irreducibility of $E[p]$ supplies an element $\sigma$ with matrix $G$ whose lower-left entry is a unit, since otherwise the Tate line modulo $p$ would be globally invariant. The target is unramified at $q$. Evaluating the global trace congruence at $\sigma$ and $\tau\sigma$ gives $\operatorname{tr}(UG)-\operatorname{tr}(G)=nG_{21}\equiv0\bmod\lambda^m$. This proves (5) even for a ramified coefficient prime. For several omitted primes the precision is bounded by the **minimum** of their bounds. Attainment requires a global eigenform congruence. [Tate uniformization](https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf) · [Ribet, §3](https://math.berkeley.edu/~ribet/Articles/toulousela.pdf#page=7)

At $q=p\mid B$ with $p\nmid L$, finite flatness gives (5). Every invariant geometric line of $E[p]$ would be an eigenspace for complex conjugation, whose distinct eigenspaces are defined over $\mathbb F_p$. Thus irreducibility here is absolute. Carayol's trace theorem identifies the reduced lattices over $\mathcal O_\lambda/\lambda^m$. To construct a finite flat model of the target lattice quotient, use the rational $\lambda$-summand $V$ of $V_p A_g$. The abelian variety $A_g$ has good reduction at $p$, and $T_0=V\cap T_p A_g$ is saturated. After scaling the target lattice $T$, choose $j$ with $p^jT_0\subseteq\lambda^mT\subseteq T\subseteq T_0$. Then $T/\lambda^mT$ is a subquotient of $T_0/p^jT_0\subseteq A_g[p^j]$. Schematic closures and finite flat quotients supply its model. [Carayol, Theorem 1](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0884-03.pdf#page=1) · [Ribet, §§2 and 4 on the modular abelian variety](https://math.berkeley.edu/~ribet/Articles/annalen_253.pdf#page=9)

The subgroup generated by $1$ in the additive group of $\mathcal O_\lambda/\lambda^m$ has order $p^h$, $h=\lceil m/e_\lambda\rceil$. Thus the identified Frey lattice quotient contains $E[p^h]$, which inherits a finite flat model. Let $U/\mathbb Q_p$ be the unramified extension of degree at most two over which the reduction splits. Its absolute ramification index is $1<p-1$. Raynaud's full faithfulness identifies the closure of the Tate subgroup and its quotient with $\mu_{p^h}$ and the constant $\mathbb Z/p^h$. The fibre over $1$ is then an integral $\mu_{p^h}$-torsor. Its generic Kummer class is the Tate parameter, and integral Kummer classes over $\mathcal O_U$ come from units because its Picard group vanishes. Hence $p^h\mid v_p(\Delta_{\min})=2p\,v_p(B)$, proving (5). This argument at $p$ supplies no good-prime Frobenius trace. [Raynaud's theorem in Conrad, Lemma 4.1](https://math.stanford.edu/~conrad/papers/gpscheme.pdf#page=36) · [Flat Kummer sequence](https://stacks.math.columbia.edu/tag/03PK)

**The integral complement.** For the classical optimal curve, Agashe–Ribet–Stein give $v_p(r_E)=v_p(\delta_{1,N})$ since $p^2\nmid N$ at every odd prime. Here $r_E$ is the largest modulus for congruence of $f_E$ to an integral cusp form in its Petersson orthogonal complement at level $N$. That cusp form can be a linear combination. To see the precision distinction on actual Frey curves, fix distinct outside primes $d,e\ge7$ and $p\ge5$. In the balanced construction take any nonempty even set $T$ of odd primes away from $p$, including 3 if desired, and choose $k_q=1$ at each $q\in T$. The Hensel condition there is $p>2v_q(e)$, which holds. One obtains two exact outside powers, $v_q(W)=p$ on $T$, and $v_\ell(W)=1$ at a further odd prime. The switching proof gives $v_p(\delta_1/\delta_D)=|T|$ for $D=\prod_{q\in T}q$, using $\ell$ as unit witness. The integral complement therefore admits a congruence modulo $p^{|T|}$. Extract the maximal $p$-th power from each of the three integers. The same level theorem then gives a residual match with a newform omitting $T$. Every single target omitting even one prime of $T$ has normalized precision at most one. The valuation at $\ell$ prevents a third global power. Taking $3\in T$ and letting $p$ grow also forces unbounded trace degrees on these controls by (4). Targets retaining all of $T$ escape this precision test. [Agashe–Ribet–Stein, Theorem 2.2](https://www.wstein.org/papers/ars-congruence/current.pdf#page=2) · [Balanced controls](PrimitiveCubicPoint.md#finitely-many-halves-and-splitting-at-prescribed-primes)

**Finiteness at bounded trace degree.** Fix distinct outside primes $d,e\ge7$ and $D_0\ge1$. Only finitely many primitive equalities across all even-term primes $p\ge5$ admit even one minimal-level target with $[\mathbb Q(a_3(g)):\mathbb Q]\le D_0$, hence also with full Hecke degree at most $D_0$. Indeed $3\mid B$ for $p>P_3(d,e)$ by saturation. Consequently $p\le\max\{P_3(d,e),(4+2\sqrt3)^{D_0}\}$, and Darmon–Granville applies at each remaining signature. The saturation cutoff is ineffective. With $3\mid B$ already given, (3) is effective and independent of the outside exponents, including 3, 4 and repeated exponents. Allowing $d,e$ to vary supplies no uniform saturation cutoff here. A bound on the trace degree of **one** genuine minimal target per equality in terms of $d,e$ would bound $p$ for that pair. The known rationality threshold grows with the lowered level. [Forced divisor theorem](OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3) · [Dieulefait–Soto, Theorem 3.5](https://arxiv.org/pdf/1811.05957#page=13)

Lean checks the trace calculation over a commutative ring and the logarithmic degree inequality from norm divisibility and the conjugate bounds. Level lowering, the finite flat argument and saturation are written proofs. [Lean declarations](ThreePowers.lean)

From the checkout root, the full certificate runs on Lean 4.36.0 with

```sh
ssh len 'cd /opt/lean/mathlib && /opt/lean/bin/lake env /opt/lean/bin/lean -j1 --stdin' < ThreePowers.lean
```
