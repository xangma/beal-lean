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

**Other reduced even-term exponents.** For $W=B^3$ the same proof gives (1)–(2) if $E[3]$ is irreducible. A least-height primitive counterexample with an even cube satisfies this hypothesis by the [3-isogeny descent](#descent-from-a-rational-3-isogeny). At arbitrary height, for $W=B^h$, $h=3$ or $4$, and every even $T\subseteq S$, Theorem 6.1 gives

$$
 v_\lambda(\delta_{1,N})\ \ge\
 \sum_{q\in T}v_\lambda(2h\,v_q(B))-|T|v_\lambda(\kappa).
$$

At $(h,\lambda)=(3,3),(4,2)$ the summands are $1+v_3(v_q(B))$ and $3+v_2(v_q(B))$, respectively. The theorem allows a correction at these characteristics. At every prime $\lambda>163$ the valuation of the ratio is exactly the displayed sum before correction.

**Consequence for varying exponents.** Fix distinct odd outside primes $d,e\ge7$ and an integer $m\ge1$. The forced-divisor theorem puts any $m$ specified odd primes in $B$ for $p>P(d,e,m)$, taking the first $m$ for definiteness. Apply it to the signed equation with $W$ isolated. Then $p^m\mid\delta_{1,N}$ for every such equality. For each fixed $m$ only finitely many primitive equalities for this pair can have $v_p(\delta_{1,N})<m$, by fixed-signature finiteness at the remaining primes. The cutoff is ineffective. [Forced divisors for arbitrary multiplicities](OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

**Limit of the comparison.** Pasten's Theorem 7.2 gives $\log\delta_{D,M}< (1/24+\epsilon)\varphi(D)M\log N$ for sufficiently large $N$. His Theorem 16.7 bounds $\prod_{q\mid XYH}v_q(XYH)$ by $K_\epsilon\operatorname{rad}(XYH)^{8/3+\epsilon}$. Both upper estimates grow with the unrestricted base primes. Equation (2) also leaves the nonnegative $v_p(\delta_{D,M})$ in the classical degree. [Pasten, Theorem 7.2](https://arxiv.org/pdf/1705.09251#page=34) · [Theorem 16.7](https://arxiv.org/pdf/1705.09251#page=69)

In fact fix $d,e\ge7$ distinct, $p\ge5$ prime, and any nonempty even set $T$ of odd primes. The balanced construction gives two global outside prime powers and $v_q(W)=p k_q$ at every $q\in T$. Choose all $k_q=p^j$ for arbitrarily large $j$. A further odd prime $\lambda$ has $v_\lambda(W)=1$. It supplies the unit witness for the switching proof, and an outside base prime supplies the second prime. Hence these actual Frey curves satisfy $v_p(\delta_1/\delta_D)=|T|(1+j)$. The positive rational ratios satisfy $\delta_1/\delta_D\ge (2p^{j+1}/\kappa)^{|T|}$ by Theorem 6.1(b.2). The valuation one at $\lambda$ prevents $W$ from being a global $p$-th power. Thus balance, two global outside powers and all the prescribed local powers permit arbitrarily large ratios even for fixed $D,d,e,p$. An exponent bound for actual equalities still requires an upper comparison using the global third power beyond its valuations on $D$. [Balanced controls in either placement](PrimitiveCubicPoint.md#finitely-many-halves-and-splitting-at-prescribed-primes)

Lean checks the equality of cokernel valuations from the switched formulas, the sum over successive pairs retaining the witness, and the valuation of the component product. The geometric comparison and the isogeny and finiteness results enter through the cited written proofs. [Lean declarations](../lean/ThreePowers.lean)

## All prime labels in the classical modular degree

Let \(T=XYH\) for a primitive positive sum \(X+Y=H\) with \(8\mid T\). Use the curve \(E:y^2=x(x-X)(x+Y)\) in this order, its conductor \(N\) and its **classical optimal** modular degree \(\delta=\delta_{1,N}\). Write \(m_\ell=v_\ell(T)\) and \(a_{6'}=a/(2^{v_2(a)}3^{v_3(a)})\). Then

$$
 J=\left(\prod_{\substack{\ell\mid T\\ \ell\ {\rm odd}}}m_\ell\right)_{6'}
 \ \mid\ \delta .
$$

In particular, present the three terms as \(U_i^{e_i}\), with each \(e_i\) independently 4 or an odd prime. The unique even term gives \(8\mid T\). On the **same** curve, simultaneously for every prime label \(p\ge5\),

$$
 v_p(\delta)\ \ge\
 \sum_{i:e_i=p}\ \sum_{\substack{\ell\mid U_i\\ \ell\ {\rm odd}}}
             \bigl(1+v_p(v_\ell(U_i))\bigr).
$$

Indeed the three bases have disjoint prime support, and \(m_\ell=p\,v_\ell(U_i)\) on each such base. This includes \(\ell=p\), repeated labels, and either placement of the even term. A base that is a power of two contributes an empty sum. Labels 3 and 4 impose no assertion at characteristics 3 and 2 here. Their base multiplicities can still contribute to \(J\) at other characteristics.

**The auxiliary prime.** Fix *any* prime \(p\ge5\). Some odd \(w\mid T\) has \(p\nmid m_w\). Otherwise, put the even term in the middle of the signed sum and absorb signs into the odd powers. Removing \(p\)-th powers gives \(a^p+2^k b^p+c^p=0\) with coprime nonzero integer roots, \(k=v_2(T)\bmod p\), \(0\le k<p\). Fermat's last theorem rules out \(k=0\). Ribet's Theorem 3 rules out \(2\le k<p\), and also \(k=1\) because \(v_2(T)\ge3\) then gives \(2\mid b\). This argument supplies one \(w\), possibly \(p\) itself. [Witness proof](FreyDivisionFields.md#the-equality-supplies-a-transvection) · [Ribet, Theorem 3](https://math.berkeley.edu/~ribet/Articles/acta.pdf#page=3)

**The prime left on the level side.** Let \(F\) be any even-cardinality set of odd primes dividing \(T\). Put \(D=\prod_{\ell\in F}\ell,\ M=N/D\), write \(\delta_F=\delta_{D,M}\), and let \(\pi:J_0^D(M)\to A_F\) be the optimal quotient attached to \(E\). As above, every odd \(\ell\mid T\) exactly divides \(N\) and has cyclic geometric component group of order \(2m_\ell\) on \(E\), even for nonsplit reduction. The full dyadic conductor stays in \(M\). The irreducibility of \(E[p]\) gives a prime-to-\(p\) isogeny from \(E\) to \(A_F\), so their component groups have the same \(p\)-primary order. [Isogeny and switching proof](#the-even-exponent-in-the-classical-modular-degree) · [Rational isogeny classification, Theorem 4.6](https://doi.org/10.1112/tlm3.12024)

For \(q\mid T\) odd with \(q\notin F\), we have \(q\parallel M\). The image of \(\pi_*\) on geometric components at \(q\) has order prime to \(p\). Indeed the Hecke operator at each prime \(v\nmid pN\) acts on this image both by \(v+1\) and by \(a_v(E)\). An image of order divisible by \(p\) would give the residual characteristic polynomials of \(1\oplus\chi_p\) at all such \(v\), contrary to irreducibility by Chebotarev and Brauer–Nesbitt. Now \(\pi\pi^\vee=[\delta_F]\). Functoriality of Néron models gives \(\pi_*(\pi^\vee)_*=[\delta_F]\) on \(\Phi_q(A_F)\). Thus \(\delta_F\) kills the cokernel of \(\pi_*\). This cyclic cokernel has the full \(p\)-primary order of \(\Phi_q(A_F)\). In particular

$$
                         v_p(\delta_F)\ \ge\ v_p(m_q).
$$

This uses geometric components at \(q\) and good Frobenius traces away from \(pN\), so also works for \(q=p\). [Pastén, definition of the modular degree](https://arxiv.org/pdf/1705.09251v4#page=15) · [Proof of Lemma 6.14](https://arxiv.org/pdf/1705.09251v4#page=31)

**Combining the primes.** When \(w\in F\), the switched comparison above gives
\[
 v_p(\delta)-v_p(\delta_F)=\sum_{\ell\in F}v_p(m_\ell).
\]
Indeed interchanging any pair of primes of \(F\) in Proposition 6.13 equates the \(p\)-valuations of their component cokernels, since the two level-side images have prime-to-\(p\) order. The cokernel at \(w\) divides the component order there, a \(p\)-unit. Switching in pairs beginning with \(w\) now gives the displayed identity at every even size. Only the switched primes need multiplicative reduction. [Pastén, Proposition 6.13](https://arxiv.org/pdf/1705.09251v4#page=30)

Take \(S=\{\ell\mid T:\ell\text{ odd},\ p\mid m_\ell\}\). If \(S\) is empty the lower bound is zero. If \(|S|\) is odd, use \(F=S\cup\{w\}\). If \(|S|\) is positive and even, choose \(q\in S\) and use \(F=(S\setminus\{q\})\cup\{w\}\). The remaining \(\delta_F\) supplies \(v_p(m_q)\) by the level-side inequality. This proves \(v_p(J)\le v_p(\delta)\) in every case, even if \(w\) is the sole odd prime of \(T\) outside \(S\). The choices of \(F\) may depend on \(p\). Since \(\delta\) is fixed, the prime powers multiply.

**Size of the divisor.** The known numerical bounds leave room for \(J\) uniformly as the conductor grows. In fact let \(\Delta_{\min}\) be the minimal discriminant of this \(E\). Since \(v_\ell(\Delta_{\min})=2m_\ell\) at the odd primes of \(T\), \(J\le\tau(|\Delta_{\min}|)\), where \(\tau\) counts positive divisors. Pastén's divisor estimate (16), \(N\le|\Delta_{\min}|\), and his Theorem 7.6 at \(D=1\) with \(\epsilon=1\) give, for effectively sufficiently large \(N\),
\[
 \log J \ \le\ \frac{1.07\log|\Delta_{\min}|}{\log\log N}
       \ <\ \frac{7.49}{\log\log N}\log\delta .
\]
Thus \(J\le\delta^\eta\) for each \(\eta>0\) once \(N\) exceeds an effective threshold depending only on \(\eta\). Also Theorem 16.7 gives \(J\ll_\epsilon \operatorname{rad}(T)^{8/3+\epsilon}\) with \(\operatorname{rad}(T)\le2N\). Its logarithm is already \(O(\log N)\), within the classical upper bound of order \(N\log N\) for \(\log\delta\). [Pastén, (16)](https://arxiv.org/pdf/1705.09251v4#page=35) · [Theorem 7.6 and its proof](https://arxiv.org/pdf/1705.09251v4#page=36) · [Theorem 16.7](https://arxiv.org/pdf/1705.09251v4#page=69) · [Theorem 7.2](https://arxiv.org/pdf/1705.09251v4#page=34)

The divisibility is an arithmetic restriction on the whole optimal degree. No individual eigenform of a prescribed congruence depth is produced. The cap for one target at a prime omitted from its level and the sign test for exact-level targets give no upper valuation on this degree. An exclusion for the original equality still requires an independent arithmetic restriction incompatible with the divisor on the same curve. [Single-form precision](#what-one-lowered-eigenform-detects) · [Exact-level indices](FullLevelFreyCongruences.md#what-one-index-detects)

Lean checks the order of an element in the component cokernel from the composition identity, and the parity argument from the two valuation comparisons. The geometry, the odd witness and the size estimates have written proofs. [Lean declarations](../lean/ThreePowers.lean)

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

Lean checks the trace calculation over a commutative ring and the logarithmic degree inequality from norm divisibility and the conjugate bounds. Level lowering, the finite flat argument and saturation are written proofs. [Lean declarations](../lean/ThreePowers.lean)

From the checkout root, the full certificate runs on Lean 4.36.0 with

```sh
ssh len 'cd /opt/lean/mathlib && /opt/lean/bin/lake env /opt/lean/bin/lean -j1 --stdin' < ThreePowers.lean
```

## Descent from a rational 3-isogeny

**If the even term of a least-height primitive Beal counterexample is a cube or a power of two, its classical Frey curve has irreducible $E[3]$ over $\mathbb F_3$.** Either summand or the right side can be even. The two odd terms have independently chosen exponents, each 4 or an odd prime. An even cube may have arbitrary prime divisors and multiplicities. For other even terms the following criterion specifies exactly when the linear factors give a smaller three-power equality.

**The rational parameter in both directions.** For $E:y^2=x(x-X)(x+Y)$, the change $T=(x+Y)/H$ gives a quadratic twist of the Legendre curve with $\lambda=Y/H$. A cyclic subgroup of order three is rational exactly when its two nonzero points have rational common $T$-coordinate. A quadratic twist acts by a scalar sign on $E[3]$, preserving its lines. The 3-division polynomial and its completed square at a root are
\[
 3T^4-4(1+\lambda)T^3+6\lambda T^2-\lambda^2=0,\qquad
 (\lambda+2T^3-3T^2)^2=4[T(T-1)]^3 .
\]
Here $T\ne0,1$ because $\lambda\ne0,1$. Set $w=(\lambda+2T^3-3T^2)/(2T(T-1))$, so $w^2=T(T-1)$. Then $s=w/T$ satisfies $T=1/(1-s^2)$ and $\lambda=(1+2s)/((1-s)(1+s)^3)$. Writing $(1+2s)/(1-s)=v/u$ in lowest terms gives
\[
 P=u(u+2v)^3,\quad Q=v(2u+v)^3,\quad R=(u+v)(u-v)^3,\qquad
 \lambda=Q/P,\quad P-Q=R .
\]
Conversely $T=(2u+v)^2/(3u(u+2v))$ is a rational root for this $\lambda$. The excluded ratios $v/u=0,\infty,-2,-1/2,1,-1$ are exactly the cases $PQR=0$. For the signed triple $(u,v,-u-v)$ the cyclic products $a_i(a_j-a_k)^3$ are $(P,-Q,-R)$. Permuting the entries permutes these products up to a common sign, and simultaneous negation leaves the products unchanged. We may therefore use $u>v>0$ and permute the original exponents with their terms. The primitive positive differences have largest term corresponding to $P$ in this ordering. [Kohel, §2.2, division polynomials and their kernels](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/thesis.pdf#page=17)

**Content and height.** Set $g=\gcd(u-v,3)$ and
\[
 (a_1,a_2,a_3)=(u,v,u+v),\qquad
 (b_1,b_2,b_3)=(u+2v,2u+v,u-v)/g .
\]
The gcd of the first two numerators of $b$ is $\gcd(u-v,3v)=g$, and their difference is the third numerator. Both triples are pairwise coprime within themselves. Also $\gcd(u,2u+v)=\gcd(v,u+2v)=1$. Thus the common content of $P,Q,R$ is exactly $g^3$, either 1 or 27, and the three original positive terms are precisely $a_i b_i^3$. Indeed the ratios determine a unique primitive triple. For each $i$, $\gcd(a_i,b_i)=\gcd(a_i,2)$. This follows by reducing the numerator of $b_i$ modulo $a_i$ and using $\gcd(u,v)=1$ and $g$ odd. In particular no exceptional factor at 3 remains. We have $b_1\ge2$, since $g=3$ implies $u-v\ge3$ and $b_1=v+(u-v)/3$. Hence $H=u b_1^3\ge8u>3(u+v)$. Both $a_1+a_2=a_3$ and $b_1+b_3=b_2$ are positive primitive sums of strictly smaller height.

**Which powers descend.** Write $a_i b_i^3=B_i^{k_i}$ and let $j$ index the unique even $a_j$. Exactly $b_j$ is even as well. At each odd prime the factors of a given product are coprime. Consequently the two odd $a_i$ retain their assigned exponents, and each odd $b_i$ is a power of exponent $k_i/\gcd(k_i,3)$. If the even term $W=a_j b_j^3$ is a cube, $a_j$ is a cube too by taking valuations, including at 2. This gives a primitive three-power equality of height $u+v<2u\le H/4$. Unit entries cause no exception, since a three-power equality with a unit would require consecutive powers and the sole nontrivial pair is 8 and 9. This proves the even-cube assertion by minimality. For $W=B^3$ this gives $v_3(\delta_{1,N})\ge\sum_{\ell\mid B,\,\ell\ {\rm odd}}(1+v_3(v_\ell(B)))$ and the exact ratio (2) for every even-cardinality subset, including subsets containing 3. The comparison still requires a separate upper bound on the modular degree to exclude the irreducible branch. [Mihăilescu](https://doi.org/10.1515/crll.2004.048) · [Pasten, Proposition 6.13](https://arxiv.org/pdf/1705.09251#page=30)

Put $t=v_2(a_j)$ and $h=v_2(b_j)$. Of $t,h$ one is 1 and the other at least 2. Indeed $u$ and $u+2v$ differ by 2 modulo 4 when $u$ is even, likewise for $v$ and $2u+v$ when $v$ is even, and for $u+v$ and $u-v$ when both $u,v$ are odd. The odd division by $g$ preserves these valuations. Thus $v_2(W)=t+3h\ge5$ on the isogeny branch at any height, excluding it in particular for a fourth power $W=B^4$ with $v_2(B)=1$. For $W=B^k$ with $k$ coprime to 3, $k\mid t+3h$ implies both $t$ and $h$ are coprime to $k$. The even linear factor always loses its assigned exponent. Write $a_j=2^t D^k$ with $D$ odd. For every prime of $D$ its valuation in $D$ equals its valuation in $B$. With $c(D)=\gcd_{\ell\mid D} v_\ell(D)$ and $c(1)=0$, the smaller sum $u+v$ is a three-power equality with freely chosen exponent on its even term **if and only if** $\gcd(t,c(D))\ge3$. This is the gcd of all prime multiplicities of $a_j$.

There is a second test on the same factors. The sum and positive difference of the two odd $a_i$ are $a_j$ and $g b_j$ in some order. Thus at least height neither even integer can be a power of exponent at least three. Whenever both odd $b_i$ are such powers, in particular when both odd-term exponents are coprime to 3, the same argument with their sum and difference excludes $b_j$ and $3a_j/g$. All these sums are primitive and bounded by $3(u+v)<H$.

For example, suppose $k$ is coprime to 3, $v_2(W)\ge5$ is different from 1 modulo 3, and some prime $\ell\ge5$ occurs exactly once in $B$. Then any isogeny parameter for that equality would make **all four even candidates fail**. Indeed $t=1$ is impossible, so $h=1$ and both $b_j,g b_j$ have valuation one at 2. Since $v_\ell(W)=k$ is indivisible by 3, all of it occurs in $a_j$. Both $a_j,3a_j/g$ have the coprime valuations $t,k$ at 2 and $\ell$. This is an obstruction to obtaining a three-power sum from either pair of odd factors. Existence of an equality with these data remains open.

**Power-of-two even term.** Here $a_j=2^t$ and $b_j=2^h$. If $t\ge3$, the two odd $a_i$ already give descent. If $t=2$, then $h=1$ and their sum is $\max(4,2g)\le6$. Two distinct coprime positive odd powers of exponents at least three cannot have so small a sum. If $t=1$, the two distinct positive odd powers differ by 2 and sum to $g2^h$, so they are $g2^{h-1}\pm1$. An entry 1 would make the other 3. Two odd squares cannot differ by 2 modulo 8. Otherwise one entry is $x^m$ with $x\ge3$ odd and $m\ge3$ odd. In $x^m-1$ and $x^m+1$ division by $x-1$ and $x+1$, respectively, gives odd integers at least $x^2-x+1>3$. The appropriate quotient would divide $g2^{h-1}$, whose odd part is at most 3. This proves the assertion for powers of two without a height cutoff.

These implications concern the rational 3-isogeny branch. An irreducible $E[3]$ supplies no such parameter. The isogeny correspondence, primitive normalization and valuation arguments above are written proofs. Lean verifies the completed square, the converse root, the signed difference identity, the gcd bound at 3, the extraction of the smaller powers and the strict height bound. [Lean certificates](../lean/ThreePowers.lean)

## All full rational 2-torsion endpoints

For any primitive positive three-power equality $X+Y=H$, the complete list of primitive positive root-difference triples reachable by rational 2-power isogenies consists of the original triple and **one neighbor for each square summand when $H$ is also a square**. Exchange the summands to write the selected one as $X=a^2$, with $H=c^2$, $c>a>0$, and $Y=B^s$. Put $d=\gcd(c-a,c+a)$, $m=(c-a)/d$, $n=(c+a)/d$. The neighbor is
\[
                    m^2+\frac{4ac}{d^2}=n^2 .                              \tag{6}
\]
This lists triples up to exchanging the summands and quadratic twisting. Rational translation of the roots preserves their differences, and common rational scaling preserves the primitive positive triple after ordering and clearing content. In particular, if none of the three bases is itself a perfect power and the exponents are reduced, only fourth powers can be squares. A fourth-power difference is excluded below, so the original triple is the only one in its 2-power list in that regime.

**The three quotients and the end of each path.** Translate the chosen root of $y^2=x(x-X)(x+Y)$ to zero and write the equation as $y^2=t(t^2+At+b)$. The quotient by $(0,0)$ is
\[
 y'^2=z\bigl(z^2-2Az+(A^2-4b)\bigr),\qquad
 z=t+A+b/t,\quad y'=y(1-b/t^2).
\]
At the roots $-Y,0,X$ the pairs $(A,b)$ are respectively $(-Y-H,YH)$, $(Y-X,-XY)$ and $(X+H,XH)$. The other two quotient roots are $A\pm2\sqrt b$. The middle quotient has just one rational point of order two. At either extreme, $b$ is a square exactly when both positive factors are squares, by primitivity. The quotient roots are then $0,(c-a)^2,(c+a)^2$ up to common sign. Their differences have content $d^2$, since $d$ divides both $2a$ and $2c$ and $\gcd(a,c)=1$. This proves (6), including positivity and primitivity. [Vélu, formulas (8)–(10)](https://aghitza.github.io/publications/translation-velu.pdf#page=3)

A quotient with a single rational order-two point can only take the dual edge back. At a full neighbor (6), using $n^2$ and $m^2$ returns the input because $n-m=2a/d$, $n+m=2c/d$ and their gcd is $2/d$. Its other possible forward edge would need $4ac/d^2$ to be a square. This would make $a,c$ both squares and $B^s$ the difference of two coprime positive fourth powers, excluded for every $s\ge3$. Thus every path has been accounted for. A noncyclic isogeny kernel contains $E[\ell]$ for some prime $\ell$ and factors through $[\ell]$. After removing these multiplications a cyclic 2-power kernel decomposes into rational degree-two steps along its unique subgroup chain. If both summands and $H$ are squares, reduction modulo 4 forces $c$ odd and exactly one square summand even. The two neighbors then have heights on opposite sides of $H$, so the list has no duplicates. [Bennett, §1, fourth-power difference theorem](https://doi.org/10.1017/S0004972720000441) · [Chiloyan–Lozano-Robledo, Table 2 and §6](https://arxiv.org/pdf/2001.05616#page=5)

When $E[3]$ is irreducible the same list exhausts **all rationally isogenous Frey triples**. Any odd prime dividing a cyclic kernel would give a rational line on $E$ at that prime. The rational $4p$-isogeny argument above excludes all $p\ge5$. In fact, the presence of even one full neighbor implies irreducibility at 3 at any height. Besides the trivial subgroup and its three order-two subgroups, $E$ then has two rational cyclic order-four subgroups. These are the preimages of the two lines on the quotient different from the image of $E[2]$. An additional rational 3-line would yield at least twelve rational cyclic subgroups by taking products, exceeding Kenku's bound of eight. Thus an even cube with this square pair satisfies (1)–(2) at $p=3$ at any height. On a reducible $E[3]$ branch a degree-three quotient remains a separate possibility. [Chiloyan–Lozano-Robledo, Theorems 4.3 and 4.6](https://arxiv.org/pdf/2001.05616#page=6)

**The exact power test.** Write $\nu(N)=\gcd_{\ell\mid N}v_\ell(N)$ for $N>1$ and $\nu(1)=0$. When an original square has odd assigned exponent $r$, its positive square root retains exponent $r$. For assigned exponent 4 its root is a square. The following two cases allow all these placements and repetitions.

- If $a,c$ have opposite parity, $d=1$ and $n^2=(c+a)^2>H$. The coprime odd factors $mn=B^s$ are both $s$th powers. Both square differences in (6) are therefore $2s$th powers. Put $t=v_2(ac)$ and $J=ac/2^t$. The remaining difference $4ac$ is a power of exponent at least three exactly when $\gcd(t+2,\nu(J))\ge3$. It always loses the assigned exponent of the original even square. An odd such exponent divides $t$ and cannot divide $t+2$, and $4ac$ is nonsquare by the fourth-power difference theorem.
- If $a,c$ are both odd, $d=2$ and $n^2=((c+a)/2)^2<H$. Here $Y$ is the even term, $B$ is even and $mn=B^s/4$. Of the coprime halves $m,n$, the odd one is $O=o^s$ and the even one is $D=2^{s v_2(B)-2}e^s$ with $e$ odd. At each odd prime in $e$, its multiplicity in $e$ equals its multiplicity in $B$. Thus $O^2$ retains exponent $2s$. The term $D^2$ retains the assigned $s$ precisely for $s\mid4$, and is a power of some exponent at least three precisely for $\nu(D)=\gcd(s v_2(B)-2,s\nu(e))\ge2$. The other difference is $ac$, with $\nu(ac)=\gcd(\nu(a),\nu(c))$ odd since $ac$ is nonsquare. Consequently the smaller triple consists of three powers **if and only if $\nu(D)\ge2$ and $\nu(ac)\ge3$**. If $Y$ itself is square, $mn$ is square in either parity case, so $m,n$ are squares. Then (6) has two fourth powers whose difference cannot be another power.

In particular a least counterexample cannot have $a=\alpha^q$, $c=\gamma^q$ both odd with $q\ge3$ and $Y/4=V^k$ with $k\ge2$. The coprime halves are $M^k,N^k$, giving the smaller primitive equality
\[
                  M^{2k}+(\alpha\gamma)^q=N^{2k}<H .
\]
For varying distinct odd primes $q,s,k\ge5$ this applies, for instance, to $Y=(2^h b^k)^s$ with $b$ odd and $sh\equiv2\bmod k$. No prime divisor of an odd base is prescribed. In the general odd-square case a least counterexample must have $\nu(D)=1$ or $\nu(ac)=1$.

**The earlier irreducible branches.** If the even term is a cube, any smaller neighbor requires $Y=B^3$ and $a,c$ odd. A perfect power $ac$ would force $a=\alpha^q,c=\gamma^q$ for a common odd prime $q$. Then $(\gamma^2)^q+(-\alpha^2)^q=B^3$ contradicts Darmon–Merel for nonzero coprime signed bases, using modularity over $\mathbb Q$. Thus $\nu(ac)=1$ here even without minimality. If the even term is a power of two, a smaller neighbor would require $Y=2^j$ and $a,c$ odd. The coprime halves of product $2^{j-2}$ give $a=2^{j-2}-1,c=2^{j-2}+1$. For $j=3$ this has $a=1$. For $j\ge4$ it requires three consecutive nontrivial perfect powers, since $a,c$ are themselves powers of exponents at least two. This contradicts the theorem on consecutive powers. Hence on both least-height branches, where irreducibility at 3 was proved above, rational isogenies yield no strictly smaller Beal equality. This exhausts this descent on those branches and leaves the original equations open. [Darmon–Merel, Main Theorem (3)](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf#page=2) · [Breuil–Conrad–Diamond–Taylor, Theorem A](https://doi.org/10.1090/S0894-0347-01-00370-8) · [Mihăilescu](https://doi.org/10.1515/crll.2004.048)

Lean checks the quotient equation, the square criterion, the gcd bound, the inverse normalization identities and the explicit smaller power equality. The graph exhaustion and the use of published Diophantine theorems are written proofs. [Lean certificates](../lean/ThreePowers.lean)

## The degree-three quotient and the complete rational-isogeny test

Let $X+Y=H$ be any primitive positive equality of powers with independently reduced exponents (4 or an odd prime). Up to quadratic twist, primitive normalization and exchange of summands, the rational isogeny class of its Frey curve contains **at most one strictly smaller root-difference triple**. On the irreducible $E[3]$ branch it is the odd-square case of (6). On the reducible branch there is exactly one other endpoint with full rational 2-torsion. Use the positive ordering from the rational 3-isogeny parameterization above and put
\[
 L=u+2v,\quad M=2u+v,\quad D=u-v,\quad g=\gcd(D,3),\qquad
 (a_1,a_2,a_3)=(u,v,u+v),\quad (b_1,b_2,b_3)=(L,M,D)/g,
\]
where $u>v>0$ are coprime. The original terms $W_i=a_i b_i^3$ satisfy $W_2+W_3=W_1=H$. The other primitive triple is
\[
        W'_2+W'_3=W'_1,\qquad W'_i=a_i^3 b_i,\qquad
        \frac{W'_1}{H}=\left(\frac{gu}{u+2v}\right)^2.                 \tag{7}
\]
It is smaller exactly for $g=1$, and larger for $g=3$.

**Images of the marked roots.** Before dividing by $g^3$, use the model $y^2=f(x)=x(x-Q)(x-P)$ with $P=uL^3$, $Q=vM^3$. The kernel points $\pm S$ have abscissa $T=(LM)^2/3$ by the Legendre formula above. For each root $e=0,Q,P$, the addition law gives $x((e,0)\pm S)=e+f'(e)/(T-e)$. Vélu's formula (7) therefore gives the image abscissa $\xi_e=3e-2T+2f'(e)/(T-e)$. The denominators are nonzero since $3(T-Q)=M^2D^2$ and $3(T-P)=L^2D^2$. Substitution gives
\[
 \xi_0=-2T+6uvLM,\qquad \xi_Q-\xi_0=9v^3M,\qquad
 \xi_P-\xi_0=9u^3L,\qquad \xi_P-\xi_Q=9(u+v)^3D .
\]
An odd isogeny identifies the full 2-torsion of source and quotient. Dividing the source coordinates $e,T$ by $g^3$ scales all the image differences by $1/g^3$. Their common factor on that model is $9/g^2$, since $a_i^3 b_i$ has exactly the same prime support as $W_i$ for each $i$. The three $W_i$ are pairwise coprime. This proves the primitive normalization, positivity and height in (7). For the dual take $(u',v')=(b_1,b_3)$. Then $g'=3/g$ because $b_1-b_3=3v/g$ and $3\nmid v$ when $g=3$. Its two factor triples are $(b_1,b_3,b_2)$ and $(u,u+v,v)$, recovering the original terms. [Vélu, §2, equation (7)](https://aghitza.github.io/publications/translation-velu.pdf#page=2)

**All rational paths.** The trivial subgroup and the three rational order-two subgroups, each multiplied by either the trivial subgroup or the given 3-line, already give eight distinct rational cyclic subgroups. Kenku's bound exhausts them. A degree-two quotient with full rational 2-torsion would give a rational cyclic subgroup of order four as above. The degree-three quotient has a rational dual 3-line and full rational 2-torsion, so the same count applies to it. Every cyclic degree-six quotient factors through this degree-three curve and then a degree-two quotient with just one rational point of order two. Removing multiplication maps from noncyclic kernels accounts for longer paths. Quadratic twisting preserves rational subgroups and the primitive absolute root differences, and commutes with their quotients. [Chiloyan–Lozano-Robledo, Table 4 and Theorem 4.3](https://arxiv.org/pdf/2001.05616#page=6)

**Exact powers on the quotient.** Write $W_i=B_i^{k_i}$, $t_i=v_2(a_i)$, $h_i=v_2(b_i)$ and let $A_i,C_i$ be the odd parts of $a_i,b_i$. Use $\nu(n)=\gcd_{\ell\mid n}v_\ell(n)$ and $\nu(1)=0$. The odd parts are coprime even at 3. Thus
\[
       \nu(W'_i)=\gcd\bigl(3t_i+h_i,\ 3\nu(A_i),\ \nu(C_i)\bigr).       \tag{8}
\]
Every original term exceeds one by the theorem on consecutive powers, so each $W'_i>1$ as well. The complete test for a smaller three-power equality on this branch is $g=1$ and all three values in (8) at least three. This allows different exponents on the quotient.

At an odd term, every $k_i$ coprime to 3 survives, since the original divisibilities are $k_i\mid v_\ell(a_i)$ at primes of $a_i$ and $k_i\mid3v_\ell(b_i)$ at primes of $b_i$. An assigned cube survives exactly when $b_i$ is a cube. At the unique even term write $t=t_i$, $h=h_i$, $k=k_i$ with $\min(t,h)=1$ and $\max(t,h)\ge2$. Since $k\mid t+3h$, divisibility of $3t+h$ by $k$ is equivalent to $k\mid8h$. For $k$ prime to 3 one has $\gcd(h,k)=1$, so a fourth power survives and an assigned odd prime $k\ge5$ always fails at 2. For $k=3$ one has $3\mid t$ and $h=1$, which also loses the cube at 2. Formula (8) still tests every alternative exponent.

**A restriction on a least counterexample.** Suppose the even term is a fourth power and both odd terms admit exponents at least three coprime to 3. The fourth-power transfer also follows directly from $ab^3=w^4$, since $a^3b=(w^3/b^2)^4$ is an integer and its rational fourth root is integral. In a least counterexample a rational 3-line forces $g=3$, because with $g=1$ all three powers survive on the strictly smaller quotient. In particular $v_3(XYH)$ must be a **positive multiple of three** on this branch. Indeed, for $g=1$ all $b_i$ are units at 3 and exactly one of $u,v,u+v$ is divisible by 3. For $g=3$ all $a_i$ are units there, and exactly one $b_i$ is divisible by 3 because $b_1-b_3=v$ is a unit and $b_2=b_1+b_3$. In the two cases (7) triples or divides by three, respectively, the valuation of the unique affected term. Thus $3\nmid XYH$ rules out the rational 3-line at any height and for every signature. In the fourth-power family the same line is also excluded for a least counterexample when $3\nmid v_3(XYH)$.

Together (6)–(8) give the following necessary and sufficient test for a strictly smaller isogenous primitive three-power equality.

| Source | Condition for descent |
| --- | --- |
| $E[3]$ irreducible | $H=c^2$ and a summand is $a^2$ with $a,c$ odd. For the even integer $D_2$ among $(c-a)/2,(c+a)/2$, one has $\nu(D_2)\ge2$ and $\nu(ac)\ge3$. |
| $E[3]$ reducible | $g=1$ and each of the three gcds in (8) is at least three. |

A least counterexample must fail the condition in its row. On the reducible branch this leaves $g=3$ or a gcd equal to one or two. Both rows allow every placement of the even term, repeated exponents and arbitrary prime multiplicities. The smaller sum of the linear factors gives separate restrictions. The existence of primitive three-power equalities in the remaining configurations stays open.

Lean verifies the differences of the three Vélu images, the signed height comparison, the dyadic divisibility equivalence and the integral fourth-power transfer. The group count and the use of minimality are written proofs. [Lean certificates](../lean/ThreePowers.lean)

## The four Frey lines and the four marked halves

For any primitive positive $X+Y=H$, write $XYH=nt^3$ with $n$ cube-free. Put $D=XY$, $c=X-Y$ and take
\[
 F:\ y^2=x(x-X)(x+Y),\qquad E'_n:\ y^2=x^3+16n^2,\qquad
 P=(a,b)=(-4D/t^2,\ 4Dc/t^3).
\]
There is an explicit $G_{\mathbb Q}$-equivariant bijection $\mathbb P(F[3])\simeq[2]^{-1}(P)$. For a primitive three-power equality, **the full mod-3 image is $\mathrm{GL}_2(\mathbb F_3)$ if and only if $P$ has no rational half**. With a rational half the projective image is a point stabilizer $S_3$.

**The map and its inverse.** The abscissa $x$ of either generator determines its order-three subgroup. The four possible abscissas are the roots of $f(x)=3x^4-4cx^3-6Dx^2-D^2$. For a half $Q$, let $m$ be the slope of its tangent through $-P$ and put $z=tm/2$. The line $y=m(x-a)-b$ intersects $E'_n$ at $-P$ and at the two roots, counted with multiplicity, of
\[
 x^2+(a-m^2)x+(a^2+am^2+2bm).
\]
Those roots coincide exactly when $m^4-6am^2-8bm-3a^2=0$. Their double root is $(m^2-a)/2$. Substituting the coordinates of $P$ gives $g(z)=z^4+6Dz^2-4Dcz-3D^2=0$. The identity
\[
 x^4 g(-D/x)=-D^2 f(x)
\]
gives the bijection. Explicitly, from a line take $z=-D/x$ and recover
\[
 Q=\left(\frac{2(z^2+D)}{t^2},\ \frac{4(z^3+3Dz-Dc)}{t^3}\right).
\]
Conversely its tangent gives $x=-2D/(tm)$. The nonzero constant terms exclude $x=0$ and $m=0$, and a vertical tangent would double to the origin. The tangent construction works even if $P=-P$. Both maps are rational over the ground field and inverse on the geometric points, so they commute with Galois and preserve each point's field of definition. Over the parameter line $\lambda=Y/H$ take $n=\lambda(1-\lambda)$, $t=H$ before cube-free normalization. The covers are identified by $(x/H)(z/H)=-\lambda(1-\lambda)$. The excluded parameters $0,1,\infty$ have $XYH=0$. [Fukuda–Yoshikawa, §4.1, division equation (4.2)](https://arxiv.org/pdf/1503.06449#page=11)

**Twists and ordering.** Scaling $X,Y,H,t$ by a common nonzero rational number scales $x,z$ by that number and fixes $P,Q$. The corresponding quadratic twist of $F$ acts by scalar signs on its generators. The equality fixes the cubic twist through the class of $XYH$ modulo rational cubes. Over $\mathbb Q(\alpha)$ with $\alpha^3=n$, the map $(u,v)\mapsto(\alpha^2u,nv)$ takes $E'_1$ to $E'_n$. Replacing the cube representative by $n'=s^3n$, $t'=t/s$ gives the rational isomorphism $(u,v)\mapsto(s^2u,s^3v)$ of the Mordell models and fixes $z$. Exchanging $X,Y$ sends $x,z$ to $-x,-z$ and $P,Q$ to $-P,-Q$. Cycling the signed terms to $(Y,-H,X)$ translates the Frey coordinate to $x+Y$ and sends $P$ to $P+T$ for $T=(0,4n)$ of order three. Here the chord from $T$ to $P$ has slope $2Y/t$. The corresponding half is $Q-T$. Indeed the translated Frey coordinate gives $z'=Hz/(z-X)$, where $z=X$ would give the order-two abscissa $x=-Y$. The chord from $Q$ to $-T$ gives its new scaled tangent slope as
\[
 -\frac{6DH(z^3+3Dz+2DY)}{(z^2+D)(z^3+3Dz+2D(X+2Y))}=\frac{Hz}{z-X}.
\]
After canceling $H$ the cross-multiplied difference vanishes by $(z^2+4D)g(z)=0$. The chord is defined since $Q=\pm T$ would give $a=0$, and $Q-T$ has a finite tangent since $P+T\ne O$. These operations cover every signed reordering.

**Image on the four points.** The halves form a torsor under $V=E'_n[2]$. Each nonzero element of $V$ pairs the four halves by translation, giving the three partitions into two pairs. Their splitting field is
\[
 L=\mathbb Q(E'_n[2])=\mathbb Q(\sqrt[3]{4n},\sqrt{-3}),
\]
because the nonzero two-torsion abscissas solve $x^3+16n^2=0$. This agrees with the cube roots of $\Delta_F=16(XYH)^2$ in Fukuda–Yoshikawa's partition theorem. For cube-free $n\ne2$ the cubic is irreducible with nonsquare discriminant, so $\mathrm{Gal}(L/\mathbb Q)=S_3$. [Fukuda–Yoshikawa, Definition 3.1 and Lemma 4.1](https://arxiv.org/pdf/1503.06449#page=11)

The four-point image $G\le S_4$ therefore surjects onto $S_3$ on partitions. Its intersection with the translation group $V_4$ is trivial or all of $V_4$, since $S_3$ permutes the three nonzero elements transitively. In the latter case $G=S_4$. In the former case $|G|=6$ and its normal subgroup of order three fixes a unique point, so $G$ is its stabilizer. Thus a rational half is equivalent to a rational 3-line, and either is unique when it exists. Without a rational half the projective image is $\mathrm{PGL}_2(\mathbb F_3)=S_4$. The linear image then contains a lift of the projective class of $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. Both lifts square to $-I$, so the linear image also contains the scalar kernel and is all of $\mathrm{GL}_2(\mathbb F_3)$.

For primitive positive inputs $n=1$ is impossible by Fermat's theorem for cubes, and $n=2$ gives only $1+1=2$ by the signed equation $u^3+v^3=2w^3$. No three-power equality has this twist. The bijection still holds at $1+1=2$, where $P=(-4,0)$. Here $f(x)=3x^4-6x^2-1$ has roots $\pm\sqrt{1\pm2/\sqrt3}$. The positive real root generates a quartic field because $1+2/\sqrt3$ has norm $-1/3$ in $\mathbb Q(\sqrt3)$. Adjoining $\sqrt{-3}$ gives the splitting field of degree eight, so the exceptional projective image is dihedral of order eight. [Darmon–Merel, Main Theorem (1)](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf#page=2)

**Consequences for Beal.** When $n>2$, the rational torsion of $E'_n$ is $\{O,\pm T\}$. Doubling permutes it, so divisibility by two modulo torsion is equivalent to having a rational half. The following implications allow every term placement and arbitrary base multiplicities except where squarefreeness is specified. [Torsion of the marked twist](PrimitiveCubicPoint.md#rational-halving-at-least-height)

- At any height a repeated prime exponent $p\ge5$ forces full mod-3 image. If the two $p$th powers are odd, the rational-half progression would have three consecutive signed $p$th powers. If one is even, its shared gap with the odd $p$th power gives the Ribet exclusion. An even $p$th power with an odd fourth power is excluded from the reducible branch by the same shared-gap theorem. [The progression](PrimitiveCubicPoint.md#rational-halving-at-least-height) · [The shared gap and its normalization at two](PrimitiveCubicPoint.md#the-shared-gap-for-an-even-power-of-prime-exponent)
- In a **least-height** counterexample, a fourth power anywhere, an even cube, or an even term that is a power of two forces full mod-3 image. The $g=3$ possibility in (7) for the fourth-power family is thereby removed. At any height two terms with squarefree nonunit bases and exponents prime to three also suffice, by primitivity of the free class of $P$. [Rational halving](PrimitiveCubicPoint.md#rational-halving-at-least-height) · [Primitivity of the marked point](PrimitiveCubicPoint.md#removing-balance)

A reducible least counterexample must consequently have an even term $B^p$ with $p\ge5$ prime, an odd prime divisor of $B$, and $480\mid XYH$ as forced by the half. Each odd term then has reduced exponent three or a prime at least five different from $p$. The two odd terms cannot both be powers of the same prime exponent at least five. For fixed distinct odd-term primes $d,e\ge7$ the previously proved finiteness of half triples gives only finitely many reducible exceptions even before requiring the even term to be a power. The full-image alternative still permits the original equality. [Finiteness and its scope](PrimitiveCubicPoint.md#finitely-many-halves-and-splitting-at-prescribed-primes)

Lean verifies the tangent factorization, normalization, inverse maps of quartic root sets over every characteristic-zero field and the signed-cycle identity. The elliptic group law, the image calculation and the applications of the no-half theorems use the written proofs. [Lean certificates](../lean/ThreePowers.lean)
