# Beal (7, 7, p): Unconditional All-Prime Exclusion of p | c via Kraus's Hyperelliptic Jacobian

Can the prime exponent $p$ divide $c$ in a primitive solution of $a^7+b^7=c^p$? [Billerey, Chen, Dieulefait and Freitas, II, Theorem 1.2](https://arxiv.org/abs/2308.07062v2) supply the comparison of Kraus’s genus-three Frey Jacobian with the Jacobian of $y^2=x^7+1$ after normalization. The [earlier density argument](SevenSevenPUpgrade.md) left open primes where traces could agree.

Here the extra information comes from reduction at $p$ itself. We treat $p=2,3,7$ separately. For other primes, $p\mid c$ gives three nodes in the reduction of the Frey curve. In the ordinary case the three nodes give the same Frobenius sign, constraining the comparisons at all three primes above $p$ simultaneously. The resulting exclusion covers every prime exponent on the branch $p\mid c$. [Research record](../research/results/signatures.md#all-prime-p-nmid-c-for-7-7-p)

## Main Theorem

**Theorem 1 (All-prime second-case exclusion for $(7, 7, p)$).**
*For **every** prime $p \ge 2$, the generalized Fermat equation*
$$a^7 + b^7 = c^p$$
*has **no** nontrivial primitive integer solution $(a, b, c) \in \mathbb Z^3$ ($abc \neq 0$, $\gcd(a,b,c) = 1$) satisfying $p \mid c$.*

Combined with [SevenSevenPUpgrade.md](SevenSevenPUpgrade.md), every nontrivial primitive solution to $a^7 + b^7 = c^p$ ($p \ge 2$ prime) satisfies
$$4 \mid ab, \qquad 2 \nmid c, \qquad 7 \nmid c, \qquad \text{and} \qquad p \nmid c.$$

**Corollary 2 (Independent all-prime proof of $p \nmid c$ for $(5, 5, p)$).**
*The exact same local-at-$p$ argument applied to Kraus's genus-$2$ Frey Jacobian $J_5(a,b)$ over $\mathbb Q(\sqrt{5})$ via BCDF Vol. I (`arXiv:2205.15861v5`, *J. Reine Angew. Math.* 2025, Theorem 1.8) gives an independent, uniform proof that for every prime $p \ge 2$, $a^5 + b^5 = c^p$ has no nontrivial primitive solution with $p \mid c$.*

---

## Proof of Theorem 1

### 1. Reduction to $p \notin \{2, 3, 7\}$ and BCDF Vol. II Normalization

For $p \in \{2, 3\}$, the equation $x^7 + y^7 = z^p$ has no nontrivial primitive solutions at all by Darmon–Merel (1997); for $p = 7$, it is Fermat's Last Theorem for exponent $7$ (Lamé 1839; Wiles 1995; cf. BCDF Vol. II, §2).

Assume now that $p \notin \{2, 3, 7\}$ is a prime (so $p = 5$ or $p \ge 11$), and suppose for contradiction that $(a, b, c) \in \mathbb Z^3$ is a nontrivial primitive solution to $a^7 + b^7 = c^p$ with $p \mid c$. In particular, $p \mid a^7 + b^7$ and, by primitivity, $p \nmid ab$. (Note that unlike the elliptic-curve argument in [SevenSevenPUpgrade.md](SevenSevenPUpgrade.md), the present proof does not require first separating $p \mid a + b$ from $p \mid \phi_7(a,b)$: $p \mid a^7 + b^7$ suffices directly.)

Let $K = \mathbb Q(\zeta_7)^+ = \mathbb Q(\omega_1)$ where $\omega_j = \zeta_7^j + \zeta_7^{-j}$ ($j = 1, 2, 3$). The cubic totally real field $K$ has discriminant $49$ (so $p$ is **unramified** in $K$) and maximal totally real ring of integers $\mathcal O_K = \mathbb Z[\omega_1]$, with unique primes $\mathfrak q_2 = (2)$ and $\mathfrak q_7 = (2 - \omega_1)$ above $2$ and $7$. Let $M = \mathbb Q(\zeta_7) = K(\sqrt{-7})$.

By BCDF Vol. II, Theorem 1.2(1) (`T:other`), every nontrivial primitive solution satisfies $2 \mid ab$ and $7 \nmid a + b$. Switching $(a, b) \leftrightarrow (b, a)$ and/or negating $(a, b, c) \mapsto (-a, -b, -c)$ preserves $a^7 + b^7 = c^p$, primitivity, $abc \neq 0$, and $p \mid c$ (since $p$ is odd). Thus we may normalize $(a, b)$ so that
$$a \equiv 0 \pmod 2 \qquad \text{and} \qquad b \equiv 1 \pmod 4.$$

Let $C_7(a,b)/\mathbb Q$ be Kraus's genus-$3$ hyperelliptic Frey curve (BCDF Vol. I §3; Vol. II §6.1):
$$C_7(a,b) : y^2 = x^7 + 7ab x^5 + 14a^2b^2 x^3 + 7a^3b^3 x + b^7 - a^7, \qquad \Delta(C_7(a,b)) = -2^{12} \cdot 7^7 \cdot (a^7 + b^7)^6,$$
and let $J = J_7(a,b)/K$ denote the base change of its Jacobian to $K$, which is of $\mathrm{GL}_2(K)$-type (Vol. I Theorem 3.11; Vol. II Theorem 6.1). Set $J_0 := J_7(0,1)/K$, the base change to $K$ of the Jacobian of
$$C_7(0,1) : y^2 = x^7 + 1.$$

Under the normalization $a \equiv 0 \pmod 2$, $b \equiv 1 \pmod 4$, the proof of BCDF Vol. II Theorem 1.2(2) (`vol2.tex`, §8.1, pp. 21–22) establishes the following unconditionally for **every** prime $p \notin \{2, 3, 7\}$ (explicitly covering $p \mid a^7 + b^7$ via Vol. I Theorem 7.4 for finiteness at $\mathfrak q \mid p$, Vol. I Lemma 6.7 for non-bad-dihedrality at multiplicative primes above $p$, Vol. II Proposition 6.2 for absolute irreducibility, and Vol. I Theorem 8.3 for refined level lowering): for any prime $\mathfrak p \mid p$ of $K$, the residual representation $\bar\rho_{J, \mathfrak p} : G_K \to \mathrm{GL}_2(\mathbb F_{\mathfrak p})$ is **absolutely irreducible** and satisfies (with **no** quadratic twist $\chi$ under this normalization):
$$\bar\rho_{J, \mathfrak p} \simeq \bar\rho_{g, \mathfrak P}$$
for some prime $\mathfrak P \mid p$ of $K_g = K$, where $g$ is the unique surviving Hilbert newform (Form 5) of parallel weight $2$, trivial character, and level $\mathfrak q_2^2 \mathfrak q_7^2$, corresponding to $J_0 = J_7(0,1)/K$.

*Remark on the twist $\chi$ and the prime $\mathfrak P$.*
1. Even without normalizing $(a, b)$, the quadratic character $\chi$ appearing in the headline statement of BCDF Vol. II Theorem 1.2(2) arises solely from swapping $(a, b) \leftrightarrow (b, a)$ or negating $(a, b) \mapsto (-a, -b)$, both of which twist $C_7(a,b)$ by $-1$ (Vol. I Proposition 3.3; Vol. II §8.1). Thus $\chi \in \{1, \chi_{-1}|_{G_K}\}$ is unramified at every odd prime $p$ and evaluates to the constant $\left(\frac{-1}{p}\right) \in \{\pm 1\}$ at every prime $\mathfrak q \mid p$ when $p \equiv 1 \pmod 7$. Under our normalization, $\chi = 1$.
2. By BCDF Vol. I Proposition 9.2 (`pp:compatilbeIdeal`), there exists $\tau \in \mathrm{Gal}(K/\mathbb Q)$ such that $\tau(\mathfrak P) = \mathfrak p$ and $\bar\rho_{J, \mathfrak p} \simeq \bar\rho_{{}^\tau g, \mathfrak p}$, where $a_{\mathfrak q}({}^\tau g) = \tau(a_{\mathfrak q}(g)) = a_{\tau(\mathfrak q)}(J_0)$ by Vol. I Lemma 3.14 (`lem:K-inv_traces`). Because $\bar\rho_{J, \mathfrak p}$ is absolutely irreducible, this isomorphism is exact (and in particular holds after restricting to any decomposition group $G_{K_{\mathfrak q}}$ for $\mathfrak q \mid p$).

---

### 2. Purely Toric Reduction of $J_7(a,b)$ at Every $\mathfrak q \mid p$

Since $p \mid a^7 + b^7$ and $p \nmid 2 \cdot 7 \cdot ab$, set
$$z_1 := -\frac{a^4}{b^3} \in \mathbb F_p^\times.$$
Then in $\mathbb F_p$:
$$z_1^2 = \frac{a^8}{b^6} = (-ab)\cdot\frac{-a^7}{b^7} \equiv -ab \pmod p, \qquad z_1^7 = -\frac{a^{28}}{b^{21}} = -\frac{a^{28}}{(-a^7)^3} \equiv a^7 \pmod p.$$
Over $\mathbb F_p(\zeta_7)$, the right-hand side of $C_7(a,b) \bmod p$ factors identically as
$$x^7 + 7ab x^5 + 14a^2b^2 x^3 + 7a^3b^3 x + b^7 - a^7 \equiv (x - 2z_1)\prod_{j=1}^3 (x - \omega_j z_1)^2 \pmod p.$$
(Certified over any commutative ring in Lean 4 as `Beal.SevenSevenPAllPrimes.nodal_factorization_C7`: from $\sum_{k=0}^6 \zeta_7^k = 0$ one has $e_1(\omega_j)=-1$, $e_2(\omega_j)=-2$, $e_3(\omega_j)=1$, so $\prod_{j=1}^3(x - \omega_j z_1) = x^3 + z_1 x^2 - 2z_1^2 x - z_1^3$, and $(x - 2z_1)(x^3 + z_1 x^2 - 2z_1^2 x - z_1^3)^2 = x^7 - 7z_1^2 x^5 + 14z_1^4 x^3 - 7z_1^6 x - 2z_1^7$.)
Because $2 - \omega_j = -\zeta_7^{-j}(1 - \zeta_7^j)^2$ and $\omega_j - \omega_k = \zeta_7^j(1 - \zeta_7^{k-j})(1 - \zeta_7^{-j-k})$ divide $7$ in $\mathbb Z[\zeta_7]$ and $p \neq 7$, the four roots $2z_1, \omega_1 z_1, \omega_2 z_1, \omega_3 z_1$ are pairwise distinct in $\overline{\mathbb F}_p$.

Consequently, $C_7(a,b)/\mathbb Q_p$ already has **bad semistable nodal reduction** over $\mathbb Z_p$ with $1$ irreducible rational component and $3$ ordinary double points, and $J_7(a,b)/\mathbb Q_p$ has **purely toric (multiplicative) reduction of full toric rank $3$** (BCDF Vol. I Proposition 5.7 and Theorem 5.9(d)), becoming split multiplicative over a finite **unramified** extension $L/\mathbb Q_p$.

1. **Inertia at every $\mathfrak q \mid p$ (all $p \notin \{2, 3, 7\}$):**
   By Mumford uniformization $0 \to T[p^n] \to J[p^n] \to Y/p^n Y \to 0$ over $L$ (Vol. I §7.1) — and as explicitly established in BCDF Vol. I, proof of Proposition 6.5 (`vol1.tex:2123–2124`) — the $K$-equivariant exact sequence on $V_p(J)$ yields, for every $\mathfrak q \mid p$ and $\mathfrak p \mid p$:
   $$\bar\rho_{J, \mathfrak p}|_{I_{\mathfrak q}}^{\mathrm{ss}} \simeq \bar\chi_p|_{I_{\mathfrak q}} \oplus 1.$$

2. **Uniform Frobenius sign when $p \equiv 1 \pmod 7$ ($K_{\mathfrak q} = \mathbb Q_p$):**
   When $p \equiv 1 \pmod 7$, we have $\zeta_7 \in \mathbb F_p$, so all three nodes $(\omega_j z_1, 0)$ ($j = 1, 2, 3$) are $\mathbb F_p$-rational. At node $j$, the two tangent slopes are $\pm\sqrt{c_j}$ where
   $$c_j = (\omega_j z_1 - 2z_1) \prod_{k \neq j} (\omega_j z_1 - \omega_k z_1)^2 = (\omega_j - 2) z_1 \cdot \square.$$
   Since $2 \cdot 4 \equiv 1 \pmod 7$, we have the exact identity (certified in Lean 4 as `Beal.SevenSevenPAllPrimes.tangent_slope_square_identity`):
   $$\omega_j - 2 = \zeta_7^j + \zeta_7^{-j} - 2 = (\zeta_7^{4j} - \zeta_7^{-4j})^2 \in (\mathbb F_p^\times)^2 \qquad (j = 1, 2, 3),$$
   and $z_1 = -a^4 / b^3 = (-b) \cdot (a^2 / b^2)^2$. Therefore **all three nodes have the exact same Legendre symbol**:
   $$\left(\frac{c_1}{p}\right) = \left(\frac{c_2}{p}\right) = \left(\frac{c_3}{p}\right) = \left(\frac{z_1}{p}\right) = \left(\frac{-b}{p}\right) =: \epsilon \in \{\pm 1\}.$$
   By Bosch–Lütkebohmert–Raynaud (*Néron Models*, §9.2, Example 8), the dual graph of the special fiber $\bar C_7(a,b)/\mathbb F_p$ consists of one vertex with three self-loops, and $\mathrm{Frob}_p$ fixes (if $\epsilon = +1$) or reverses (if $\epsilon = -1$) the orientation of every self-loop simultaneously. Hence $\mathrm{Frob}_p$ acts on $X(T) = H_1(\Gamma, \mathbb Z)$ as the **scalar $\epsilon \in \{\pm 1\}$**, so $G_{\mathbb Q_p}$ acts on $V_p(T) = \mathrm{Hom}(X(T), \mathbb Q_p(1))$ via the scalar character $\lambda(\epsilon)\chi_p$ (where $\lambda(\epsilon)$ is the unramified character sending $\mathrm{Frob}_p \mapsto \epsilon$). Because $\det \rho_{J, \mathfrak p} = \chi_p$ (Vol. I Theorem 2.3), $G_{\mathbb Q_p}$ acts on the entire $3$-dimensional unramified quotient $Y \otimes \mathbb Q_p = V_p(J)/V_p(T)$ via the **scalar** $\lambda(\epsilon^{-1}) = \lambda(\epsilon)$. Since $J_7(a,b)$ is defined over $\mathbb Q$ and $\lambda(\epsilon)$ is a scalar taking values in $\{\pm 1\} \subset \mathbb Q$, conjugating $G_{\mathbb Q_p}$ by $\tilde\sigma \in G_{\mathbb Q}$ leaves $\lambda(\epsilon)$ invariant. Thus, for fixed $\mathfrak p \mid p$ and **all three** primes $\mathfrak q \in \{\mathfrak p_1, \mathfrak p_2, \mathfrak p_3\}$ of $K$ above $p$:
   $$\bar\rho_{J, \mathfrak p}|_{G_{K_{\mathfrak q}}}^{\mathrm{ss}} \simeq \lambda(\epsilon)\bar\chi_p \oplus \lambda(\epsilon) \qquad (\text{with the SAME } \epsilon \in \{\pm 1\} \text{ at all three } \mathfrak q \mid p).$$

---

### 3. Case I: All Non-Ordinary Primes $p \equiv 2, 3, 4, 5, 6 \pmod 7$

Since $p \notin \{2, 7\}$, the curve $C_7(0,1): y^2 = x^7 + 1$ has good reduction at $p$. Moreover, the automorphism $(x, y) \mapsto (\zeta_7 x, y)$ over $M = \mathbb Q(\zeta_7)$ embeds the maximal order $\mathcal O_M = \mathbb Z[\zeta_7] \hookrightarrow \mathrm{End}_M(J_0)$, and taking $\mathrm{Gal}(M/K)$-invariants embeds the full maximal order $\mathcal O_K = \mathbb Z[\omega_1] \hookrightarrow \mathrm{End}_K(J_0)$. Thus $J_0[\mathfrak P] \subset J_0[p]$ realizes $\bar\rho_{g, \mathfrak P}$.

**Lemma 3 ($p$-rank zero for all $p \not\equiv 1 \pmod 7$).**
*For every prime $p \notin \{2, 7\}$ with $p \not\equiv 1 \pmod 7$, the abelian threefold $J_{0, \mathbb F_p}$ has $p$-rank $0$.*

*Proof.* The Cartier–Manin (Hasse–Witt) matrix $M = (c_{i,j})_{1 \le i,j \le 3} \in M_3(\mathbb F_p)$ of $y^2 = x^7 + 1$ has entries
$$c_{i,j} = [x^{pi - j}](x^7 + 1)^{(p-1)/2} \pmod p.$$
Every nonzero monomial of $(x^7 + 1)^{(p-1)/2}$ has degree divisible by $7$, so $c_{i,j} = 0$ unless $pi \equiv j \pmod 7$. On $\{1, 2, 3\}$, the directed graph of edges $i \to j$ with $pi \equiv j \pmod 7$ is:
- $p \equiv 6 \pmod 7$: empty ($M = 0$);
- $p \equiv 2 \pmod 7$: $\{1 \to 2\}$ ($M^2 = 0$);
- $p \equiv 4 \pmod 7$: $\{2 \to 1\}$ ($M^2 = 0$);
- $p \equiv 3 \pmod 7$: $\{1 \to 3 \to 2\}$ ($M^3 = 0$);
- $p \equiv 5 \pmod 7$: $\{2 \to 3 \to 1\}$ ($M^3 = 0$).

In all five cases the directed graph is acyclic, so $M^3 = 0$ (certified in Lean 4 as `Beal.SevenSevenPAllPrimes.hasse_witt_nilpotent_non_ordinary` and `hasse_witt_matrix_cube_zero`). Since $M$ has entries in $\mathbb F_p$, $M^{(p)} = M$, and therefore
$$p\text{-rank}(J_{0, \mathbb F_p}) = \mathrm{rank}\!\left(M \cdot M^{(p)} \cdot M^{(p^2)}\right) = \mathrm{rank}(M^3) = 0. \qquad \square$$

**Contradiction via Raynaud's Theorem.**
Fix any prime $\mathfrak q \mid p$ of $K$. By Lemma 3, $\mathcal J_0[p](\overline{\mathbb F}_p) = \{0\}$, so the finite flat group scheme $\mathcal J_0[p]$ over $\mathcal O_{K_{\mathfrak q}}$ is **connected**: its $\overline{\mathbb F}_p$-fiber has a local Artinian coordinate ring, so every closed subgroup scheme and every faithfully flat quotient of a closed subgroup scheme over $\overline{\mathbb F}_p$ also has a local coordinate ring, and therefore $\mathcal J_0[p]$ admits **no nonzero étale finite flat subquotient** (even after any unramified base change).

On the other hand, from Section 2 we have $\bar\rho_{J, \mathfrak p}|_{I_{\mathfrak q}}^{\mathrm{ss}} \simeq \bar\chi_p \oplus 1$. Via $\bar\rho_{J, \mathfrak p} \simeq \bar\rho_{g, \mathfrak P}$ (and identifying $\mathbb F_{\mathfrak p}$ with $\mathbb F_{\mathfrak P}$ via $\phi_\tau$, which fixes $\mathbb F_p$ and preserves unramifiedness), $J_0[\mathfrak P](\overline{K}_{\mathfrak q}) \subset J_0[p](\overline{K}_{\mathfrak q})$ possesses a $1$-dimensional $\overline{\mathbb F}_p$-subquotient on which $I_{\mathfrak q}$ acts trivially. Passing to a finite unramified extension $L/K_{\mathfrak q}$ over which the action of $\mathrm{Frob}_{\mathfrak q}$ on this line is defined over $\mathbb F_p$ (or trivial), $J_0[p](\overline{L})$ has a nonzero unramified $G_L$-subquotient. Because $p \neq 7$ is unramified in $K$ and $p \ge 5$, the absolute ramification index is $e(L/\mathbb Q_p) = 1 < p - 1$. By **Raynaud's theorem** (*Schémas en groupes de type $(p, \dots, p)$*, Bull. SMF **102** (1974), Théorème 3.3.3), the generic-fiber functor from finite flat group schemes of exponent $p$ over $\mathcal O_L$ to $\mathbb F_p[G_L]$-modules is fully faithful and exact with essential image closed under subquotients. Hence this unramified $G_L$-subquotient extends to a nonzero étale finite flat subquotient of $\mathcal J_0[p]_{\mathcal O_L}$, contradicting the connectedness of $\mathcal J_0[p]_{\overline{\mathbb F}_p}$.

This eliminates all primes $p \equiv 2, 3, 4, 5, 6 \pmod 7$ ($p \neq 2, 3, 7$).

---

### 4. Case II: All Ordinary Primes $p \equiv 1 \pmod 7$ ($p \ge 29$)

Now suppose $p \equiv 1 \pmod 7$ is prime (so $p \ge 29$). Then $p$ splits completely in both $K$ and $M = \mathbb Q(\zeta_7)$:
$$p \mathcal O_K = \mathfrak p_1 \mathfrak p_2 \mathfrak p_3, \qquad \mathfrak p_i \mathcal O_M = \mathfrak P_i \bar{\mathfrak P}_i, \qquad K_{\mathfrak p_i} = M_{\mathfrak P_i} = \mathbb Q_p.$$

**Step 4.1: Jacobi-sum traces and $\mathfrak p$-ordinarity at all three $\mathfrak q \mid p$.**
On $C_7(0,1): y^2 = x^7 + 1$, the holomorphic differentials $\omega_k = x^{k-1}dx/y$ ($k = 1, 2, 3$) satisfy $[\zeta_7]^*\omega_k = \zeta_7^k \omega_k$, so the CM type of $J_0$ is the primitive CM type $\Phi = \{1, 2, 3\} \subset (\mathbb Z/7\mathbb Z)^\times \simeq \mathrm{Gal}(M/\mathbb Q)$, with reflex CM type $\Phi^* = \Phi^{-1} = \{1, 4, 5\}$ and $\Phi^* \sqcup c\Phi^* = \mathrm{Gal}(M/\mathbb Q)$.

Fix $\mathfrak q_1 \mid p$ in $K$ and a prime $\mathfrak Q \mid \mathfrak q_1$ of $M$, with $\mathfrak q_1 \mathcal O_M = \mathfrak Q \bar{\mathfrak Q}$. Let $\chi_{\mathfrak Q} : \mathbb F_p^\times \to \mu_7 \subset \mathcal O_M^\times$ be the seventh-power residue character $\chi_{\mathfrak Q}(u) \equiv u^{(p-1)/7} \pmod{\mathfrak Q}$, and let $\chi_2 : \mathbb F_p^\times \to \{\pm 1\}$ be the quadratic character. By the standard point-count formula for $y^2 = x^7 + 1$ over $\mathbb F_p$:
$$\#C_7(0,1)(\mathbb F_p) = p + 1 + \sum_{j=1}^6 J(\chi_2, \chi_{\mathfrak Q}^j), \qquad J(\chi_2, \chi_{\mathfrak Q}) := \sum_{u \in \mathbb F_p \setminus \{0, -1\}} \chi_2(u + 1)\chi_{\mathfrak Q}(u) \in \mathbb Z[\zeta_7],$$
and the Frobenius trace of $J_0$ at $\mathfrak q_1$ is the totally real algebraic integer
$$\alpha := a_{\mathfrak q_1}(J_0) = -\left(J(\chi_2, \chi_{\mathfrak Q}) + \overline{J(\chi_2, \chi_{\mathfrak Q})}\right) \in \mathcal O_K.$$
By Stickelberger's theorem, the prime ideal factorization of the Jacobi sum in $\mathcal O_M = \mathbb Z[\zeta_7]$ is
$$\big(J(\chi_2, \chi_{\mathfrak Q})\big) = \prod_{\tau \in \Phi^*} \tau(\mathfrak Q), \qquad \big(\overline{J(\chi_2, \chi_{\mathfrak Q})}\big) = \prod_{\tau \in c\Phi^*} \tau(\mathfrak Q).$$
Because $\Phi^* \sqcup c\Phi^* = \mathrm{Gal}(M/\mathbb Q)$ and $\mathrm{Gal}(M/\mathbb Q)$ acts simply transitively on the six primes of $M$ above $p$, for **every** prime $\widetilde{\mathfrak P}$ of $M$ above $p$, **exact one** of $J(\chi_2, \chi_{\mathfrak Q})$ and $\overline{J(\chi_2, \chi_{\mathfrak Q})}$ lies in $\widetilde{\mathfrak P}$. Therefore $\alpha = -(J + \bar J) \notin \mathfrak p_i$ for all $i \in \{1, 2, 3\}$: $J_0/\mathbb Q_p$ has **good ordinary reduction**, and $g$ (hence ${}^\tau g$) is **$\mathfrak p$-ordinary at all three primes $\mathfrak q \in \{\mathfrak p_1, \mathfrak p_2, \mathfrak p_3\}$**.

**Step 4.2: Matching the unramified Frobenius eigenvalues at all three $\mathfrak q \mid p$.**
By the connected–étale exact sequence $0 \to \mathcal J_0[p^\infty]^0 \to \mathcal J_0[p^\infty] \to \mathcal J_0[p^\infty]^{\text{\'et}} \to 0$ over $\mathbb Z_p$ (or equivalently, by local-global compatibility for ordinary parallel weight $2$ Hilbert modular forms at primes $\mathfrak q \mid p$ with $K_{\mathfrak q} = \mathbb Q_p$, Wiles 1988, Theorem 2; Saito 2009), for every $\mathfrak q \in \{\mathfrak p_1, \mathfrak p_2, \mathfrak p_3\}$:
$$\bar\rho_{{}^\tau g, \mathfrak p}|_{G_{K_{\mathfrak q}}}^{\mathrm{ss}} \simeq \lambda(u_{\mathfrak q}^{-1}) \bar\chi_p \oplus \lambda(u_{\mathfrak q}),$$
where $u_{\mathfrak q} \in \mathbb Z_p^\times$ is the unique $p$-adic unit root of $X^2 - \iota_{\mathfrak p}(a_{\mathfrak q}({}^\tau g)) X + p = 0$, so that
$$u_{\mathfrak q} \equiv a_{\mathfrak q}({}^\tau g) = a_{\tau(\mathfrak q)}(J_0) \pmod{\mathfrak p}.$$
(Note that passing between geometric and arithmetic Frobenius replaces $u_{\mathfrak q}$ by $u_{\mathfrak q}^{-1}$, which leaves the congruence $u_{\mathfrak q} \equiv \epsilon \pmod{\mathfrak p}$ unchanged because $\epsilon = \pm 1 \implies \epsilon^{-1} = \epsilon$.)

Comparing $\bar\rho_{J, \mathfrak p}|_{G_{K_{\mathfrak q}}}^{\mathrm{ss}} \simeq \lambda(\epsilon)\bar\chi_p \oplus \lambda(\epsilon)$ (Section 2) with $\bar\rho_{{}^\tau g, \mathfrak p}|_{G_{K_{\mathfrak q}}}^{\mathrm{ss}} \simeq \lambda(u_{\mathfrak q}^{-1})\bar\chi_p \oplus \lambda(u_{\mathfrak q})$ via Jordan–Hölder uniqueness — using $\bar\chi_p|_{I_{\mathfrak q}} \neq 1$ since $p \ge 29 > 2$ so that the unramified constituents must match — yields
$$a_{\tau(\mathfrak q)}(J_0) \equiv \epsilon \pmod{\mathfrak p} \qquad \text{for ALL THREE } \mathfrak q \in \{\mathfrak p_1, \mathfrak p_2, \mathfrak p_3\}.$$

**Step 4.3: Galois invariance, Weil bound, and parity contradiction.**
By BCDF Vol. I Lemma 3.14 (`lem:K-inv_traces`), as $\mathfrak q$ runs over $\{\mathfrak p_1, \mathfrak p_2, \mathfrak p_3\}$, the values $a_{\tau(\mathfrak q)}(J_0)$ run over the complete Galois orbit $\{\sigma(\alpha) : \sigma \in \mathrm{Gal}(K/\mathbb Q)\}$. Thus $\sigma(\alpha) \equiv \epsilon \pmod{\mathfrak p}$ for all $\sigma \in \mathrm{Gal}(K/\mathbb Q)$, equivalently $\alpha \equiv \epsilon \pmod{\sigma^{-1}(\mathfrak p)}$ for all $\sigma$. Since $\{\sigma^{-1}(\mathfrak p) : \sigma \in \mathrm{Gal}(K/\mathbb Q)\} = \{\mathfrak p_1, \mathfrak p_2, \mathfrak p_3\}$ is the complete set of primes of $K$ above $p$, we obtain
$$\alpha - \epsilon \in \mathfrak p_1 \mathfrak p_2 \mathfrak p_3 = p \mathcal O_K.$$
Let $\beta := (\alpha - \epsilon)/p \in \mathcal O_K$. Because $|J(\chi_2, \chi_{\mathfrak Q})| = \sqrt{p}$ (Weil bound), every real embedding $\sigma : K \hookrightarrow \mathbb R$ satisfies $|\sigma(\alpha)| \le 2\sqrt{p}$. For every prime $p \ge 29$ (indeed every $p \ge 7$), we have $4p < (p - 1)^2$, i.e. $2\sqrt{p} + 1 < p$ (certified in Lean 4 as `Beal.SevenSevenPAllPrimes.weil_bound_forces_exact_equality`), whence
$$|\sigma(\beta)| = \frac{|\sigma(\alpha) - \epsilon|}{p} \le \frac{2\sqrt{p} + 1}{p} < 1 \qquad \forall \sigma : K \hookrightarrow \mathbb R.$$
Taking the norm gives $|N_{K/\mathbb Q}(\beta)| = \prod_\sigma |\sigma(\beta)| < 1$; since $N_{K/\mathbb Q}(\beta) \in \mathbb Z$, we must have $\beta = 0$, i.e.
$$\alpha = \epsilon = \pm 1.$$

However, for every $u \in \mathbb F_p \setminus \{0, -1\}$, $\chi_2(u + 1) \in \{+1, -1\}$ satisfies $\chi_2(u + 1) \equiv 1 \pmod 2$. Since $(p - 1)/7$ is even, $\chi_{\mathfrak Q}(-1) = 1$, and summing the nontrivial character $\chi_{\mathfrak Q}$ over $\mathbb F_p^\times$ gives $0$, so
$$J(\chi_2, \chi_{\mathfrak Q}) = \sum_{u \neq 0, -1} \chi_2(u + 1)\chi_{\mathfrak Q}(u) \equiv \sum_{u \neq 0, -1} \chi_{\mathfrak Q}(u) = -\chi_{\mathfrak Q}(-1) = -1 \pmod{2\mathbb Z[\zeta_7]}.$$
Applying complex conjugation gives $\overline{J(\chi_2, \chi_{\mathfrak Q})} \equiv -1 \pmod{2\mathbb Z[\zeta_7]}$, and adding yields
$$\alpha = -\big(J(\chi_2, \chi_{\mathfrak Q}) + \overline{J(\chi_2, \chi_{\mathfrak Q})}\big) \equiv 2 \equiv 0 \pmod{2\mathbb Z[\zeta_7] \cap \mathcal O_K = 2\mathcal O_K},$$
which contradicts $\alpha = \pm 1$ (`Beal.SevenSevenPAllPrimes.even_trace_contradicts_pm_one`).

*(Independent congruence contradiction mod $\mathfrak q_7$: since $\chi_{\mathfrak Q}(u) \equiv 1 \pmod{1 - \zeta_7}$, one has $J(\chi_2, \chi_{\mathfrak Q}) \equiv \sum_{u \neq 0,-1} \chi_2(u + 1) = -\chi_2(1) = -1 \pmod{1 - \zeta_7}$, so $\alpha \equiv 2 \pmod{\mathfrak q_7}$, contradicting $\pm 1 \not\equiv 2 \pmod 7$.)*

*(Robustness note: even without proving that all three signs $\epsilon_{\mathfrak q_1}, \epsilon_{\mathfrak q_2}, \epsilon_{\mathfrak q_3} \in \{\pm 1\}$ coincide, pigeonhole gives two equal signs, so $p^2 \mid N_{K/\mathbb Q}(\alpha - \epsilon)$, which contradicts $|N_{K/\mathbb Q}(\alpha - \epsilon)| \le (2\sqrt{p}+1)^3 < p^2$ for all $p > 75$; the only smaller primes $p \equiv 1 \pmod 7$ are $p \in \{29, 43, 71\}$, where direct evaluation gives $\alpha \bmod \mathfrak p_i \in \{(-14,-13,4),\, (-2,-18,-3),\, (21,22,20)\}$, none equal to $\pm 1$.)*

This eliminates all primes $p \equiv 1 \pmod 7$ and completes the proof of Theorem 1. $\blacksquare$

---

## Proof Sketch of Corollary 2 ($a^5 + b^5 = c^p$)

For $r = 5$, $K = \mathbb Q(\sqrt{5})$, $M = \mathbb Q(\zeta_5)$, the cases $p \in \{2, 3, 5\}$ are resolved by Darmon–Merel / Wiles. For $p \notin \{2, 3, 5\}$, normalizing $a \equiv 0 \pmod 2$, $b \equiv 1 \pmod 4$ via BCDF (2019, Theorem 1.4), BCDF Vol. I Theorem 1.8 (`eliminate-to-CM`, proof §11, `vol1.tex:3389–3412`) gives $\bar\rho_{J_5(a,b), \mathfrak p} \simeq \bar\rho_{J_5(0,1), \mathfrak P}$ with no twist. When $p \mid c$:
- With $z_1 = +a^3 / b^2 \in \mathbb F_p^\times$, $C_5(a,b) \bmod p$ factors as $(x - 2z_1)\prod_{j=1}^2(x - \omega_j z_1)^2$, giving purely toric reduction of rank $2$, $\bar\rho_{J_5(a,b),\mathfrak p}|_{I_{\mathfrak q}}^{\mathrm{ss}} \simeq \bar\chi_p \oplus 1$, and for $p \equiv 1 \pmod 5$ uniform node sign $\epsilon = \left(\frac{a}{p}\right)$ (since $\omega_j - 2 = (\zeta_5^{3j} - \zeta_5^{-3j})^2$).
- For $p \equiv 2, 3, 4 \pmod 5$, the $2 \times 2$ Hasse–Witt matrix of $y^2 = x^5 + 1$ has $M^2 = 0$, so $p\text{-rank}(J_5(0,1)_{\mathbb F_p}) = 0$, contradicting Raynaud's theorem ($e = 1 < p - 1$ for $p \ge 5$).
- For $p \equiv 1 \pmod 5$ ($p \ge 11$), Stickelberger's factorization with $\Phi^* = \{1, 3\}$ gives good ordinary reduction, matching at both $\mathfrak q \mid p$ forces $\alpha - \epsilon \in p\mathcal O_K$, and $2\sqrt{p} + 1 < p$ ($p \ge 11 \ge 7$) forces $\alpha = \pm 1$, contradicting $\alpha \in 2\mathcal O_K$ (and $\alpha \equiv 2 \pmod{\mathfrak q_5}$). $\blacksquare$

---

## Verification and Remaining Gap

- **Lean 4 certification (`SevenSevenPAllPrimes.lean`):** Formally certifies `hasse_witt_nilpotent_non_ordinary`, `hasse_witt_matrix_cube_zero`, `nodal_factorization_C7`, `tangent_slope_square_identity`, `weil_bound_forces_exact_equality`, and `even_trace_contradicts_pm_one` with standard axioms only (`lake env lean SevenSevenPAllPrimes.lean`).
- **Python verification (`verify_seven_seven_p_all_primes.py`):** Indepently verifies Hasse–Witt nilpotence $M^3 = 0$, exact Frobenius $L$-polynomials and Newton slopes of $C_7(0,1)$ at $p \in \{5, 11, 13, 17, 19, 29\}$, nodal factorizations and node Legendre symbols at $p \in \{29, 43, 71, 127\}$, Jacobi-sum traces and Stickelberger valuations for all $28$ primes $p \equiv 1 \pmod 7$ up to $1000$ (and all $40$ primes $p \equiv 1 \pmod 5$ up to $1000$ for $C_5(0,1)$), and explicit elimination of all $28$ former trace-collision primes in $[17, 10\,000]$ ($9$ via Case I and $19$ via Case II).
- **Remaining gap for $(7, 7, p)$:** Every nontrivial primitive solution to $a^7 + b^7 = c^p$ ($p \ge 11$ prime) is now unconditionally confined to the single trivial-solution-aligned branch $4 \mid ab$, $2 \nmid c$, $7 \nmid c$, $p \nmid c$ (matching $(1, 0, 1) \mapsto \texttt{196a1}$ on $E_{a,b}$ and $J_7(0,1)$ on $J_7(a,b)$). Resolving this remaining branch for general primes $p$ is blocked by the Cartan case of Darmon's big-image conjecture (BCDF Vol. I Conjecture 1.3; Vol. II Corollary 1.3) and, on $E_{a,b}$, the Frey–Mazur conjecture.
