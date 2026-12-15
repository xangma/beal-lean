# Unconditional Second-Case Exclusions for Beal Signature $(3, 5, p)$: Class `(E)` ($30 \mid Z$), Class `(S)` Inert and $49 \bmod 60$ Upgrades, and Class `(Z)` Prime-Divisor Structure

The [earlier argument](ThreeFivePSecondCase.md) leaves out $30\mid Z$ in $X^5+Y^3=Z^p$. Theorem 1 asks whether $p$ can then divide either base on the left. The proof uses the [Pacetti–Villagra Torcomian family](https://arxiv.org/abs/2512.17845v1) to determine the residual characters and compare traces at $p$. This part covers every prime $p\ge11$, including the primes set aside in Theorems 2 and 3.

The other two questions use [Jaswal’s classification](https://doi.org/10.5281/zenodo.23149237). In class `(S)`, five further residue classes exclude $p\mid X$. The total of ten includes four from Jaswal and one from the earlier note. In class `(Z)` the tests concern prime divisors of $Y$ and $Z$, which can be different from the exponent. [Research record](../research/results/signatures.md#three-five-p-class-e-s-z-exclusions)

*(Companion and extension to [`ThreeFivePSecondCase.md`](ThreeFivePSecondCase.md) and [`Level135.md`](Level135.md); computational verification in [`verify_three_five_p_extended.py`](../scripts/verify_three_five_p_extended.py) and formal arithmetic backbone in [`ThreeFivePExtended.lean`](../lean/ThreeFivePExtended.lean).)*

## 1. Theorem Statements

Let $K = \mathbb Q(\sqrt 5)$, $\mathcal O_K = \mathbb Z[\varphi]$ ($\varphi = (1+\sqrt 5)/2$), and
$$\mathcal P := \{2, 3, 5, 7, 11, 13, 19, 29, 31, 41, 61, 71, 79, 89, 101, 109\}$$
be the explicit 16-prime elimination set of Pacetti–Villagra Torcomian (`arXiv:2512.17845v1`, Theorem A). Throughout, $(X, Y, Z) \in \mathbb Z^3$ denotes a nontrivial primitive integer solution ($XYZ \ne 0$, $\gcd(X, Y, Z) = 1$) to
$$X^5 + Y^3 = Z^p.$$

### Theorem 1 (All-Prime Exclusion of $p \mid XY$ in Class `(E)`, $30 \mid Z$)
For **every** prime $p \ge 11$ (all 16 invertible residue classes modulo $60$, with zero exceptions — including every prime of $\mathcal P$ with $p \ge 11$), there is **no** nontrivial primitive integer solution $(X, Y, Z)$ to $X^5 + Y^3 = Z^p$ satisfying
$$30 \mid Z \qquad \text{and} \qquad p \mid XY.$$
*(Remark: For positive solutions $A^3 + B^5 = C^p$ with $3 \mid BC$ and $5 \mid AC$, `UniformParity.md` reduces to $330 \mid C$ for $p \ge 13$; Theorem 1 here applies to arbitrary-sign $(X, Y, Z) \in \mathbb Z^3$ for every prime $p \ge 11$ whenever $30 \mid Z$.)*

### Theorem 2 (All-Prime Exclusions of $p \mid X$ in Class `(S)` on 5 Additional Classes Mod 60)
Let $p \notin \mathcal P$ be prime, and suppose $(X, Y, Z)$ is a nontrivial primitive solution to $X^5 + Y^3 = Z^p$ in **Class `(S)`** ($J_t[\mathfrak p] \simeq J_s[\mathfrak p]$ as $G_K$-modules for $s \in \{-1/8, 9/8\}$, where $t = -X^5/Y^3$).
1. If **$p \equiv 17, 23, 47, 49, 53 \pmod{60}$**, then **$p \nmid X$**.
2. More generally, if $p \equiv 7, 13, 37, 43 \pmod{60}$ and $5 \mid a_p(\texttt{27a1})$ (a Chebotarev subset of density $1/3$ within these four classes, where $\texttt{27a1} : y^2 + y = x^3 - 7$), then **$p \nmid X$**.

Combining Part (1) with Jaswal Theorem 3(a) ($p \equiv 19, 29, 31, 41 \pmod{60}$) and `ThreeFivePSecondCase.md` Theorem B(1) ($p \equiv 11 \pmod{60}$), **$p \mid X$ is excluded in Class `(S)` for every prime $p \notin \mathcal P$ in the 10 classes**
$$p \bmod 60 \in \{11, 17, 19, 23, 29, 31, 41, 47, 49, 53\} \qquad (\text{natural density } 5/8,\ \text{zero exceptions outside } \mathcal P),$$
plus the density-$1/12$ Chebotarev subset $5 \mid a_p(\texttt{27a1})$ on $\{7, 13, 37, 43\} \pmod{60}$ (combined unconditional density $17/24$).

### Theorem 3 (Prime-Divisor Restrictions on $Y$ and $Z$ in Class `(Z)`)
Let $p \notin \mathcal P$ be prime, and suppose $(X, Y, Z)$ is a nontrivial primitive solution to $X^5 + Y^3 = Z^p$ in **Class `(Z)`** ($6 \mid X$, $\gcd(Z, 30) = 1$, $5 \nmid Y$, and $J_t[\mathfrak p] \simeq J_{0, c}[\mathfrak p]$ or $J_{0, c}[\mathfrak p']$ for $c \in \{1, 27\}$, where $C_{0, c} : V^2 = U^6 + 12 c U$).
1. **Prime divisors of $Y$:**
   - **No** prime $\ell \equiv 7, 13 \pmod{15}$ divides $Y$ (for every $p \notin \mathcal P$, including $\ell = p$).
   - If $\left(\frac{15}{p}\right) = -1$ (i.e. $p \bmod 60 \in \{13, 19, 23, 29, 31, 37, 41, 47\}$, natural density $1/2$), then **every** prime $\ell \mid Y$ splits in $K$ ($\ell \equiv 1, 4 \pmod 5$), and in particular $Y \equiv \pm 1 \pmod 5$.
   - If $p \equiv 2, 3 \pmod 5$ (i.e. $p \bmod 60 \in \{7, 13, 17, 23, 37, 43, 47, 53\}$, natural density $1/2$), then **no** prime $\ell \equiv 11 \pmod{15}$ divides $Y$. (Consequently, on $\{13, 23, 37, 47\} \pmod{60}$ every prime $\ell \mid Y$ satisfies $\ell \equiv 1, 4, 14 \pmod{15}$; on $\{7, 17, 43, 53\} \pmod{60}$ the three progressions $\ell \equiv 7, 11, 13 \pmod{15}$ are all excluded.)
   - If $p \equiv 4 \pmod 5$ (i.e. $p \bmod 60 \in \{19, 29, 49, 59\}$, natural density $1/4$), then every prime $\ell \mid Y$ with $\ell \equiv 11 \pmod{15}$ satisfies $\left(\frac{-\ell}{p}\right) = -1$.
2. **Prime divisors of $Z$:**
   - For **every** $p \notin \mathcal P$, every prime $\ell \mid Z$ with $\ell \equiv 4 \pmod 5$ satisfies $\ell \equiv -1 \pmod{10p}$, and every prime $\ell \mid Z$ with $\ell \equiv 2, 3 \pmod 5$ satisfies $\ell^2 \equiv -1 \pmod p$. In particular, if $p \equiv 3 \pmod 4$ (natural density $1/2$, $p \bmod 60 \in \{7, 11, 19, 23, 31, 43, 47, 59\}$), then **no** inert prime $\ell \equiv 2, 3 \pmod 5$ divides $Z$, and $Z \equiv \pm 1 \pmod 5$.
   - If $p \not\equiv 1 \pmod 5$ (12 of 16 classes mod 60, natural density $3/4$), then **every** prime $\ell \mid Z$ with $\ell \equiv 1 \pmod 5$ also satisfies $\ell \equiv 1 \pmod{10p}$. Consequently every prime $\ell \mid Z$ satisfies $\ell^4 \equiv 1 \pmod{10p}$ (hence $Z^4 \equiv 1 \pmod{10p}$), and if additionally $p \equiv 3 \pmod 4$ (natural density $3/8$, $p \bmod 60 \in \{7, 19, 23, 43, 47, 59\}$), then every prime $\ell \mid Z$ satisfies $\ell \equiv \pm 1 \pmod{10p}$ and
     $$Z \equiv \pm 1 \pmod{10p} \qquad (\text{sign-correlated mod } 5 \text{ and mod } p,\ \text{hence } Z^p \equiv \pm 1 \pmod{10 p^2}).$$

### Corollary 1 (Unrestricted Second-Case Trichotomy Without the $30 \nmid Z$ Hypothesis)
Let $p \notin \mathcal P$ be prime, and let $(X, Y, Z) \in \mathbb Z^3$ be **any** nontrivial primitive solution to $X^5 + Y^3 = Z^p$ (with **no** divisibility hypothesis at $30$).
1. **Unconditional restriction of $p \mid X$ to Class `(Z)` on density $31/48$ (including 9 full classes mod 60):** For **every** prime $p \notin \mathcal P$ with
   $$p \bmod 60 \in \{11, 17, 19, 23, 31, 41, 47, 49, 53\} \qquad (\text{9 of 16 classes mod 60, natural density } 9/16,\ \text{zero exceptions}),$$
   and for every prime $p \notin \mathcal P$ with $p \bmod 60 \in \{7, 13, 37, 43\}$ and $5 \mid a_p(\texttt{27a1})$ (combined natural density $9/16 + 1/12 = 31/48$, zero exceptions on this locus), the condition $p \mid X$ forces **Class `(Z)`** (in particular $6 \mid X$, $\gcd(Z, 30) = 1$, $5 \nmid Y$).
2. **All-prime and density-$1$ restriction of $p \mid Z$ to Class `(E)`:** For every prime $p \notin \mathcal P$ with $p \bmod 60 \in \{11, 19, 29, 31, 41, 59\}$ (natural density $3/8$, zero exceptions), and on a set of primes of natural density $1$ across all split and inert primes, $p \mid Z$ forces **Class `(E)`** ($30 \mid Z$).
3. **Full three-way second-case trichotomy on natural density $7/8$:** On a set of primes $p \notin \mathcal P$ of natural density $7/8$ (all $p \not\equiv -1 \pmod{15}$ outside the natural-density-$0$ ghost collision set of `ThreeFivePSecondCase.md` Theorem B(1)), every nontrivial primitive solution with $p \mid XYZ$ satisfies
   $$p \mid X \implies 6 \mid X \text{ (Class `(Z)`)}, \qquad p \mid Y \implies 30 \mid Y \text{ (Class `(T)`)}, \qquad p \mid Z \implies 30 \mid Z \text{ (Class `(E)`)}.$$

---

## 2. Explicit Hypotheses

### Setting
- $(X, Y, Z) \in \mathbb Z^3$ satisfies $X^5 + Y^3 = Z^p$, $XYZ \ne 0$, $\gcd(X, Y, Z) = 1$, with $p \ge 11$ prime (and $p \notin \mathcal P$ for Theorems 2, 3, and Corollary 1).
- Parameter $t := -X^5 / Y^3 \in \mathbb Q \setminus \{0, 1\}$ (so $t - 1 = -Z^p / Y^3$), Frey curve $C_{X, Y} : V^2 = U^6 + 10 X U^3 + 12 Y U + 5 X^2$ (curve discriminant $2^{20} 3^6 5^5 Z^{2p}$), and its Jacobian $J_t := \operatorname{Jac}(C_{X, Y})$ over $\mathbb Q$ with $\mathcal O_K$-RM conjugated by $\tau \in G_{\mathbb Q} \setminus G_K$.

### Reported Literature Inputs (Zero Unproved Conjectures)
1. **[PVT] Pacetti–Villagra Torcomian (`arXiv:2512.17845v1`), §7 eq. (40) (and Theorem 2.1 away from 30), Proposition 3.2, §7.1 eq. (32), Proposition 7.4, Theorem 7.8, and Theorem A** (incorporating unconditional modularity of the rank-2 hypergeometric motives over $K = \mathbb Q(\sqrt 5)$ from **Golfieri Madriaga–Pacetti, `arXiv:2412.08804v2`, Section 6, Theorems 6.2–6.3**).
2. **[BCDF] Billerey–Chen–Dieulefait–Freitas (`arXiv:2205.15861`), Lemma 6.9**.
3. **[LMFDB] Complete Hilbert modular forms table over $K = \mathbb Q(\sqrt 5)$ through level norm $4999$**: all 22 parallel-weight-2 trivial-character newform orbits at levels dividing $(45)$ have $a_{(2)}(g) \in \{-4, -3, -2, -1, 0, 1, 2, 3, 4\}$.
4. **[Raynaud] M. Raynaud (*Bull. SMF* 102, 1974), Corollary 3.3.6 and Théorème 3.4.3 / Corollaire 3.4.4**.
5. **[Tate] J. Tate (*Invent. Math.* 2, 1966), Theorems 1(c) and 2(a)**.
6. **[Jaswal] M. Jaswal (`doi:10.5281/zenodo.23149237`) and repo results (`Level135.md`, `ThreeFivePSecondCase.md`)**.
7. **[DDMM] Dokchitser–Dokchitser–Maistret–Morgan (*Math. Ann.*, `10.1007/s00208-021-02319-y`, Theorems 5.1 & 9.3, applied in `EvenRightBase.md`)**.

### Extra Hypotheses
- **None.**

---

## 3. Step-by-Step Proofs

### 3.1. Proof of Theorem 1 (Class `(E)`: $30 \mid Z$, $p \ge 11 \implies p \nmid XY$)

Let $p \ge 11$ be prime and $(X, Y, Z) \in \mathbb Z^3$ satisfy $X^5 + Y^3 = Z^p$, $XYZ \ne 0$, $\gcd(X, Y, Z) = 1$, $30 \mid Z$, and assume for contradiction that $p \mid XY$. Since $\gcd(X, Y, Z) = 1$ and $p \ge 11$, we have $p \nmid 30 Z$.

#### Step 1: Unconditional reducibility and semisimplification $\bar\rho_{t, \mathfrak p}^{\mathrm{ss}} \simeq \theta_{15} \oplus \theta_{15} \bar\chi_p$
Fix any prime $\mathfrak p \mid p$ of $\mathcal O_K$ with residue field $k = \mathcal O_K / \mathfrak p$.

1. **Reducibility:** Suppose $\bar\rho_{t, \mathfrak p} : G_K \to \mathrm{GL}_2(k)$ were irreducible. Since $\det(\bar\rho_{t, \mathfrak p}) = \bar\chi_p|_{G_K}$, any complex conjugation $c \in G_K$ satisfies $\det \bar\rho_{t, \mathfrak p}(c) = -1 \ne 1$ in odd characteristic $p$, so its eigenvalues $+1, -1 \in \mathbb F_p \subset k$ are distinct and its two eigenlines over $\bar k$ are already defined over $k$. Any $G_K$-invariant line $L$ over $\bar k$ must be fixed by $c$—hence equal to one of those two $k$-rational $c$-eigenlines—contradicting $k$-irreducibility. Thus $\bar\rho_{t, \mathfrak p}$ is **absolutely irreducible**.
   Now restrict to $G_{K(\zeta_p)}$. Because $K(\zeta_p)/K$ is cyclic of even degree $p - 1$, if $\bar\rho_{t, \mathfrak p}|_{G_{K(\zeta_p)}}$ fixed a line $L_0$ over $\bar k$, the $\operatorname{Gal}(K(\zeta_p)/K)$-orbit of $L_0$ would have size:
   - $1$: contradicting absolute irreducibility over $G_K$;
   - $2$: then $L_0$ is fixed by $G_M$ where $M = K(\sqrt{p^*})$ ($p^* = (-1)^{(p-1)/2} p$) is the unique quadratic subextension of $K(\zeta_p)/K$. Since $p \ge 11$ is unramified in $K$, primes above $p$ ramify in $M/K$, and $J_t$ has good reduction above $p$ (as $p \nmid 30 Z$), contradicting **BCDF Lemma 6.9**;
   - $\ge 3$: then $G_{K(\zeta_p)}$ acts by scalars, so the projective image of $G_K$ is a quotient of the cyclic group $\operatorname{Gal}(K(\zeta_p)/K)$ of order $p - 1$ (coprime to $p$), hence conjugate to diagonal matrices over $\bar k$, contradicting absolute irreducibility.
   Hence $\bar\rho_{t, \mathfrak p}|_{G_{K(\zeta_p)}}$ is absolutely irreducible. Since $3 \mid Z$ and $5 \mid Z$, **PVT Theorem 7.8** yields a parallel-weight-2 trivial-character Hilbert newform $g$ over $K$ of level dividing $(3)^2(\sqrt 5)^2 = (45)$ (norm $2025$) with $\bar\rho_{t, \mathfrak p} \simeq \bar\rho_{g, \mathfrak P}$. Because $2 \mid Z$, $J_t$ has multiplicative reduction at $(2)$ ($N(2) = 4$), forcing $a_{(2)}(g) \equiv \pm(4 + 1) = \pm 5 \pmod{\mathfrak P}$ (PVT Theorem 2.1, eq. (40)). By the complete LMFDB catalogue at levels dividing $(45)$, all 22 orbits satisfy $a_{(2)}(g) \in \{-4, -3, -2, -1, 0, 1, 2, 3, 4\} \subset \mathbb Z$, so $1 \le |a_{(2)}(g) \pm 5| \le 9 < 11 \le p$, contradiction. Thus $\bar\rho_{t, \mathfrak p}$ is **reducible** for every $\mathfrak p \mid p$.

2. **Exact semisimplification:** Write $\bar\rho_{t, \mathfrak p}^{\mathrm{ss}} \simeq \psi_1 \oplus \psi_2$ with $\psi_1 \psi_2 = \bar\chi_p|_{G_K}$. Let $\theta_{15} = \eta_3 \eta_5 : G_K \to \{\pm 1\}$ be the quadratic character cutting out $\mathbb Q(\zeta_{15})^+ / K = K(\sqrt{3(\varphi + 2)})/K$ (ramified of order $2$ precisely at $(3)$ and $(\sqrt 5)$ and unramified elsewhere). Set $\psi'_i := \psi_i \theta_{15}$. By PVT Theorem 2.1, Proposition 7.4, and DDMM Theorems 5.1 & 9.3 (`EvenRightBase.md`, lines 66–70; Jaswal Proposition 6.4), inertia at $(3)$ and $(\sqrt 5)$ acts via the unique nontrivial quadratic characters on the torus character lattice of $J_t$, so $\psi'_1$ is unramified outside $p$. Above $p$, **Raynaud (1974, Théorème 3.4.3 & Corollaire 3.4.4)** ($e = 1 < p - 1$) pins $\psi'_1|_{I_{\mathfrak q_j}} = \bar\chi_p^{a_j}$ (split $p$) or $\psi'_1|_{I_{(p)}} = \omega_2^{a_1 + p a_2}$ (inert $p$) with $a_1, a_2 \in \{0, 1\}$; Artin reciprocity on $\epsilon = \varphi^2$ ($N(\epsilon - 1) = -1$) forces $a_1 = a_2 = a$, and $h^+(K) = 1$ gives $\bar\rho_{t, \mathfrak p}^{\mathrm{ss}} \simeq \theta_{15} \oplus \theta_{15}\bar\chi_p$.

#### Step 2: Raynaud ordinarity and Frobenius trace pinning at $p \nmid 30 Z$
Over $\mathcal O_{K_{\mathfrak q}}$ ($e = 1 < p - 1$), **Raynaud (1974, Corollary 3.3.6)** implies that the unique finite flat prolongations of $k$ and $k(\bar\chi_p)$ in $(J_t^{\theta_{15}})[\mathfrak p]$ are étale and multiplicative, so $J_{t, s}$ is **ordinary** over $\mathbb F_q$ with $\operatorname{Frob}_{\mathfrak q}$ acting as $\varepsilon I_2$ ($\varepsilon = \theta_{15}(\operatorname{Frob}_{\mathfrak q}) \in \{\pm 1\}$) on $J_{t, s}[p](\overline{\mathbb F}_p)$:
1. **Split $p$ ($p \equiv 1, 4 \pmod 5$):** $\alpha := a_{\mathfrak q_1}(J_t) \in \mathcal O_K$ satisfies $\alpha - \varepsilon \in \mathfrak p_1 \cap \mathfrak p_2 = p\mathcal O_K$, and the Weil bound $|\alpha^\rho - \varepsilon| \le 2\sqrt p + 1 < p$ ($p \ge 11$) forces $\alpha = \varepsilon \in \{+1, -1\}$ and $P_{J_{t, s}/\mathbb F_p}(T) = (T^2 - \varepsilon T + p)^2$.
2. **Inert $p$ ($p \equiv 2, 3 \pmod 5$):** $p^2 \equiv 4 \not\equiv \pm 1 \pmod{15}$ gives $\varepsilon = -1$, and $P_{J_{t, s}/\mathbb F_{p^2}}(T) = (T^2 - a_{(p)} T + p^2)^2$ with $a_{(p)} \equiv -1 \pmod p$.

#### Step 3: Elimination of $p \mid X$ for all $p \ge 11$
Suppose $p \mid X$, so $J_{t, s} \cong_{\mathbb F_p} J_{0, Y} : V^2 = U^6 + 12 Y U$:
- **Case $p \equiv 2, 3, 4 \pmod 5$:** The Hasse–Witt matrix $H$ satisfies $H^2 = 0$ (`ThreeFivePSecondCase.md` §4.2), giving $p\text{-rank}(J_{0, Y}) = 0$, contradicting Step 2.
- **Case $p \equiv 1 \pmod 5$:** Step 2 gives $\#J_{0, Y}(\mathbb F_p) = (p + 1 - \varepsilon)^2 \equiv (2 - \varepsilon)^2 \in \{1, 4\} \pmod 5$, whereas $\operatorname{div}((V - U^3)^2/U) = 5(\infty_+ - \infty_-)$ yields an $\mathbb F_p$-rational point of exact order $5$, forcing $5 \mid \#J_{0, Y}(\mathbb F_p)$, contradiction.

#### Step 4: Elimination of $p \mid Y$ for all $p \ge 11$
Suppose $p \mid Y$, so $J_{t, s} \cong_{\mathbb F_p} J_{\infty, X} : V^2 = U^6 + 10 X U^3 + 5 X^2$, which over $k \supset \mathbb F_p(\sqrt 5, (\sqrt 5 X)^{1/3})$ is $2$-power isogenous to $E_+ \times E_-$ where $E_\pm$ have CM by $\mathcal O_M = \mathbb Z[(1 + \sqrt{-15})/2]$ ($j(E_\pm) = (-191025 \mp 85995\sqrt 5)/2$, good reduction above $p \ge 5$).
- **Subcase $\left(\frac{-15}{p}\right) = -1$ ($p \equiv 7, 11, 13, 14 \pmod{15}$):** $p$ is inert in $M$, so $E_\pm$ are supersingular ($p$-rank $0$), contradicting Step 2.
- **Subcase $\left(\frac{-15}{p}\right) = +1$, inert $p$ ($p \equiv 2, 8 \pmod{15}$):** Both $\sqrt 5$ and $X$ are cubes in $\mathbb F_{p^2}^\times$, giving $J_{\infty, X} \sim_{\mathbb F_{p^2}} E_+ \times E_-$ with $P_{E_\pm/\mathbb F_{p^2}}(T) = T^2 - a_{(p)} T + p^2$ and $a_{(p)} \equiv -1 \pmod p$. Meanwhile $\operatorname{div}(V - (U^3 + 5X)) = 3(\infty_+ - \infty_-)$ gives $3 \mid (p^2 + 1 - a_{(p)}) \implies 3 \mid (a_{(p)} + 1)$, so $3p \mid (a_{(p)} + 1)$, forcing $a_{(p)} = -1$ (as $|a_{(p)}| \le 2p$). Yet $a_{(p)}^2 + 15 b^2 = 4p^2 \equiv 4 \pmod 8$ contradicts $a_{(p)} = -1$ odd ($1 + 15 b^2 \equiv 0 \pmod 8$).
- **Subcase $\left(\frac{-15}{p}\right) = +1$, split $p$ ($p \equiv 1, 4 \pmod{15}$):** Write $p = 6j + 1$ ($j \ge 3$). The Hasse–Witt matrix of $C_{\infty, X}$ is diagonal $H = \operatorname{diag}(X^{-2j} h_{2j}, X^{-4j} h_{4j})$ with $h_{4j} = 5^{-j} h_{2j}$ and characteristic polynomial $(T - \varepsilon)^2 \pmod p$, forcing $(5 X^2)^j = 1$ and $(\sqrt 5 X)^{(p-1)/3} = 1$. Thus $J_{\infty, X} \sim_{\mathbb F_p} E_+ \times E_-$, giving ordinary CM traces $a_p(E_\pm) = \varepsilon \in \{+1, -1\}$ (odd), contradicting $a_p^2 + 15 b^2 = 4p \equiv 4 \pmod 8$ ($a_p$ even). $\square$

### 3.2. Proof of Theorem 2 (Class `(S)` All-Prime Exclusions for $p \mid X$)

Let $p \notin \mathcal P$ ($p \ge 17$, $p \nmid 30$) and suppose $(X, Y, Z)$ is a nontrivial primitive solution in Class `(S)` ($J_t[\mathfrak p] \simeq J_s[\mathfrak p]$ as $G_K$-modules for $s \in \{-1/8, 9/8\}$) with $p \mid X$. Then $p \nmid 30 Y Z$, $J_{t, \mathbb F_p} \cong J_{0, Y}$, and $J_s[\sqrt 5] \simeq E_3^+(s)[5] \otimes \chi_0$ (**PVT Proposition 3.2 & §7.1 / Jaswal Lemmas 5.17, 5.19**), where $E_3^+(-1/8) \cong_{\mathbb Q} \texttt{27a2}$ ($j = -12288000$) and $E_3^+(9/8) \cong_{\mathbb Q} \texttt{27a1}$ ($j = 0$) share $a_p(E_3^+(s)) = a_p(\texttt{27a1})$ ($p \ge 5$).

1. **Case $p \equiv 49 \pmod{60}$ ($p \equiv 4 \pmod 5$ split in $K$, $p \equiv 1 \pmod 3$):** Because both $J_t$ and $J_s$ are defined over $\mathbb Q$ with $\mathcal O_K$-RM conjugated by $\tau \in G_{\mathbb Q} \setminus G_K$, conjugating $\psi : J_t[\mathfrak p_1] \xrightarrow{\sim} J_s[\mathfrak p_1]$ yields $J_t[p] \simeq J_s[p]$ over $G_{\mathbb Q_p}$. By **Raynaud (1974, Corollary 3.3.6)** ($e = 1 < p - 1$), $J_s/\mathbb F_p$ inherits $p$-rank $0$ from $J_{0, Y}$, so $\alpha := a_{\mathfrak q_1}(J_s) \in \mathfrak p_1 \cap \mathfrak p_2 = p\mathcal O_K$. The Weil bound $|\alpha^\rho| \le 2\sqrt p < p$ ($p \ge 11$) forces $\alpha = 0$, hence $5 \mid a_p(\texttt{27a1})$ via $J_s[\sqrt 5] \simeq E_3^+(s)[5] \otimes \chi_0$. Yet `27a1` is ordinary at $p \equiv 1 \pmod 3$ with $\mathcal O_{\mathbb Q(\sqrt{-3})}$-CM, so $a_p^2 + 3 b^2 = 4p \equiv 3b^2 \pmod 5$ forces $p \equiv 2b^2 \in \{2, 3\} \pmod 5$, contradicting $p \equiv 4 \pmod 5$.
2. **Case $p \equiv 17, 23, 47, 53 \pmod{60}$, and $p \equiv 7, 13, 37, 43 \pmod{60}$ with $5 \mid a_p(\texttt{27a1})$:** Here $p \equiv 2, 3 \pmod 5$ is inert in $K$, $J_{0, Y}$ has $(p\text{-rank}, a) = (0, 1)$, so Raynaud ($e = 1 < p - 1$) forces $p\text{-rank}(J_s) = 0$ and $a(J_s) = 1$. Since $P_{J_s/\mathbb F_p}(T) = T^4 - a_{(p)} T^2 + p^2$ with $|a_{(p)}| \le 2p$, $p$-rank $0$ forces $p \mid a_{(p)}$, and **Tate (1966, Theorem 2(a))** eliminates $a_{(p)} = \pm 2p$ (as $\pi = \pm V$ gives $a(J_s) = 2 \ne 1$), leaving $a_{(p)} \in \{0, +p, -p\}$. Comparing $\operatorname{Frob}_{(p)} = \operatorname{Frob}_p^2$ traces on $J_s[\sqrt 5] \simeq E_3^+(s)[5] \otimes \chi_0$ yields $a_{(p)} \equiv \pm(a_p(\texttt{27a1})^2 - 2p) \equiv \pm 2p \pmod 5$ (since $a_p(\texttt{27a1}) = 0$ on $p \equiv 2 \pmod 3$, or $5 \mid a_p$), contradicting $a_{(p)} \in \{0, +p, -p\}$ as $\pm 2 \notin \{0, \pm 1\} \pmod 5$. *(In $\mathcal O_{\mathbb Q(\sqrt{-3})}/(5) \cong \mathbb F_{25}$, $4$ of the $12$ norm-$2, 3$ elements have trace $0 \pmod 5$, giving Chebotarev relative density $1/3$ within $\{7, 13, 37, 43\} \pmod{60}$.)* $\square$

### 3.3. Proof of Theorem 3 (Class `(Z)` Prime-Divisor Structure)

Let $p \notin \mathcal P$ ($p \ge 17$) and $(X, Y, Z) \in \mathbb Z^3$ be a nontrivial primitive solution in Class `(Z)` ($6 \mid X$, $\gcd(Z, 30) = 1$, $5 \nmid Y$, and $J_t[\mathfrak p] \simeq J_{0, c}[\mathfrak p]$ or $J_{0, c}[\mathfrak p']$ for $c \in \{1, 27\}$, where $C_{0, c} : V^2 = U^6 + 12 c U$). Set $L := \mathbb Q(\zeta_5) \supset K$.

#### Part 1: Prime divisors $\ell \mid Y$
Since $6 \mid X$, $5 \nmid Y$, and $\gcd(X, Y, Z) = 1$, every prime $\ell \mid Y$ satisfies $\ell > 5$ and $\ell \nmid XZ$.

1. **Residue-characteristic case $\ell = p$:** As proved in [`ThreeFivePSecondCase.md`](ThreeFivePSecondCase.md) Theorem B(2) (comparing Cartier–Manin $(p\text{-rank}, a)$ of $J_{0,c}$ and $J_{\infty, X}$, plus Tate's isogeny theorem at $p \equiv 1 \pmod{15}$), $p \mid Y$ in Class `(Z)` forces $p \equiv -1 \equiv 14 \pmod{15}$. Thus $\ell = p$ cannot satisfy $\ell \equiv 7, 11, 13 \pmod{15}$ and always splits in $K$.

2. **Inert primes $\ell \mid Y$ ($\ell \equiv 2, 3 \pmod 5$, $\ell \ne p$):** Both $J_t$ and $J_{0, c}$ have good reduction at $\ell$, with $J_t \bmod \ell \cong_{\mathbb F_\ell} J_{\infty, X}$. Since $\ell^2 \equiv -1 \pmod 5$, $\operatorname{Frob}_{(\ell)} = \operatorname{Frob}_\ell^2$ conjugates $\alpha(U, V) = (\zeta_5 U, \zeta_5^3 V)$ on $C_{0, c}$ to $\alpha^{-1}$, forcing $a_{(\ell)}(J_{0,c}) = 0$, hence $p \mid a_{(\ell)}(J_{\infty, X})$.
   - If $\ell \equiv 7, 13 \pmod{15}$: $\ell$ is inert in $M = \mathbb Q(\sqrt{-15})$, forcing $a_{(\ell)}(J_{\infty, X}) \in \{0, \pm \ell, \pm 2\ell\}$, while $[\infty_+ - \infty_-] \in J_{\infty, X}(\mathbb F_{\ell^2})[3]$ gives $a_{(\ell)} \equiv \ell^2 + 1 \equiv 2 \pmod 3$, leaving $a_{(\ell)} \in \{-\ell, +2\ell\}$, contradicting $p \mid a_{(\ell)}$ ($p \ge 17$, $\ell \ne p$).
   - If $\ell \equiv 2, 8 \pmod{15}$: $J_{\infty, X} \sim_{\mathbb F_{\ell^2}} E_+ \times E_-$ with ordinary $M$-CM $E_\pm$ gives $a_{(\ell)}^2 + 15 v^2 = 4\ell^2$ ($v \in \mathbb Z \setminus \{0\}$), so $p \mid a_{(\ell)}$ forces $\left(\frac{15}{p}\right) = +1$. Thus when $\left(\frac{15}{p}\right) = -1$, every prime $\ell \mid Y$ satisfies $\ell \equiv 1, 4 \pmod 5$, whence $Y \equiv \pm 1 \pmod 5$.

3. **Split primes $\ell \mid Y$ with $\ell \equiv 11 \pmod{15}$ when $p \not\equiv 1 \pmod 5$:**
   Suppose $\ell \mid Y$ is prime with $\ell \equiv 11 \pmod{15}$. By step (1) above, $\ell \ne p$ (since $p \mid Y \implies p \equiv 14 \pmod{15}$), and since $6 \mid X$, $5 \nmid Y$, $\gcd(X, Y, Z) = 1$, we have $\ell \ge 11$ and $\ell \nmid 30pXZ$. Thus both $J_t$ and $J_{0,c}$ have good reduction at $\ell$, with $J_t \bmod \ell \cong_{\mathbb F_\ell} J_{\infty, X} : V^2 = U^6 + 10 X U^3 + 5 X^2$ ($X \in \mathbb F_\ell^\times$).
   - Since $\ell \equiv 1 \pmod 5$, $\ell$ splits in $K$ ($\ell \mathcal O_K = \mathfrak l_1 \mathfrak l_2$, residue field $\mathbb F_\ell$), so $\sqrt 5, \zeta_5 \in \mathbb F_\ell^\times$. Since $\ell \equiv 2 \pmod 3$, $\gcd(3, \ell - 1) = 1$, so $\sqrt 5 X$ has a unique cube root $c_0 \in \mathbb F_\ell^\times$. Rescaling $(U, V) = (c_0 \tilde U, c_0^3 \tilde V)$ gives $C_{\infty, X} \cong_{\mathbb F_\ell} D : \tilde V^2 = \tilde U^6 + 2\sqrt 5 \tilde U^3 + 1$ over $\mathbb F_\ell$, and the involutions $(\tilde U, \tilde V) \mapsto (1/\tilde U, \pm \tilde V / \tilde U^3)$ yield an $\mathbb F_\ell$-isogeny $J_{\infty, X} \sim_{\mathbb F_\ell} E_+ \times E_-$ of $2$-power degree, where $E_\pm/\mathbb F_\ell$ are the good reductions mod $\mathfrak l_1$ of the $M$-CM elliptic curves $E_b$ ($b \in \{+1, -1\}$, $M = \mathbb Q(\sqrt{-15})$, good reduction at all primes above $\ell \ge 5$).
   - Because $\ell \equiv 11 \pmod{15}$, $\left(\frac{-15}{\ell}\right) = \left(\frac{\ell}{3}\right)\left(\frac{\ell}{5}\right) = (-1)(+1) = -1$, so $\ell$ is inert in $M$. Hence $E_\pm/\mathbb F_\ell$ are supersingular (if ordinary, $\mathcal O_M / (\ell) \cong \mathbb F_{\ell^2}$ would act faithfully on $E_\pm[\ell](\overline{\mathbb F}_\ell) \cong \mathbb F_\ell$, impossible), forcing $\ell \mid a_\ell(E_\pm)$. Since $\ell \ge 11$, the Hasse bound $|a_\ell(E_\pm)| \le 2\sqrt \ell < \ell$ gives $a_\ell(E_+) = a_\ell(E_-) = 0$, so $P_{J_{\infty, X}/\mathbb F_\ell}(T) = (T^2 + \ell)^2$. Therefore $\operatorname{Frob}_{\mathfrak l_1} = \operatorname{Frob}_\ell$ acts on $J_t[\mathfrak p]$ with characteristic polynomial $T^2 + \ell \in \mathbb F_p[T]$ (note also $\det(\operatorname{Frob}_{\mathfrak l_1} \mid J_t[\mathfrak p]) = \ell$, matching $T^2 + \ell$ rather than any $(T \pm r)^2$ of determinant $r^2 \equiv -\ell \pmod p$ since $\ell \not\equiv -\ell \pmod p$ for odd $\ell, p \nmid \ell$).
   - On the other hand, since $\ell \equiv 1 \pmod 5$, the order-$5$ automorphism $\alpha(U, V) = (\zeta_5 U, \zeta_5^3 V)$ of $C_{0,c}$ is defined over $\mathbb F_\ell$, so $\operatorname{Frob}_\ell$ commutes with $\mathcal O_L = \mathbb Z[\zeta_5]$ on $J_{0,c}$. Assume $p \not\equiv 1 \pmod 5$ ($p \ge 17$). Then both $\mathfrak p$ and $\mathfrak p'$ are **inert** in $L/K$, so $k' := \mathcal O_L / \mathfrak p \mathcal O_L \cong \mathbb F_{p^{2f}}$ is a quadratic extension of $k := \mathcal O_K / \mathfrak p \cong \mathbb F_{p^f}$ ($f \in \{1, 2\}$), and $J_{0,c}[\mathfrak p]$ (resp. $J_{0,c}[\mathfrak p']$) is a $1$-dimensional $k'$-vector space. Hence $\operatorname{Frob}_\ell$ acts on $J_{0,c}[\mathfrak p]$ (resp. $J_{0,c}[\mathfrak p']$) as multiplication by a scalar $\beta \in k'^\times$, with $k$-characteristic polynomial $(T - \beta)(T - \beta^{p^f}) \in k[T]$.
   - Comparing characteristic polynomials yields $(T - \beta)(T - \beta^{p^f}) = T^2 + \ell$ in $k[T]$, so
     $$\beta^{p^f} = -\beta \qquad \text{and} \qquad -\beta^2 = \beta \cdot \beta^{p^f} = \ell \quad \text{in } k'^\times \cong \mathbb F_{p^{2f}}^\times.$$
     - **Case $p \equiv 2, 3 \pmod 5$ ($f = 2$):** Since $\beta^2 = -\ell \in \mathbb F_p^\times$, we have $\beta \in \mathbb F_{p^2}^\times$, whence $\beta^{p^2} = +\beta$. Combining with $\beta^{p^2} = -\beta$ gives $2\beta = 0$, contradicting $p > 2$ and $\beta^2 = -\ell \not\equiv 0 \pmod p$. Thus **no prime $\ell \equiv 11 \pmod{15}$ divides $Y$**.
     - **Case $p \equiv 4 \pmod 5$ ($f = 1$):** Here $\beta \in \mathbb F_{p^2}^\times$ satisfies $\beta^p = -\beta$ and $\beta^2 = -\ell \in \mathbb F_p^\times$, forcing $\left(\frac{-\ell}{p}\right) = (-\ell)^{(p-1)/2} = \beta^{p-1} = -1$.

#### Part 2: Prime divisors $\ell \mid Z$
Let $\ell \mid Z$ be prime. Then $\ell \nmid 30$ (since $\gcd(Z, 30) = 1$, in particular $\ell$ is odd and $5 \nmid \ell$) and $\ell \ne p$ (since when $p \not\equiv 1 \pmod 5$, $p \nmid Z$ in Class `(Z)` for all $p \notin \mathcal P$; and when $p \equiv 1 \pmod 5$, step 1 below only uses $\ell \equiv 2, 3, 4 \pmod 5$, which already excludes $\ell = p$). Fix $v \mid \ell$ in $K$ with norm $q = Nv \in \{\ell, \ell^2\}$. At $v$, $\operatorname{Frob}_v$ acts on $J_t[\mathfrak p]$ with eigenvalues $\{\varepsilon, \varepsilon q\} \subset \mathbb F_p^\times$ ($\varepsilon \in \{+1, -1\}$).

- **If $\ell \equiv 2, 3, 4 \pmod 5$ (all $p \notin \mathcal P$):** $q \equiv -1 \pmod 5$, so $\operatorname{Frob}_v$ conjugates $\alpha$ to $\alpha^{-1}$, giving $a_v(J_{0,c}) = 0$ and $q \equiv -1 \pmod p$. For $\ell \equiv 4 \pmod 5$ ($q = \ell$), $\ell \equiv -1 \pmod p$ and $\ell$ odd with $\ell \equiv -1 \pmod 5$ gives **$\ell \equiv -1 \pmod{10p}$**. For $\ell \equiv 2, 3 \pmod 5$ ($q = \ell^2$), $\ell^2 \equiv -1 \pmod p$ (impossible if $p \equiv 3 \pmod 4$, forcing $Z \equiv \pm 1 \pmod 5$).
- **If $\ell \equiv 1 \pmod 5$ and $p \not\equiv 1 \pmod 5$:** $q = \ell$, $\operatorname{Frob}_v$ commutes with $\mathcal O_L$, and inertness of $\mathfrak p$ in $L/K$ forces $\{\beta, \beta^{p^f}\} = \{\varepsilon, \varepsilon \ell\} \subset \mathbb F_p^\times \subset k$, hence $\beta = \beta^{p^f}$ and $\ell \equiv 1 \pmod p$. Since $\ell$ is odd and $\ell \equiv 1 \pmod 5$, **$\ell \equiv +1 \pmod{10p}$**.
- **Combined congruences on $Z$ for $p \not\equiv 1 \pmod 5$:** Every prime $\ell \mid Z$ satisfies $\ell^4 \equiv 1 \pmod{10p}$ (since $\ell$ is odd and $\ell^4 \equiv 1 \pmod{5p}$ in all cases), giving $Z^4 \equiv 1 \pmod{10p}$. When additionally $p \equiv 3 \pmod 4$ ($p \bmod 60 \in \{7, 19, 23, 43, 47, 59\}$), no $\ell \equiv 2, 3 \pmod 5$ divides $Z$, so every prime $\ell \mid Z$ satisfies $\ell \equiv +1 \pmod{10p}$ or $\ell \equiv -1 \pmod{10p}$. Multiplying over all prime divisors of $Z$ (and accounting for arbitrary sign of $Z \in \mathbb Z \setminus \{0\}$, noting $-1 \equiv -1 \pmod{10p}$) gives
  $$Z \equiv \pm 1 \pmod{10p},$$
  and lifting to the $p$-th power gives $Z^p \equiv \pm 1 \pmod{10 p^2}$. $\square$

### 3.4. Proof of Corollary 1 (Unrestricted Second-Case Trichotomy)
For $p \notin \mathcal P$, Jaswal's four-class classification partitions all nontrivial primitive solutions $(X, Y, Z)$ into the four disjoint classes `(E)`, `(T)`, `(Z)`, and `(S)`.
1. Suppose $p \mid X$ with $p \bmod 60 \in \{11, 17, 19, 23, 31, 41, 47, 49, 53\}$, or $p \bmod 60 \in \{7, 13, 37, 43\}$ and $5 \mid a_p(\texttt{27a1})$. Class `(E)` is excluded by **Theorem 1**; Class `(T)` is excluded by [`Level135.md`](Level135.md) since $p \not\equiv -1 \pmod{15}$; Class `(S)` is excluded by Jaswal Theorem 3(a), [`ThreeFivePSecondCase.md`](ThreeFivePSecondCase.md) Theorem B(1), and **Theorem 2**. Only Class `(Z)` remains. The Chebotarev subset $5 \mid a_p(\texttt{27a1})$ has relative density $1/3$ within the 4 classes $\{7, 13, 37, 43\} \pmod{60}$ of combined density $1/4$, adding $1/12$ to $9/16$ for $31/48$.
2. Suppose $p \mid Z$. By [`ThreeFivePSecondCase.md`](ThreeFivePSecondCase.md) Theorem A(4), Classes `(T)`, `(Z)`, and `(S)` are excluded on $\{11, 19, 29, 31, 41, 59\} \pmod{60}$ and on natural density $1$ across all primes, leaving only Class `(E)`.
3. For $p \notin \mathcal P$ with $p \not\equiv -1 \pmod{15}$ outside the natural-density-$0$ ghost collision set of [`ThreeFivePSecondCase.md`](ThreeFivePSecondCase.md) Theorem B(1), Class `(S)` has $p \nmid XYZ$, Class `(E)` has $p \nmid XY$, Class `(Z)` has $p \nmid YZ$, and Class `(T)` has $p \nmid XZ$. $\square$

---

## 4. Explicit Control Audit Table

| Control Object | Applicable Statement(s) | Status | Exact Verification Against Upgraded Claims |
| :--- | :--- | :--- | :--- |
| **Trivial $(1, -1, 0)$** | Thm 1, Cor 1 | **Survives cleanly** | Fails $Z \ne 0$ and $p \mid XY$ in Thm 1; belongs to Class `(E)`, not `(Z)`. |
| **Trivial $(0, 1, 1)$** | Thm 1–3, Cor 1 | **Survives cleanly** | Class `(Z)` ($X=0, Y=1, Z=1$). $Y = 1$ has no prime divisors (vacuously satisfies $\ell \not\equiv 11 \pmod{15}$ and $\left(\frac{-\ell}{p}\right)=-1$); $Z = 1 \equiv +1 \pmod{10p}$ and $Z^p = 1 \equiv +1 \pmod{10p^2}$. |
| **Trivial $(1, 0, 1)$** | Thm 1–3, Cor 1 | **Survives cleanly** | Fails $Y \ne 0$; belongs to Class `(T)`, not `(Z)`. |
| **Ghost $1^5 + 2^3 = 3^2$** | Thm 2, Cor 1 | **Survives cleanly** | Exponent $p = 2 \in \mathcal P$; Class `(S)`. |
| **Ghost $(-3)^5 + 6^3 = (-3)^3$** | Thm 2, Cor 1 | **Survives cleanly** | Non-coprime, $p = 3 \in \mathcal P$. |
| **Catalan / hyperbolic controls** | All | **Out of signature** | None has signature $(3, 5, p)$, $p \ge 11$. |
| **Non-coprime triples** | All | **Blocked at exact line** | If $\ell \mid \gcd(X, Y, Z)$, $\ell \mid X$ breaks $J_t \bmod \ell \cong J_{\infty, X}$ ($X \in \mathbb F_\ell^\times$) in Thm 3(1) and nodal reduction in Thm 3(2); $p \mid \gcd(X, Y, Z)$ alters $v_p(t) = v_p(Y^3 / X^5) = 3 v_p(Y) - 5 v_p(X)$, breaking good reduction ($v_p(t) \ne 0$) or the $X^5 + Y^3 = Z^p$ conductor-level hypotheses ($p \mid \gcd(X,Y,Z)$ violates $\gcd(X,Y,Z)=1$ required by PVT §7 for level lowering). |
| **Local-only powers** | All | **Blocked at exact line** | Global $J_t[\mathfrak p] \simeq J_{0,c}[\mathfrak p]$ from PVT Thm 7.8 / Thm A requires $X^5 + Y^3 = Z^p$ globally. |
| **Exceptional prime $p = 7$** | Thm 1 | **Sharp threshold** | Level-$(45)$ forms with $a_{(2)}(g) = \pm 2 \equiv \mp 5 \pmod 7$ block Thm 1 Step 1. |
| **Dieudonné control $J_{0,1}$** | Thm 2(2) | **Confirms sharp mechanism** | $(p\text{-rank}, a) = (0, 2)$ at $p \equiv 4 \pmod 5$ vs $(0, 1)$ at $p \equiv 2, 3 \pmod 5$. |

---

## 5. First Unjustified Step

Every algebraic, finite-field, Hasse–Witt, Raynaud, Tate, Dieudonné, and class-field-theoretic step within these proofs is complete down to the explicit literature inputs of Section 2 (PVT `arXiv:2512.17845v1`, GMP `arXiv:2412.08804v2`, BCDF `arXiv:2205.15861`, LMFDB level-$(45)$ completeness, Raynaud 1974, Tate 1966, Jaswal `doi:10.5281/zenodo.23149237`, DDMM 2021). Exact computational checks live in `verify_three_five_p_extended.py`, and formal arithmetic/partition proofs live in `ThreeFivePExtended.lean`.
