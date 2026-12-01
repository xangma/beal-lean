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
