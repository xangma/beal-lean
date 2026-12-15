# Second-Case Exclusions for Beal $(3, 5, p)$ ($X^5 + Y^3 = Z^p$) Away from $30 \mid Z$

When can the prime exponent divide a base of a primitive sum $X^5+Y^3=Z^p$? This note treats $30\nmid Z$. It uses the Frey family and level lowering of [Pacetti and Villagra Torcomian](https://arxiv.org/abs/2512.17845v1) together with [Jaswal’s irreducibility and classification results](https://doi.org/10.5281/zenodo.23149237). The latter supply the case division used below. Section 1 specifies the inputs used in place of a general large-image assumption.

For $p\mid Z$, the two classes with complex multiplication give exclusions at every eligible prime. The remaining class involves two fixed Jacobians without complex multiplication. The trace tests there give explicit residue classes and a density-one conclusion, which can still leave exceptional primes. The [extension](ThreeFivePExtended.md) treats the branch $30\mid Z$ separately.

Here $(X,Y,Z)$ are nonzero coprime integers. Since all the exponents are odd, sign changes cover every positive ordering of the three powers. Throughout we take primes $p$ outside the exceptional set of Pacetti and Villagra Torcomian,
$$\mathcal P := \{2, 3, 5, 7, 11, 13, 19, 29, 31, 41, 61, 71, 79, 89, 101, 109\}.$$
The proof uses the [modularity theorem of Golfieri Madriaga and Pacetti](https://arxiv.org/abs/2412.08804v2) and the [level-135 argument](Level135.md) for $15\mid Y$. [Lean arithmetic](../lean/ThreeFivePSecondCase.lean) · [Verification script](../scripts/verify_three_five_p_second_case.py) · [Research record](../research/results/signatures.md#second-case-exclusions-for-3-5-p)

---

## Main Theorems

Let $p \notin \mathcal P$ be prime (split or inert in $K = \mathbb Q(\sqrt 5)$) and let $(X, Y, Z)$ be a nontrivial primitive integer solution to $X^5 + Y^3 = Z^p$ with $30 \nmid Z$ (at unrestricted height and arbitrary prime support away from the exponent).

### Theorem A (All-Prime and Density-1 Exclusion of $p \mid Z$)

1. **Class `(Z)` ($6 \mid X$, CM by $\mathbb Q(\zeta_5)$) — all-prime exclusion:** For **every** prime $p \notin \mathcal P$, no solution in Class `(Z)` satisfies $p \mid Z$ (removing both inert-in-$\mathbb Q(\zeta_5)$ primes and all split primes $p \equiv 1 \pmod 5$ via split-RM trace pinning and the rational order-5 point $[\infty_+ - \infty_-] \in J_{0,c}(\mathbb Q)[1 - \zeta_5]$).
2. **Class `(T)` ($30 \mid Y$, CM by $K(\sqrt{-3})$) — all-prime exclusion:** For **every** prime $p \notin \mathcal P$, no solution in Class `(T)` satisfies $p \mid Z$ (reducing to $g_\infty, g_\infty^\sigma$ and [Level135.md](Level135.md)).
3. **Class `(S)` (non-CM ghosts $J_{-1/8}, J_{9/8}$) — all-prime on density $3/8$ and natural density $1$ overall:**
   - For **every** prime $p \notin \mathcal P$ with $p \equiv 11, 19, 29, 31, 41, 59 \pmod{60}$ (6 of 16 classes mod 60, natural density $3/8$, **zero exceptions outside $\mathcal P$**), no solution in Class `(S)` satisfies $p \mid Z$ (combining Jaswal Theorem 3(a) on $19, 29, 31, 41 \pmod{60}$ with our mod-$\sqrt 5$ congruence to the CM `27a` curves $E_3^+(-1/8), E_3^+(9/8)$ on $11, 59 \pmod{60}$).
   - Across the remaining two split classes $p \equiv 1, 49 \pmod{60}$ and **all** inert primes $p \equiv 2, 3 \pmod 5$, $p \mid Z$ is excluded in Class `(S)` on a set of primes of **natural density $1$** via Lombardo's open image theorem and wreath-product Chebotarev (with **0/325** split collisions in $[17, 5000]$ and **0/24** inert collisions in $[17, 250]$).
4. **Combined conclusion for $p \mid Z$ ($30 \nmid Z$):** Whenever $30 \nmid Z$, the condition $p \mid Z$ has **no** nontrivial primitive solutions for **every** prime $p \notin \mathcal P$ with $p \equiv 11, 19, 29, 31, 41, 59 \pmod{60}$ (natural density $3/8$), and is excluded on a set of primes of **natural density $1$** across all split and inert primes.

### Theorem B (Full Second Case $p \mid XYZ$ for Ghosts and Cross-Axis CM Exclusions)

1. **Non-CM ghosts `(S)` excluded on natural density $1$ for the entire second case $p \mid XYZ$:** There is a set of primes $p$ of **natural density $1$** (across all split and inert primes) for which no solution of $X^5 + Y^3 = Z^p$ in Class `(S)` satisfies $p \mid XYZ$. Moreover, for $p \mid X$, Class `(S)` is excluded for **every** prime $p \notin \mathcal P$ with $p \equiv 11, 19, 29, 31, 41 \pmod{60}$ (natural density $5/16$, zero exceptions).
2. **Class `(Z)` cross-axis exclusion ($p \mid Y$) on density $7/8$:** For **every** prime $p \notin \mathcal P$ with $p \not\equiv -1 \pmod{15}$ (14 of 16 classes mod 60, natural density $7/8$, zero exceptions), no solution in Class `(Z)` satisfies $p \mid Y$.
3. **Combined second-case dichotomy ($30 \nmid Z$):** On a set of primes $p \notin \mathcal P$ of natural density $7/8$ (all $p \not\equiv -1 \pmod{15}$ outside the density-$0$ ghost collision set, and density $1$ for $p \mid Z$), every nontrivial primitive solution with $30 \nmid Z$ and $p \mid XYZ$ satisfies:
   $$p \nmid Z, \qquad p \mid X \implies 6 \mid X \text{ (Class (Z))}, \qquad p \mid Y \implies 30 \mid Y \text{ (Class (T))}.$$

---

## 1. Setup and Reported Modular Input

Let $K = \mathbb Q(\sqrt 5)$, $\mathcal O_K = \mathbb Z[\varphi]$ ($\varphi = (1+\sqrt 5)/2$), and $\sigma \in \operatorname{Gal}(K/\mathbb Q)$ be the nontrivial automorphism. To a primitive solution $(X, Y, Z)$ of $X^5 + Y^3 = Z^p$ ($p \ge 7$ prime), set $t = -X^5/Y^3$ (so $t - 1 = -Z^p/Y^3$). Pacetti–Villagra Torcomian (`arXiv:2512.17845v1`, §7.1) attach the genus-2 Frey curve over $\mathbb Q$:
$$\mathbf C_{5,3}^+(t) : v^2 = 5u^6 - 12u^5 + 10tu^3 + t^2 \;\cong_{\mathbb Q}\; C_{X,Y} : V^2 = U^6 + 10XU^3 + 12YU + 5X^2,$$
with discriminant $\operatorname{disc}(U^6 + 10XU^3 + 12YU + 5X^2) = 2^{12}\cdot 3^6\cdot 5^5 (X^5 + Y^3)^2 = 2^{12}\cdot 3^6\cdot 5^5 Z^{2p}$. Its Jacobian $J_t = \operatorname{Jac}(C_{X,Y})$ carries real multiplication $\iota : \mathcal O_K \hookrightarrow \operatorname{End}_K(J_t)$ fixed by the Rosati involution and conjugated by $\operatorname{Gal}(K/\mathbb Q)$: $c\,\iota(\alpha)\,c^{-1} = \iota(\sigma(\alpha))$ for $c \in G_{\mathbb Q} \setminus G_K$ (Jaswal, Proposition 2.2). For each prime $\mathfrak p \mid p$ of $\mathcal O_K$, $\bar\rho_{t,\mathfrak p} := J_t[\mathfrak p]$ is a 2-dimensional $\mathcal O_K/\mathfrak p$-representation of $G_K$ with cyclotomic determinant $\chi_p|_{G_K}$.

**Reported inputs from the 2025–2026 literature (zero unproved conjectures):**
1. **Unconditional modularity** (Golfieri Madriaga–Pacetti, `arXiv:2412.08804v2`, Theorem 6.3): the compatible system $\{\rho_{t,\lambda}\}$ over $K = \mathbb Q(\sqrt 5)$ is modular for every $t \in \mathbb Q \setminus \{0, 1\}$.
2. **Level lowering and Magma elimination** (Pacetti–Villagra Torcomian, `arXiv:2512.17845v1`, Theorems 2.1, 7.4, 7.8, and A): $\bar\rho_{t,\mathfrak p}$ is unramified outside $15p$, finite flat at every $\mathfrak p \mid p$, and $J_t$ has multiplicative reduction of toric rank $2$ at primes above $\ell \mid Z$ ($\ell \nmid 15$). If $\bar\rho_{t,\mathfrak p}$ is irreducible and $p \notin \mathcal P$, then $\bar\rho_{t,\mathfrak p} \simeq \bar\rho_{g, \mathfrak P}$ for a parallel-weight-2 Hilbert newform $g$ of trivial character and level $3^{\varepsilon_3}(\sqrt 5)^{\varepsilon_5}$ ($\varepsilon_3, \varepsilon_5 \in \{2, 3\}$), which is either:
   - a newform with complex multiplication by $\mathbb Q(\zeta_5)$ or $K(\sqrt{-3})$ (at level $\ne 3^3(\sqrt 5)^3$), or
   - one of the two non-CM ghost-solution newforms at level $3^3(\sqrt 5)^3$, corresponding to the two $\mathbb Q$-defined genus-2 curves
     $$C_{1,2}\ (s = -1/8): V^2 = U^6 + 10U^3 + 24U + 5, \qquad C_{-3,6}\ (s = 9/8): V^2 = U^6 - 30U^3 + 72U + 45.$$
3. **Unconditional irreducibility away from $30 \mid Z$ and exact four-class classification** (Jaswal, `doi:10.5281/zenodo.23149237`, Propositions 6.4, 6.6; Lemmas 6.7, 6.11, 6.12, 6.19; Theorems 2(b), 3(a), 6.20, 6.23): for every prime $p \notin \mathcal P$, every nontrivial primitive solution falls into **one of four disjoint classes**:
   - **Class `(E)` (reducible):** $30 \mid Z$ (indeed $3 \mid Z \iff 5 \mid Z \iff 30 \mid Z$) and $\bar\rho_{t,\mathfrak p}^{\mathrm{ss}} \simeq \theta_{15} \oplus \theta_{15}\bar\chi_p$. Excluded by our hypothesis $30 \nmid Z$.
   - **Class `(T)` (CM by $K(\sqrt{-3})$):** Proposition 6.6(b) gives $5 \mid Y$, $3 \nmid XZ$, $2 \nmid Z$, and $g$ of level $3^i(\sqrt 5)^2$ ($i \in \{2, 3\}$) with $a_{(2)}(g) \in \{\pm 1, \pm 2, \pm 4, (\pm 1 \pm 3\sqrt 5)/2\}$. As in the proof of Theorem 6.20, $2 \mid X$ gives $a_{(2)}(J_t) = 0$ and $p \mid N_{K/\mathbb Q}(a_{(2)}(g)) \in \{1, 4, 16, -11\}$ (impossible for $p \notin \mathcal P$), so $2 \mid Y$ and $a_{(2)}(J_t) = -1$, forcing $a_{(2)}(g) = -1$ (since $p \nmid 1, 4, 9, 25, 11$). By Lemma 6.19, $g \in \{g_\infty, g_\infty^\sigma\}$ (attached to $J_\infty = \operatorname{Jac}(V^2 = U^6 + 10U^3 + 5)$). By Theorem 6.20, $3 \nmid XYZ$ is impossible, so $3 \mid Y$, hence **$30 \mid Y$**.
   - **Class `(Z)` (CM by $\mathbb Q(\zeta_5)$):** Proposition 6.6(a) gives $6 \mid X$, $\gcd(Z, 30) = 1$, $5 \nmid Y$, and $\varepsilon_3 = 2$. By Lemma 6.11, all 20 CM newforms of level dividing $3^2(\sqrt 5)^3$ with CM by $\mathbb Q(\zeta_5)$ have coefficient field $K$ and arise from $\{J_{0,c}, J_{0,c}^{(-3)} : c \in \{1, 3, 9, 27, 81\}\}$ ($C_{0,c}: V^2 = U^6 + 12cU$). Aligning $\mathfrak P = \mathfrak p$ (replacing $G$ by $G^\sigma$ if needed), Lemma 6.12(a)–(b) (matching $\operatorname{tr}(\tau_3) = T$ using $3 \mid X$) leaves only $\{G_{J_{0,1}}, G_{J_{0,3}}^\sigma, G_{J_{0,9}}^\sigma\}$ at level $3^2(\sqrt 5)^3$ and $G_{J_{0,27}}$ at level $3^2(\sqrt 5)^2$, and Theorem 2(b) eliminates $G_{J_{0,3}}^\sigma, G_{J_{0,9}}^\sigma$ for all $p \ge 17$. Thus **$J_t[\mathfrak p] \simeq J_{0,c}[\mathfrak p]$ (or $J_{0,c}[\mathfrak p']$) for $c \in \{1, 27\}$**.
   - **Class `(S)` (non-CM ghosts):** $6 \mid Y$, $5 \nmid XYZ$, $t \bmod 25 \in \{3, 8, 13, 23\}$, $X \not\equiv \pm 4 \pmod 9$, and **$J_t[\mathfrak p] \simeq J_s[\mathfrak p]$** (in fact direct orientation by Theorem 2(a)) for $s \in \{-1/8, 9/8\}$. Theorem 3(a) already excludes Class `(S)` for all $p \equiv 19, 29, 31, 41 \pmod{60}$.

---

## 2. Nodal Toric Reduction at $p \mid Z$ and Split-RM Exact Trace Pinning

Let $p \notin \mathcal P$ (so $p \ge 17$, $p \nmid 30$) and suppose $p \mid Z$, so $p \nmid XY$ and $X^5 + Y^3 \equiv 0 \pmod p$. Set $h := -X^2/Y \in \mathbb F_p^\times$. Then $h^3 = -X^6/Y^3 = X$ and $h^5 = -X^{10}/Y^5 = -Y$ in $\mathbb F_p^\times$. Rescaling $(U, V) \mapsto (hU, h^3V)$ converts $C_{X,Y} \bmod p$ into the fixed nodal curve (`Beal.ThreeFivePSecondCase.nodal_factorization_and_branch_norm` in [ThreeFivePSecondCase.lean](../lean/ThreeFivePSecondCase.lean)):
$$\tilde V^2 = \tilde U^6 + 10\tilde U^3 - 12\tilde U + 5 = (\tilde U^2 + \tilde U - 1)^2(\tilde U^2 - 2\tilde U + 5).$$
The two nodes are the roots $u, u' = -1 - u$ of $\tilde U^2 + \tilde U - 1 = 0$, and at each node $u$ the two tangent branches have slopes $\pm(u - u')\sqrt{u^2 - 2u + 5} = \pm(u - u')\sqrt{3(2 - u)}$. The product of the two branch squareclasses is
$$3(2 - u) \cdot 3(2 - u') = 45 = 3^2 \cdot 5.$$

**Lemma 2.1 (Split-RM Exact Trace Pinning and Forced Inert Toric Sign).** Let $p \ge 17$, $p \nmid 30$, and suppose $p \mid Z$ with $J_t[\mathfrak p] \simeq J_*[\mathfrak p]$ (or $J_*[\mathfrak p']$) as $G_K$-modules for a $\mathbb Q$-defined comparison Jacobian $J_* \in \{J_{0,1}, J_{0,27}, J_\infty, J_{-1/8}, J_{9/8}\}$ (which has good reduction at $p$ and $\mathcal O_K$-RM conjugated by $\tau \in G_{\mathbb Q} \setminus G_K$).
1. **If $p$ splits in $K$ ($p \equiv 1, 4 \pmod 5$, $p\mathcal O_K = \mathfrak p_1 \mathfrak p_2$):** There exists $\varepsilon \in \{+1, -1\}$ such that
   $$a_{\mathfrak q_1}(J_*) = \varepsilon \in \{+1, -1\} \subset \mathbb Z.$$
2. **If $p$ is inert in $K$ ($p \equiv 2, 3 \pmod 5$, $\mathfrak p = (p)$):** The Frobenius trace $a_{(p)}(J_*) \in \mathbb Z$ over $\mathbb F_{p^2}$ satisfies
   $$a_{(p)}(J_*) \equiv -1 \pmod p, \qquad \text{hence } a_{(p)}(J_*) \in \{-1,\ p - 1,\ -p - 1,\ 2p - 1\}.$$

*Proof.*
**(1) Split case.** Since $p \equiv 1, 4 \pmod 5$, $\sqrt 5 \in \mathbb F_p$, so both nodes $u, u'$ are $\mathbb F_p$-rational and $45 = 3^2 \cdot 5 \in \mathbb F_p^{\times 2}$. Thus $\left(\frac{3(2-u)}{p}\right) = \left(\frac{3(2-u')}{p}\right) =: \varepsilon \in \{+1, -1\}$, so $\operatorname{Frob}_p$ acts on the 2-dimensional character lattice $X^*(T) \otimes \mathbb F_p$ of the toric special fiber of $J_t$ as the scalar $\varepsilon I_2$. By rigid toric uniformization, both $J_t[\mathfrak p_1]$ and $J_t[\mathfrak p_2]$ over $K_{\mathfrak q_1} = \mathbb Q_p$ have a unique $I_p$-trivial 1-dimensional quotient, on which $\operatorname{Frob}_p$ acts by $\varepsilon$.

Now let $\psi : J_t[\mathfrak p_1] \xrightarrow{\sim} J_*[\mathfrak p_j]$ ($j \in \{1, 2\}$) be the given $G_K$-isomorphism, and choose $\tau \in G_{\mathbb Q} \setminus G_K$. Since $J_t$ and $J_*$ are defined over $\mathbb Q$ and $\tau$ conjugates the $\mathcal O_K$-action by $\sigma$ (Jaswal Proposition 2.2(c)), $\psi^\tau(x) := \tau \cdot \psi(\tau^{-1} \cdot x)$ defines a $G_K$-isomorphism $\psi^\tau : J_t[\mathfrak p_2] \xrightarrow{\sim} J_*[\mathfrak p_{3-j}]$: for every $g \in G_K$,
$$\psi^\tau(g \cdot x) = \tau\,\psi\big((\tau^{-1} g \tau)(\tau^{-1} x)\big) = \tau(\tau^{-1} g \tau)\psi(\tau^{-1} x) = g \cdot \psi^\tau(x).$$
Restricting **both** $\psi$ and $\psi^\tau$ to the **same** spatial decomposition group $G_{K_{\mathfrak q_1}} = G_{\mathbb Q_p}$ yields $J_t[p] = J_t[\mathfrak p_1] \oplus J_t[\mathfrak p_2] \simeq J_*[\mathfrak p_1] \oplus J_*[\mathfrak p_2] = J_*[p]$ as $G_{\mathbb Q_p}$-modules, matching each RM factor with a toric factor of eigenvalue $\varepsilon$. Since $e(K_{\mathfrak q_1}/\mathbb Q_p) = 1 < p - 1$, Raynaud's uniqueness theorem (`Bull. SMF` 102, 1974, Corollary 3.3.6) implies that $J_*$ is ordinary at $p$, and its crystalline Frobenius eigenvalues $\iota_1(\alpha), \iota_2(\alpha) \in \mathbb Z_p$ (where $\alpha = a_{\mathfrak q_1}(J_*) \in \mathcal O_K$) satisfy $\iota_1(\alpha) \equiv \varepsilon \pmod p$ and $\iota_2(\alpha) \equiv \varepsilon \pmod p$. Hence
$$\alpha - \varepsilon \in \mathfrak p_1 \cap \mathfrak p_2 = p\mathcal O_K.$$
By the Weil bound, $|\alpha^\rho - \varepsilon| \le 2\sqrt p + 1 < p$ for both real embeddings $\rho : K \hookrightarrow \mathbb R$ (since $p \ge 17 > 7$), forcing $\alpha = \varepsilon \in \{+1, -1\}$ identically.

**(2) Inert case.** Over $K_{(p)} \cong \mathbb Q_{p^2}$, the two roots $u, u' \in \mathbb F_{p^2}$ of $\tilde U^2 + \tilde U - 1 = 0$ are $\operatorname{Gal}(\mathbb F_{p^2}/\mathbb F_p)$-conjugates, and $N_{\mathbb F_{p^2}/\mathbb F_p}(3(2 - u)) = 45$ is a **nonsquare** in $\mathbb F_p^\times$ (as $p \equiv 2, 3 \pmod 5$). Therefore $3(2 - u)$ is a nonsquare in $\mathbb F_{p^2}^\times$, so **both** nodes are nonsplit over $\mathbb F_{p^2}$, and $\operatorname{Frob}_{(p)}$ acts as $-I_2$ on the 2-dimensional étale quotient of $J_t[p]$. Because $J_*$ is defined over $\mathbb Q$ with $\sigma$-conjugated RM, its Frobenius polynomial over $\mathbb F_p$ has the form $T^4 + c_2 T^2 + p^2$ (since $\operatorname{Frob}_p$ anticommutes with $\iota(\sqrt 5)$, its trace is $0$), so $\operatorname{Frob}_{(p)} = \operatorname{Frob}_p^2$ has characteristic polynomial $(T^2 - a_{(p)}(J_*)T + p^2)^2$ with $a_{(p)}(J_*) = -c_2 \in \mathbb Z$ and $|a_{(p)}(J_*)| \le 2p$. Again $e(\mathbb Q_{p^2}/\mathbb Q_p) = 1 < p - 1$, so matching the étale quotient by Raynaud forces $J_*$ to be ordinary at $(p)$ with unit root $-1 \pmod p$, hence $a_{(p)}(J_*) \equiv -1 \pmod p$. Combining with $|a_{(p)}(J_*)| \le 2p$ leaves only $\{-1, p-1, -p-1, 2p-1\}$. $\square$

---

## 3. Proof of Theorem A

Let $p \notin \mathcal P$ and $30 \nmid Z$ with $p \mid Z$. Class `(E)` is impossible since $30 \nmid Z$, leaving Classes `(T)`, `(Z)`, and `(S)`.

### 3.1. Class `(T)` ($30 \mid Y$, $g_\infty$ or $g_\infty^\sigma$)
By Section 1, Class `(T)` forces $30 \mid Y$ and $\bar\rho_{t,\mathfrak p} \simeq \bar\rho_{g_\infty, \mathfrak p}$ or $\bar\rho_{g_\infty^\sigma, \mathfrak p}$, which is excluded for every prime $p \ge 11$ when $p \mid Z$ by [Level135.md](Level135.md#the-exponent-cannot-divide-the-right-hand-base).

### 3.2. Class `(Z)` ($6 \mid X$, $J_{0,1}$ and $J_{0,27}$) — All-Prime Exclusion
By Section 1, $J_t[\mathfrak p] \simeq J_{0,c}[\mathfrak p]$ (or $J_{0,c}[\mathfrak p']$) for $c \in \{1, 27\}$, where $C_{0,c} : V^2 = U^6 + 12cU$.
- **Case $p \equiv 2, 3, 4 \pmod 5$:** Every prime $\mathfrak p \mid p$ of $K$ is inert in $\mathbb Q(\zeta_5)/K$, so $J_{0,c}$ is supersingular at $\mathfrak p$ ($p$-rank $0$, connected-connected $p$-torsion; verified in Section 4.2 below). By Raynaud's uniqueness theorem ($e = 1 < p - 1$), $J_{0,c}[p]$ admits no rank-$p$ étale quotient over $\mathcal O_{K_{\mathfrak p}}$, contradicting the toric reduction of $J_t$ at $\mathfrak p$.
- **Case $p \equiv 1 \pmod 5$:** By Lemma 2.1(1), $a_{\mathfrak q_1}(J_{0,c}) = \varepsilon \in \{+1, -1\}$. However, on $C_{0,c} : V^2 = U^6 + 12cU$, the two points at infinity $\infty_+, \infty_-$ are $\mathbb Q$-rational (leading coefficient $1 = 1^2$). From the exact identity $(V - U^3)(V + U^3) = 12cU$ (`Beal.ThreeFivePSecondCase.order_five_divisor_identity`), we read off
  $$\operatorname{div}(U) = 2(0, 0) - \infty_+ - \infty_-, \qquad \operatorname{div}(V - U^3) = (0, 0) + 2\infty_+ - 3\infty_-,$$
  giving $\operatorname{div}((V - U^3)^2 / U) = 5(\infty_+ - \infty_-)$. Since $C_{0,c}$ has genus $2$, it admits no degree-$1$ map to $\mathbb P^1$, so $P := [\infty_+ - \infty_-] \in J_{0,c}(\mathbb Q)$ has **exact order $5$**. Moreover, the CM automorphism $\alpha(U, V) = (\zeta_5 U, \zeta_5^3 V)$ fixes both $\infty_+$ and $\infty_-$ because $(\zeta_5^3 V)/(\zeta_5 U)^3 = V/U^3$. Hence $P \in J_{0,c}[1 - \zeta_5](\mathbb Q)$ generates the 1-dimensional $\mathbb F_5$-space $J_{0,c}[1 - \zeta_5] = J_{0,c}[\sqrt 5]$. Consequently, $\operatorname{Frob}_{\mathfrak q_1} = \operatorname{Frob}_p$ acts with eigenvalues $1$ and $p$ on $J_{0,c}[\sqrt 5]$, forcing
  $$a_{\mathfrak q_1}(J_{0,c}) \equiv 1 + p \equiv 2 \pmod{\sqrt 5}.$$
  Since $2 \not\equiv \pm 1 \pmod 5$ (`Beal.ThreeFivePSecondCase.order_five_trace_ne_pm_one`), this contradicts $a_{\mathfrak q_1}(J_{0,c}) = \pm 1$ for **every** prime $p \equiv 1 \pmod 5$.

Thus Class `(Z)` has **no** solutions with $p \mid Z$ for **any** prime $p \notin \mathcal P$.

### 3.3. Class `(S)` ($J_{-1/8}, J_{9/8}$) — All-Prime on $p \equiv 11, 19, 29, 31, 41, 59 \pmod{60}$
For $p \equiv 19, 29, 31, 41 \pmod{60}$, Class `(S)` is already excluded unconditionally by Jaswal Theorem 3(a). Now let **$p \equiv 11, 59 \pmod{60}$** ($p \equiv 2 \pmod 3$ and $p$ split in $K$) and suppose $p \mid Z$ in Class `(S)`. By Lemma 2.1(1), $a_{\mathfrak q_1}(J_s) = \pm 1$ for $s \in \{-1/8, 9/8\}$.

On the other hand, by Jaswal Lemma 5.17 (and Pacetti–Villagra Torcomian `arXiv:2512.17845v1`, Lemma 7.2), there exists a character $\chi_0 : G_{\mathbb Q} \to \mathbb F_5^\times$ (independent of $t$) such that for every $t_0 \in \mathbb Q \setminus \{0, 1\}$,
$$J_{t_0}[\sqrt 5] \simeq E_3^+(t_0)[5] \otimes \chi_0 \qquad \text{as } \mathbb F_5[G_{\mathbb Q}]\text{-modules},$$
where $E_3^+(t) : y^2 + 3xy + ty = x^3$ has $c_4(t) = 81 - 72t$, $c_6(t) = -729 + 972t - 216t^2$, and $\Delta(t) = 27t^3(1 - t)$. Evaluating at the two ghost parameters (`Beal.ThreeFivePSecondCase.ghost_mod5_cm_j_invariants`, matching Jaswal Lemma 5.19) gives:
- $E_3^+(-1/8)$: $c_4 = 90$, $c_6 = -6831/8$, $\Delta = -243/4096$, **$j = -12288000 = j(\texttt{27a2})$** (minimal model `[0, 0, 1, -30, 63]`);
- $E_3^+(9/8)$: $c_4 = 0$, $c_6 = 729/8$, $\Delta = -19683/4096$, **$j = 0 = j(\texttt{27a1})$** (minimal model `[0, 0, 1, 0, -7]`).

Both curves lie in Cremona isogeny class `27a` (CM by $\mathbb Q(\sqrt{-3})$). Since $p \equiv 2 \pmod 3$, $a_p(E_3^+(s)) = 0$. Because $p$ splits in $K$, $\operatorname{Frob}_{\mathfrak q_1} = \operatorname{Frob}_p \in G_K$ commutes with $\iota(\sqrt 5)$, so **independently of $\chi_0$**,
$$a_{\mathfrak q_1}(J_s) \equiv \operatorname{tr}(\operatorname{Frob}_p \mid J_s[\sqrt 5]) = \chi_0(\operatorname{Frob}_p) \cdot a_p(E_3^+(s)) = 0 \pmod{\sqrt 5},$$
contradicting $a_{\mathfrak q_1}(J_s) = \pm 1$. Hence $p \mid Z$ is impossible in Class `(S)` for **every** prime $p \notin \mathcal P$ with $p \equiv 11, 19, 29, 31, 41, 59 \pmod{60}$ (natural density $3/8$, zero exceptions).

### 3.4. Class `(S)` ($J_{-1/8}, J_{9/8}$) — Endomorphism Certification and Wreath-Product Chebotarev Density 1

**Lemma 3.1 (Geometric Endomorphism Algebra and Open Image of $J_{-1/8}$ and $J_{9/8}$).** For each $s \in \{-1/8, 9/8\}$,
$$\operatorname{End}_{\overline{\mathbb Q}}(J_s) \otimes \mathbb Q = \operatorname{End}_K(J_s) \otimes \mathbb Q = K = \mathbb Q(\sqrt 5)$$
(Type I, absolutely simple, non-CM, non-QM, with no nontrivial inner twists over $K$). Consequently, there exists a bound $B_s \ge 7$ such that for every finite set $S = \{\ell_1, \dots, \ell_r\}$ of distinct primes $\ell_i > B_s$ splitting in $K$,
$$\operatorname{Gal}\big(K(J_s[\ell_1 \cdots \ell_r]) / K\big) \cong \prod_{i=1}^r \Delta_{\ell_i}, \qquad \Delta_\ell := \{(g_1, g_2) \in \mathrm{GL}_2(\mathbb F_\ell)^2 : \det g_1 = \det g_2\}.$$

*Proof.* Set $D := \operatorname{End}_{\overline{\mathbb Q}}(J_s) \otimes \mathbb Q \supseteq K$. Direct point counts (`verify_three_five_p_second_case.py`) give the split-prime Frobenius traces $\alpha_p = a_{\mathfrak q_1}(J_s) \in \mathcal O_K$ and discriminants $\Delta_p = \alpha_p^2 - 4p \in \mathcal O_K$ (`Beal.ThreeFivePSecondCase.ghost_endomorphism_discriminants`):

| Surface $J_s$ | Prime $p$ | $\alpha_p = a_{\mathfrak q_1}(J_s)$ | $N_{K/\mathbb Q}(\alpha_p)$ | $2\Delta_p = 2(\alpha_p^2 - 4p)$ | $N_{K/\mathbb Q}(\Delta_p)$ | $\operatorname{sqfree}(N_{K/\mathbb Q}(\Delta_p))$ |
| :--- | ---: | :--- | ---: | :--- | ---: | ---: |
| $J_{-1/8}$ ($C_{1,2}$) | $19$ | $2 + \sqrt 5$ | $-1$ | $-134 + 8\sqrt 5$ | $4409$ | $4409$ (prime) |
| $J_{-1/8}$ ($C_{1,2}$) | $31$ | $1 + \sqrt 5$ | $-4$ | $-236 + 4\sqrt 5$ | $13904 = 4^2 \cdot 869$ | $869$ ($4409 \nmid 869$) |
| $J_{9/8}$ ($C_{-3,6}$) | $19$ | $-3 + \sqrt 5$ | $4$ | $-124 - 12\sqrt 5$ | $3664 = 4^2 \cdot 229$ | $229$ (prime) |
| $J_{9/8}$ ($C_{-3,6}$) | $61$ | $(-7 + \sqrt 5)/2$ | $11$ | $-461 - 7\sqrt 5$ | $53069$ | $53069$ ($229 \nmid 53069$) |

By Albert's classification for an abelian surface containing $K$, if $D \supsetneq K$ then either:
1. **$D$ is a quartic CM field $M \supset K$:** For every ordinary split prime $p$ ($p \nmid N(\alpha_p)$), the Frobenius field $K(\sqrt{\Delta_p})$ must equal $M$, forcing $\Delta_{p_1}/\Delta_{p_2} \in K^{\times 2}$, hence $N_{K/\mathbb Q}(\Delta_{p_1}) N_{K/\mathbb Q}(\Delta_{p_2}) \in \mathbb Q^{\times 2}$. Both pairs above have distinct squarefree norm parts ($4409 \ne 869$ with $4409$ prime, and $229 \ne 53069$ with $229$ prime), contradiction.
2. **$D$ contains a quaternion algebra $B$ (QM, $M_2(\mathbb Q)$, or $M_2(F)$):** Let $L/\mathbb Q$ be a finite Galois extension of exponent $m$ over which all endomorphisms of $J_s$ are defined. Then $V_\ell(J_s)|_{G_L} \cong W \oplus W$, so at $p = 19$ the Frobenius roots $\{\lambda_1, \bar\lambda_1\}$ of $T^2 - \alpha_{19} T + 19$ and $\{\lambda_2, \bar\lambda_2\}$ of $T^2 - \sigma(\alpha_{19}) T + 19$ satisfy $\lambda_1^m = \lambda_2^m$ (or $\bar\lambda_2^m$), so $\lambda_1^m \in K(\sqrt{\Delta_{19}}) \cap K(\sqrt{\sigma(\Delta_{19})})$. Since $N_{K/\mathbb Q}(\Delta_{19})$ is not a square in $\mathbb Q$ (squarefree parts $4409$ and $229$), the two quadratic extensions of $K$ are disjoint, forcing $\lambda_1^m \in K \subset \mathbb R$. Hence $\lambda_1^m = \bar\lambda_1^m$, so $\lambda_1/\bar\lambda_1$ is a root of unity, making $\alpha_{19}^2/19 = \lambda_1/\bar\lambda_1 + \bar\lambda_1/\lambda_1 + 2$ an algebraic integer and forcing $19 \mid N_{K/\mathbb Q}(\alpha_{19}) \in \{-1, 4\}$, contradiction.

Thus $D = K$, and since $\mathcal O_K \hookrightarrow \operatorname{End}_K(J_s)$, all geometric endomorphisms are defined over $K$ (which also excludes inner twists over $K$, independently confirmed by $\alpha_{19}^2 \notin \mathbb Z$). By **Lombardo (2016, *J. Algebra* 460, Theorem 1.4)** (extending Ribet 1975/1985 and Momose 1981), there exists $B_s \ge 7$ such that for every split prime $\ell > B_s$, $\bar\rho_{J_s, \ell}(G_K) = \Delta_\ell$. Because the derived subgroup $[\Delta_\ell, \Delta_\ell] = \mathrm{SL}_2(\mathbb F_\ell)^2$ has simple composition factors solely $\mathrm{PSL}_2(\mathbb F_\ell)$ (distinct across distinct $\ell_i > 5$) and the abelianization $\Delta_\ell^{\mathrm{ab}} \cong \mathbb F_\ell^\times$ is cut out by $K(\zeta_\ell)$ (linearly disjoint across distinct $\ell_i > 5$), the fields $K(J_s[\ell_1]), \dots, K(J_s[\ell_r])$ are linearly disjoint over $K$, yielding $\operatorname{Gal}(L_S / K) \cong \prod_{i=1}^r \Delta_{\ell_i}$. $\square$

**Density-1 exclusion of $p \mid Z$ in Class `(S)`:** Fix $s \in \{-1/8, 9/8\}$ and let $S = \{\ell_1, \dots, \ell_r\}$ be distinct split primes $\ell_i > B_s$. Since $J_s$ is defined over $\mathbb Q$, $L_S := K(J_s[\ell_1 \cdots \ell_r])$ is Galois over $\mathbb Q$ with $G_S := \operatorname{Gal}(L_S / \mathbb Q) = H_S \cup H_S \tau_0$, where $H_S = \operatorname{Gal}(L_S / K) \cong \prod_{i=1}^r \Delta_{\ell_i}$ and $\tau_0|_K = \sigma$.
- **Split coset ($H_S$):** For each $\ell \in S$, every determinant-trace fiber $\{X \in \mathrm{GL}_2(\mathbb F_\ell) : \det X = d,\ \operatorname{tr} X = t\}$ has size $\le \ell^2 + \ell$, a fraction at most $\frac{\ell^2 + \ell}{\ell(\ell^2 - 1)} = \frac{1}{\ell - 1}$ of $\det^{-1}(d)$. By Lemma 2.1(1), $p \mid Z$ forces $a_{\mathfrak q_1}(J_s) = \pm 1$, i.e., $\operatorname{tr}(g_1) = \operatorname{tr}(g_2) = +1$ or $\operatorname{tr}(g_1) = \operatorname{tr}(g_2) = -1$ in $\Delta_\ell$, which holds on a fraction at most $2/(\ell - 1)^2$ (`Beal.ThreeFivePSecondCase.wreath_chebotarev_density_bounds`). Across $H_S$, the split forbidden fraction is at most $\prod_{i=1}^r \frac{2}{(\ell_i - 1)^2}$.
- **Inert coset ($H_S \tau_0$):** Every $\gamma \in H_S \tau_0$ writes uniquely as $\gamma = h \tau_0$ with $h = (h^{(1)}, \dots, h^{(r)}) \in \prod_{i=1}^r \Delta_{\ell_i}$. For each $\ell = \ell_i \in S$, choose an $\mathbb F_\ell$-basis of $J_s[\mathfrak l_1]$ and transfer it via $\tau_{0,i}$ to $J_s[\mathfrak l_2]$, so $\tau_{0,i}$ maps $J_s[\mathfrak l_1] \xrightarrow{I} J_s[\mathfrak l_2] \xrightarrow{A_0} J_s[\mathfrak l_1]$. Then for $h^{(i)} = (g_1, g_2) \in \Delta_\ell$ of common determinant $d$,
  $$\gamma_i^2|_{J_s[\mathfrak l_1]} = g_1 A_0 g_2, \qquad D := \det(g_1 A_0 g_2) = d^2 \det A_0 \equiv p^2 \pmod \ell.$$
  By Lemma 2.1(2), $p \mid Z$ forces $a_{(p)}(J_s) \in \{-1, p-1, -p-1, 2p-1\}$, hence
  $$(\operatorname{tr}(g_1 A_0 g_2) + 1)^2 \equiv k^2 D \pmod \ell \qquad \text{for some } k \in \{0, 1, 2\}.$$
  Holding $g_1$ fixed, as $g_2$ varies uniformly over $\det^{-1}(d)$, $X = g_1 A_0 g_2$ varies uniformly over $\det^{-1}(D)$. There are at most $1 + 2\cdot 2 = 5$ solutions $t = \operatorname{tr}(X) \in \mathbb F_\ell$ to $(t + 1)^2 \equiv k^2 D$ ($k \in \{0, 1, 2\}$), so the forbidden fraction in $\Delta_\ell$ is at most $\frac{5(\ell^2 + \ell)}{\ell(\ell^2 - 1)} = \frac{5}{\ell - 1} \le \frac{5}{6}$ (`Beal.ThreeFivePSecondCase.wreath_chebotarev_density_bounds`). Across $H_S \tau_0$, the inert forbidden fraction is at most $\prod_{i=1}^r \frac{5}{\ell_i - 1}$.

By Chebotarev's Density Theorem on $L_S / \mathbb Q$, the upper natural density of primes $p \notin \mathcal P$ admitting a Class `(S)` solution with $p \mid Z$ is at most
$$\frac{1}{2}\prod_{i=1}^r \frac{2}{(\ell_i - 1)^2} + \frac{1}{2}\prod_{i=1}^r \frac{5}{\ell_i - 1} \le \prod_{i=1}^r \frac{5}{\ell_i - 1} \xrightarrow{r \to \infty} 0.$$
Taking the union over $s \in \{-1/8, 9/8\}$ completes the proof of Theorem A. $\square$

---

## 4. Proof of Theorem B

### 4.1. Density-1 Exclusion of Ghosts `(S)` Across the Entire Second Case $p \mid XYZ$

Part $p \mid Z$ is Theorem A(3). Suppose now $p \mid X$ or $p \mid Y$ ($p \notin \mathcal P$) in Class `(S)`. Then $p \nmid Z$, so $J_t$ has good reduction at $p$:
- If $p \mid X$: $C_{X,Y} \bmod p$ is $C_{0, Y} : V^2 = U^6 + 12 Y U$ (one of the at most $5$ quintic twists of $J_0$ over $\mathbb F_p$, CM by $\mathbb Q(\zeta_5)$).
- If $p \mid Y$: $C_{X,Y} \bmod p$ is $C_{\infty, X} : V^2 = U^6 + 10 X U^3 + 5 X^2$ (one of the at most $3$ cubic twists of $J_\infty$ over $\mathbb F_p$, CM by $K(\sqrt{-3})$).

**All-prime exclusion of $p \mid X$ in Class `(S)` for $p \equiv 11, 19, 29, 31, 41 \pmod{60}$:** Jaswal Theorem 3(a) excludes $19, 29, 31, 41 \pmod{60}$. For $p \equiv 11 \pmod{60}$ ($p \equiv 1 \pmod 5$, $p \equiv 2 \pmod 3$), $\tau$-conjugation gives $J_{0,Y}[p] \simeq J_s[p]$ over $G_{\mathbb Q_p}$, so Raynaud ($e = 1 < p - 1$) and the Weil bound $|a_{\mathfrak q_1}(J_s)^\rho - a_{\mathfrak q_1}(J_{0,Y})^{\rho'}| \le 4\sqrt p < p$ ($p \ge 17$) force exact equality $a_{\mathfrak q_1}(J_s) = a_{\mathfrak q_1}(J_{0,Y})$ (up to $\sigma$-conjugation). However, $a_{\mathfrak q_1}(J_s) \equiv 0 \pmod{\sqrt 5}$ (Section 3.3), while $C_{0,Y}$ has the $\mathbb F_p$-rational order-5 point $[\infty_+ - \infty_-] \in J_{0,Y}(\mathbb F_p)[1 - \zeta_5]$ for every $Y \in \mathbb F_p^\times$, forcing $a_{\mathfrak q_1}(J_{0,Y}) \equiv 1 + p \equiv 2 \pmod{\sqrt 5}$ (invariant under $\sigma$), contradiction.

**Density-1 exclusion of $p \mid X$ and $p \mid Y$ in Class `(S)`:** Fix $s \in \{-1/8, 9/8\}$ and let $S = \{\ell_1, \dots, \ell_r\}$ be distinct split primes $\ell_i > \max(B_s, 29)$. Set $L_S = K(J_s[\ell_1 \cdots \ell_r])$, and let $M_S := K(J_0[\ell_1 \cdots \ell_r], \zeta_5)$ (for $p \mid X$) or $M_S := K(J_\infty[\ell_1 \cdots \ell_r], \zeta_3)$ (for $p \mid Y$). Since $J_0$ and $J_\infty$ have CM, $M_S / \mathbb Q$ is **solvable** (abelian over $\mathbb Q(\zeta_5)$ or $K(\sqrt{-3})$). By Lemma 3.1, $\operatorname{Gal}(L_S / K) \cong \prod_{i=1}^r \Delta_{\ell_i}$ has derived subgroup $\prod_{i=1}^r \mathrm{SL}_2(\mathbb F_{\ell_i})^2$ (perfect, with nonabelian simple quotients $\mathrm{PSL}_2(\mathbb F_{\ell_i})$). Therefore
$$H_S^0 := \operatorname{Gal}(L_S M_S / M_S L_S^{\mathrm{ab}}) \cong \prod_{i=1}^r \mathrm{SL}_2(\mathbb F_{\ell_i})^2$$
is a normal subgroup of $\operatorname{Gal}(L_S M_S / \mathbb Q)$ acting trivially on $M_S$ and on all $\zeta_{\ell_i}$. Partition $\operatorname{Gal}(L_S M_S / \mathbb Q)$ into cosets $H_S^0 \gamma_0$:
- **On every split coset ($H_S^0 \gamma_0$, $\gamma_0|_K = \mathrm{id}$):** $\gamma_0$ fixes both the common determinant $d_i \in \mathbb F_{\ell_i}^\times$ and the at most $10$ (for $p \mid X$, $5$ quintic twists $\times 2$ orientations) or $6$ (for $p \mid Y$, $3$ cubic twists $\times 2$ orientations) possible CM trace pairs in $\mathbb F_{\ell_i}^2$. As $(u_i, v_i)$ ranges over $\mathrm{SL}_2(\mathbb F_{\ell_i})^2$, the Frobenius matrices on $J_s[\mathfrak l_{i,1}] \oplus J_s[\mathfrak l_{i,2}]$ range independently and uniformly over $\det^{-1}(d_i)^2$, giving forbidden fraction at most $\frac{10}{(\ell_i - 1)^2}$ per $\ell_i$.
- **On every inert coset ($H_S^0 \gamma_0$, $\gamma_0|_K = \sigma$):** $\gamma_0$ fixes $D_i = \det(\gamma_{0,i}^2) \in \mathbb F_{\ell_i}^\times$ and the at most $3$ possible CM values $t_0 \in \mathbb F_{\ell_i}$ of $a_{(p)}(J_{\infty, X})$ (and for $p \mid X$, simply $a_{(p)}(J_{0, Y}) = 0$). Writing $(h_i \gamma_{0,i})^2|_{J_s[\mathfrak l_{i,1}]} = u_i A_{0,i} v_i$ with $(u_i, v_i) \in \mathrm{SL}_2(\mathbb F_{\ell_i})^2$, holding $u_i$ fixed makes $X = u_i A_{0,i} v_i$ range uniformly over $\det^{-1}(D_i)$. Because $|a_{(p)}(J_s) - a_{(p)}(J_t)| \le 4p$ forces $a_{(p)}(J_s) - a_{(p)}(J_t) = kp$ ($|k| \le 4$), we get $(\operatorname{tr}(X) - t_0)^2 \equiv k^2 D_i \pmod{\ell_i}$, at most $9$ traces per $t_0$ (at most $27$ for $p \mid Y$, and $5$ for $p \mid X$ since $|a_{(p)}(J_s)| \le 2p$). Hence the forbidden fraction in every inert coset is at most $\prod_{i=1}^r \frac{27}{\ell_i - 1}$ (`Beal.ThreeFivePSecondCase.wreath_chebotarev_density_bounds`).

Since $\ell_i \ge 29$ gives $27/(\ell_i - 1) \le 27/28 < 1$, letting $r \to \infty$ proves upper natural density $0$ by Chebotarev.

### 4.2. All-Prime Exclusion of $p \mid Y$ in Class `(Z)` for $p \not\equiv -1 \pmod{15}$

Suppose $p \notin \mathcal P$ and $p \mid Y$ in Class `(Z)` ($J_t[\mathfrak p] \simeq J_{0,c}[\mathfrak p]$ for $c \in \{1, 27\}$). Then $p \nmid XZ$, so $J_t$ has good reduction at $p$ isomorphic over $\mathbb F_p$ to $J_{\infty, X} = \operatorname{Jac}(V^2 = U^6 + 10XU^3 + 5X^2)$. As in Lemma 2.1 (by $\tau$-conjugation when $p$ splits in $K$, and directly when $p$ is inert in $K$), $J_t[p] \simeq J_{0,c}[p]$ as $G_{K_{\mathfrak q}}$-modules over the unramified extension $K_{\mathfrak q}/\mathbb Q_p$ ($e = 1 < p - 1$). By Raynaud (`Bull. SMF` 102, 1974, Corollary 3.3.6), the isomorphism extends to their finite flat $p$-torsion group schemes over $\mathcal O_{K_{\mathfrak q}}$, forcing their special fibers over $\overline{\mathbb F}_p$ to have **equal $p$-rank and equal $a$-number**.

1. **Cartier–Manin invariants of $J_{0,c}$ ($C_{0,c}: V^2 = U^6 + 12cU$):** Put $n = (p - 1)/2$. The $(i, j)$-entry of the $2 \times 2$ Hasse–Witt matrix $H$ ($1 \le i, j \le 2$) is the coefficient of $U^{ip - j}$ in $U^n(U^5 + 12c)^n$. Because $0 \le k \le n < p$ and $p \nmid 12c$, a term $U^{n + 5k}$ has nonzero coefficient in $\mathbb F_p$ if and only if $n \le ip - j \le 6n$ (automatic for $p \ge 7$) and $(ip - j) - n \equiv 0 \pmod 5$. The four shifts $(ip - j) - n$ equal $(n,\ n - 1,\ 3n + 1,\ 3n) \pmod 5$ (`Beal.ThreeFivePSecondCase.j0_cartier_manin_pattern`), giving universally:
   - $p \equiv 1 \pmod 5$ ($n \equiv 0$): $H_{1,1}, H_{2,2} \ne 0$, $H_{1,2} = H_{2,1} = 0 \implies$ $(p\text{-rank}, a) = (2, 0)$;
   - $p \equiv 2 \pmod 5$ ($n \equiv 3$): only $H_{2,1} \ne 0 \implies H^2 = 0$, $\operatorname{rank} H = 1 \implies$ $(p\text{-rank}, a) = (0, 1)$;
   - $p \equiv 3 \pmod 5$ ($n \equiv 1$): only $H_{1,2} \ne 0 \implies H^2 = 0$, $\operatorname{rank} H = 1 \implies$ $(p\text{-rank}, a) = (0, 1)$;
   - $p \equiv 4 \pmod 5$ ($n \equiv 4$): $H = 0 \implies$ $(p\text{-rank}, a) = (0, 2)$.
2. **Cartier–Manin invariants of $J_{\infty, X}$:** Over $\overline{\mathbb F}_p$, $J_{\infty, X}$ is power-of-two isogenous (prime to $p$) to $E^2$, where $E$ has CM by $M = \mathbb Q(\sqrt{-15})$ (Jaswal Lemma 2.5(b); [VaryingPrime.md](VaryingPrime.md#restrictions-on-the-bases)). Hence $(p\text{-rank}, a) = (2, 0)$ when $\left(\frac{-15}{p}\right) = +1$ ($p \equiv 1, 2, 4, 8 \pmod{15}$) and $(0, 2)$ when $\left(\frac{-15}{p}\right) = -1$ ($p \equiv 7, 11, 13, 14 \pmod{15}$).

Comparing the two invariants excludes all 6 classes $p \equiv 2, 4, 7, 8, 11, 13 \pmod{15}$ immediately:

| $p \bmod 15$ | $J_{0,c}$ $(p\text{-rank}, a)$ | $J_{\infty, X}$ $(p\text{-rank}, a)$ | Status |
| :---: | :---: | :---: | :--- |
| $1$ | $(2, 0)$ | $(2, 0)$ | Excluded below by Tate's isogeny theorem |
| $2, 8$ | $(0, 1)$ | $(2, 0)$ | Excluded ($p$-rank & $a$-number) |
| $4$ | $(0, 2)$ | $(2, 0)$ | Excluded ($p$-rank & $a$-number) |
| $7, 13$ | $(0, 1)$ | $(0, 2)$ | Excluded ($a$-number) |
| $11$ | $(2, 0)$ | $(0, 2)$ | Excluded ($p$-rank & $a$-number) |
| $14$ | $(0, 2)$ | $(0, 2)$ | Survives (both supersingular, $H = 0$) |

3. **Exclusion of $p \equiv 1 \pmod{15}$ via Tate's isogeny theorem:** Both $J_{\infty, X}$ and $J_{0,c}$ are ordinary over $\mathbb F_p$, and $\tau$-conjugation + Raynaud gives $a_{\mathfrak q_1}(J_{\infty, X}) - a_{\mathfrak q_1}(J_{0,c}) \in p\mathcal O_K$ (up to $\sigma$-conjugation). Since $|a_{\mathfrak q_1}(J_{\infty, X})^\rho - a_{\mathfrak q_1}(J_{0,c})^{\rho'}| \le 4\sqrt p < p$ for all $p \ge 17$, we obtain exact equality of traces and hence equal Weil polynomials over $\mathbb F_p$. By Tate's isogeny theorem (*Invent. Math.* 2, 1966, Theorem 1(c)), $J_{\infty, X}$ and $J_{0,c}$ are $\mathbb F_p$-isogenous. Over $\overline{\mathbb F}_p$, $\operatorname{End}^0((J_{\infty, X})_{\overline{\mathbb F}_p}) \cong M_2(M)$ with center $M = \mathbb Q(\sqrt{-15})$. An isogeny embeds $\mathbb Q(\zeta_5)$ unital-linearly into $M_2(M)$, where its image commutes with the center $M$; since $\mathbb Q(\zeta_5) \cap M = \mathbb Q$, this yields a subfield $\mathbb Q(\zeta_5) \cdot M$ of degree $4$ over $M$ inside $M_2(M)$, contradicting the Cayley–Hamilton bound $\le 2$.

Combining with [Level135.md](Level135.md#prime-divisors-of-the-quintic-base) (which excludes $p \mid X$ in Class `(T)` for all $p \not\equiv -1 \pmod{15}$) proves Theorem B. $\square$

---

## 5. Verification Summary and Remaining Gap

- **Lean 4 certificate ([ThreeFivePSecondCase.lean](../lean/ThreeFivePSecondCase.lean)):** Passes `lake env lean ThreeFivePSecondCase.lean` with standard axioms only, formally proving `nodal_factorization_and_branch_norm`, `order_five_divisor_identity`, `order_five_trace_ne_pm_one`, `ghost_mod5_cm_j_invariants`, `ghost_endomorphism_discriminants`, `j0_cartier_manin_pattern`, and `wreath_chebotarev_density_bounds`.
- **Independent Python verifier ([verify_three_five_p_second_case.py](../scripts/verify_three_five_p_second_case.py)):** Passes `python3 -I -B verify_three_five_p_second_case.py`, verifying:
  - Nodal factorization, branch norm $45$, and exact `c4, c6, Delta, j` of $E_3^+(-1/8)$ ($j = -12288000$) and $E_3^+(9/8)$ ($j = 0$);
  - $5 \mid \#J_{0,c}(\mathbb F_p)$ and $a_{\mathfrak q_1}(J_{0,c}) \equiv 2 \pmod{\sqrt 5}$ on all $10/10$ primes $p \equiv 1 \pmod 5$ in $[11, 200]$ ($c \in \{1, 27\}$);
  - Mod-$\sqrt 5$ congruence $a_{\mathfrak q_1}(J_s) \equiv \theta_{\zeta_5}(p) a_p(\texttt{27a1}) \pmod{\sqrt 5}$ across all $78/78$ split primes in $[7, 1000]$ ($0$ mismatches; all $42$ primes $p \equiv 11, 29, 41, 59 \pmod{60}$ vanish mod $\sqrt 5$);
  - 2-prime endomorphism algebra certificates at $p \in \{19, 31\}$ ($J_{-1/8}$) and $p \in \{19, 61\}$ ($J_{9/8}$);
  - **$0/325$ split collisions** of $a_{\mathfrak q_1}(J_s) = \pm 1$ across $[17, 5000]$ (the $7$ primes with $|s_1| = 2$ — $\{31, 199, 3079, 4111\}$ on $J_{-1/8}$ and $\{331, 1321, 1549\}$ on $J_{9/8}$ — all fail Hasse–Witt $\det \equiv 1 \pmod p$) and **$0/24$ inert collisions** of $a_{(p)}(J_s) \equiv -1, 0, +1 \pmod p$ across $[17, 250]$;
  - Cartier–Manin $(p\text{-rank}, a)$ across all $22$ primes in $[7, 100]$ (all $8$ classes mod $15$) and exact $\mathrm{GL}_2(\mathbb F_\ell)$ fiber bound $\ell^2 + \ell$ for $\ell \in \{7, 11\}$.

**Remaining gap for $(3, 5, p)$:** The reducible branch $30 \mid Z$ (Class `(E)`), the $16$ exceptional primes in $\mathcal P$ (of which $p = 2, 3, 4, 5$ are classically solved and $p = 7$ is solved in recent work; $p = 11, 19$ are excluded in Class `(E)` by this project), the first case $p \nmid XYZ$, the trivial-axis second-case matches ($p \mid X$ in Class `(Z)` and $p \mid Y$ in Class `(T)`), the cross-axis class $p \equiv -1 \pmod{15}$ ($p \mid Y$ in `(Z)` and $p \mid X$ in `(T)`), and the natural-density-$0$ set of ghost collision primes remain open.
