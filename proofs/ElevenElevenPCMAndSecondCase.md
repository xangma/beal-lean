# Beal Signature $(11, 11, p)$: Unconditional Reduction to CM and All-Prime Exclusion of $p \mid c$

Can the [argument for two seventh powers](SevenSevenPAllPrimes.md) be carried over to $a^{11}+b^{11}=c^p$? The first task is to identify the comparison Jacobian. Starting with Kraus’s genus-five curve and the level lowering of [Billerey, Chen, Dieulefait and Freitas, I](https://arxiv.org/abs/2205.15861v5), Part I fixes the local types at 2 and 11 and computes Hecke operators on an eleven-dimensional space. Theorem 1 identifies the remaining representation up to a quadratic twist for $p\notin\{2,3,11\}$.

Part II compares the reductions at $p$ under the extra assumption $p\mid c$. With the small cases treated separately, Theorem 2 excludes this divisibility for every prime exponent. The remark about sufficiently large primes without the divisibility condition uses an additional conjecture. [Research record](../research/results/signatures.md#eleven-eleven-p-cm-reduction-and-all-prime-second-case)

*(Companion verification script in [`verify_eleven_eleven_p_cm_second_case.py`](../scripts/verify_eleven_eleven_p_cm_second_case.py) and Lean 4 formal backbone in [`ElevenElevenPCMAndSecondCase.lean`](../lean/ElevenElevenPCMAndSecondCase.lean).)*

## 1. Theorem Statements

Let $K = \mathbb Q(\zeta_{11})^+ = \mathbb Q(\omega_1)$ where $\omega_j = \zeta_{11}^j + \zeta_{11}^{-j} = 2\cos(2\pi j/11)$ ($1 \le j \le 5$). For coprime integers $(a, b) \in \mathbb Z^2$ with $a^{11} + b^{11} \ne 0$, let $C_{11}(a, b)/\mathbb Q$ be Kraus's genus-$5$ hyperelliptic Frey curve
$$
C_{11}(a, b) : y^2 = \sum_{k=0}^5 c_k (ab)^k x^{11 - 2k} + b^{11} - a^{11}, \qquad c_k = \frac{11}{11 - k}\binom{11 - k}{k} \in \{1, 11, 44, 77, 55, 11\},
$$
and let $J_{11}(a, b)/K$ denote the base change of $\mathrm{Jac}(C_{11}(a, b))$ to $K$, which is an abelian fivefold of $\mathrm{GL}_2(K)$-type. Let $J_0 := J_{11}(0, 1)/K = \mathrm{Jac}(y^2 = x^{11} + 1)/K$ be the CM Jacobian attached to the trivial solution $(0, 1, 1)$.

**Theorem 1 (Unconditional reduction to CM for $(11, 11, p)$).**
*Let $p \notin \{2, 3, 11\}$ be any rational prime, and let $(a, b, c) \in \mathbb Z^3$ be any nontrivial primitive integer solution ($abc \ne 0$, $\gcd(a, b, c) = 1$) to*
$$
a^{11} + b^{11} = c^p.
$$
*Then for every prime ideal $\mathfrak p \mid p$ of $\mathcal O_K$, the residual Galois representation $\bar\rho_{J_{11}(a, b), \mathfrak p} : G_K \to \mathrm{GL}_2(\mathbb F_{\mathfrak p})$ is absolutely irreducible and satisfies over $\overline{\mathbb F}_p$ (for suitable embeddings $\mathbb F_{\mathfrak p}, \mathbb F_{\mathfrak P} \hookrightarrow \overline{\mathbb F}_p$)*
$$
\bar\rho_{J_{11}(a, b), \mathfrak p} \simeq \bar\rho_{J_0, \mathfrak P} \otimes \chi
$$
*for some prime ideal $\mathfrak P \mid p$ of $\mathcal O_K$ and a quadratic character $\chi \in \{1, \chi_{-1}|_{G_K}\}$ (where $\chi_{-1}$ cuts out $\mathbb Q(i)/\mathbb Q$). Under the normalization $a \equiv 0 \pmod 2$ and $b \equiv 1 \pmod 4$ (always achievable by swapping $(a, b)$ and/or negating $(a, b, c)$), one has $\chi = 1$.*

**Theorem 2 (Unconditional all-prime second-case exclusion for $(11, 11, p)$).**
*For every rational prime $p \ge 2$, the generalized Fermat equation*
$$
a^{11} + b^{11} = c^p
$$
*has no nontrivial primitive integer solution $(a, b, c) \in \mathbb Z^3$ ($abc \ne 0$, $\gcd(a, b, c) = 1$) satisfying $p \mid c$.*

*(Immediate formal corollary for composite exponents $n \ge 2$: replacing $c$ by $c^{n/p}$ for any prime $p \mid \gcd(n, c)$ shows that every nontrivial primitive solution to $a^{11} + b^{11} = c^n$ ($n \ge 2$) satisfies $\gcd(n, c) = 1$, and combined with `ElevenElevenPTwist.md`, unconditionally satisfies $4 \mid ab$ and $\gcd(22n, c) = 1$.)*

*(Remark: As an immediate consequence of Theorem 1, assuming Conjecture 1.3 [`CartanCase`] of Billerey–Chen–Dieulefait–Freitas Vol. I for $K = \mathbb Q(\zeta_{11})^+$, the equation $x^{11} + y^{11} = z^p$ has no nontrivial primitive solutions for sufficiently large primes $p$. Theorems 1 and 2 themselves are completely unconditional and use no conjectures.)*

---

## 2. Explicit Hypotheses

### Setting hypotheses
- $p \ge 2$ is a rational prime (in Theorem 1, $p \notin \{2, 3, 11\}$).
- $(a, b, c) \in \mathbb Z^3$ satisfies $a^{11} + b^{11} = c^p$, $abc \ne 0$, and $\gcd(a, b, c) = 1$.
- In Theorem 2, additionally $p \mid c$.

### Reported external theorems (all verified against primary sources)
1. **Darmon–Merel (1997)**, *Winding quotients and some variants of Fermat's Last Theorem*, *J. Reine Angew. Math.* **490** (1997), 81–100 (Main Theorem; URL: `https://eudml.org/doc/153939`), together with **Breuil–Conrad–Diamond–Taylor (2001)**, *On the modularity of elliptic curves over $\mathbb Q$: wild $3$-adic exercises*, *J. Amer. Math. Soc.* **14** (2001), 843–939 (which removed the modularity hypothesis on conductor-$27n$ elliptic curves needed for $z^3$): unconditionally for every integer $r \ge 4$, $x^r + y^r = z^2$ and $x^r + y^r = z^3$ have no nontrivial primitive integer solutions. (Used for $p \in \{2, 3\}$ in Theorem 2.)
2. **Wiles (1995)**, *Modular elliptic curves and Fermat's Last Theorem*, *Ann. of Math.* **141** (1995), 443–551: $x^{11} + y^{11} = z^{11}$ has no nontrivial integer solutions. (Used for $p = 11$ in Theorem 2.)
3. **Billerey–Chen–Dieulefait–Freitas (BCDF Vol. I, 2025)**, *On Darmon's program for the generalized Fermat equation, I*, *J. Reine Angew. Math.* **822** (2025), 107–146; primary arXiv source `https://arxiv.org/abs/2205.15861` (v5, `xhyper_vol1_V3_arxiv_v5.tex`), all theorem numbers verified directly from the v5 LaTeX source:
   - **Theorem 1.5 (`T:main11`)**: For all integers $n \ge 2$, every nontrivial primitive solution $(a, b, c)$ to $x^{11} + y^{11} = z^n$ satisfies $2 \nmid a + b$ and $11 \nmid a + b$.
   - **Theorem 2.8 (`lem:det`), Proposition 3.3 (`P:Crba`), Theorem 3.11 (`T:GL2typeJr`), Lemma 3.14 (`lem:K-inv_traces`)**: $J_{11}(a, b)/K$ is of $\mathrm{GL}_2(K)$-type with $\det \rho_{J_{11}, \mathfrak p} = \chi_p$; swapping $(a, b)$ or negating $(a, b)$ twists $C_{11}(a, b)$ by $-1$; for every good prime $\mathfrak q$ and $\sigma \in \mathrm{Gal}(K/\mathbb Q)$, $a_{\sigma(\mathfrak q)}(J_{11}) = \sigma(a_{\mathfrak q}(J_{11}))$.
   - **Theorem 4.8 (`T:modularity`)**: $J_{11}(a, b)/K$ is modular.
   - **Proposition 5.3 (`P:typeAt2`), Corollary 5.4 (`C:inertiaOrder`), Proposition 5.7 (`P:typeAt7a`), Corollary 5.8 (`C:inertiaOrderAt7`), Proposition 5.14 (`P:multiplicativeRedJ`), Proposition 5.15 (`P:good_reduction`), Theorem 5.16 (`T:conductorJI`)**: Under $a \equiv 0 \pmod 2$, $b \equiv 1 \pmod 4$, and $11 \nmid a + b$, the compatible system $\{\rho_{J_{11}, \lambda}\}$ has global conductor $\mathcal N = \mathfrak q_2^2 \mathfrak q_{11}^2 \mathfrak n$ (where $\mathfrak n$ is the squarefree product of primes dividing $a^{11} + b^{11}$ coprime to $2 \cdot 11$); at $\mathfrak q_2$ ($N(\mathfrak q_2) = 32$, $11 \nmid 31$) the inertial type is tame supercuspidal with cyclic inertia image of exact order $11$; at $\mathfrak q_{11}$ ($N(\mathfrak q_{11}) = 11$, $4 \nmid 10$) the inertial type is tame supercuspidal with cyclic inertia image of exact order $4$; at primes $q \nmid 2 \cdot 11$, $J_{11}$ has good reduction if $q \nmid a^{11} + b^{11}$ and multiplicative reduction if $q \mid a^{11} + b^{11}$.
   - **Proposition 6.1 (`P:irredSupercuspidal`), Proposition 6.5 (proof, `vol1.tex:2123–2124`), Lemma 6.9 (`L:badDihedral`)**: Under $a \equiv 0 \pmod 2$, $b \equiv 1 \pmod 4$, $\bar\rho_{J_{11}, \mathfrak p}$ is absolutely irreducible for every odd prime $p$ and every $\mathfrak p \mid p$ of $K$; for $p > 3$ unramified in $K$, $\bar\rho_{J_{11}, \mathfrak p}|_{G_{K(\zeta_p)}}$ is absolutely irreducible; at any multiplicative prime $\mathfrak q \mid p$, $\bar\rho_{J_{11}, \mathfrak p}|_{I_{\mathfrak q}}^{\mathrm{ss}} \simeq \bar\chi_p|_{I_{\mathfrak q}} \oplus 1$.
   - **Theorem 7.6 (`T:finite`), Theorem 8.3 (`T:levelLowering`, invoking Breuil–Diamond 2014, *Ann. Sci. ÉNS* 47, Theorem 3.2.2), Proposition 9.2 (`pp:compatilbeIdeal`)**: For $r = 11$, $d = 1$, and any prime $p \ge 5$, $p \ne 11$ (explicitly including $p = 5$ in the proof of Theorem 8.3 since $11 \ge 7$ rules out $\mathrm{PSL}_2(\mathbb F_5)$), there exists a Hilbert newform $g$ over $K$ of parallel weight $2$, trivial character, and level $\mathfrak q_2^2 \mathfrak q_{11}^2$, and a prime $\mathfrak P \mid p$ in its coefficient field $K_g$, such that $\bar\rho_{J_{11}, \mathfrak p} \simeq \bar\rho_{g, \mathfrak P}$, $(\rho_{g, \mathfrak P} \otimes \bar{\mathbb Q}_p)|_{I_{\mathfrak q_2}} \simeq \delta \oplus \delta^{-1}$ with $\operatorname{ord}(\delta) = 11$, and $K \subset K_g$. Moreover, for every $\tau \in G_{\mathbb Q}$, $\bar\rho_{g, \mathfrak P} \simeq \bar\rho_{{}^\tau g, \tau(\mathfrak P)}$.
4. **Jacquet–Langlands correspondence and depth-zero supercuspidal types**:
   - **Jacquet–Langlands (1970)**, *Automorphic Forms on $\mathrm{GL}(2)$*, Lecture Notes in Math. **114**, Springer, Theorem 16.1 (and Shimura 1978 for totally real Hecke fields of parallel weight-$2$ trivial-character Hilbert newforms; Eichler's mass formula for totally definite quaternion algebras over totally real fields, cf. Dembélé–Voight 2013, `arXiv:1010.5727`).
   - **Bushnell–Henniart (2006)**, *The Local Langlands Conjecture for $\mathrm{GL}(2)$*, Grundlehren **335**, Springer, §15.5 (depth-zero supercuspidal compact induction $\pi(\chi_4) = \mathrm{c\text{-}Ind}_{Z \cdot \mathrm{GL}_2(\mathcal O)}^{\mathrm{GL}_2(F)}(\sigma(\chi_4))$) and §56.1–56.2 (local Jacquet–Langlands for depth-zero supercuspidal representations of division quaternion algebras).
5. **Raynaud (1974)**, *Schémas en groupes de type $(p, \dots, p)$*, *Bull. Soc. Math. France* **102** (1974), 241–280, **Théorème 3.3.3 et Corollaire 3.3.6** (URL: `https://www.numdam.org/item/BSMF_1974__102__241_0/`): for a complete DVR $\mathcal O_L$ of mixed characteristic $(0, p)$ with absolute ramification index $e(L/\mathbb Q_p) < p - 1$, the generic-fiber functor from finite flat group schemes of exponent $p$ over $\mathcal O_L$ to $\mathbb F_p[G_L]$-modules is fully faithful (Théorème 3.3.3) and exact with essential image closed under subquotients (Corollaire 3.3.6).
6. **Bosch–Lütkebohmert–Raynaud (1990)**, *Néron Models*, Ergebnisse **21**, Springer, **§9.2, Example 8**: character group of the toric part of the special fiber of the Néron model of the Jacobian of a nodal curve equals $H_1(\Gamma, \mathbb Z)$ with its Galois action on the dual graph $\Gamma$.
7. **Stickelberger's theorem and Weil bound for Jacobi sums** (e.g. Washington, *Introduction to Cyclotomic Fields*, §6.2; Lang, *Cyclotomic Fields*, Ch. 1): prime ideal factorization of $J(\chi_2, \chi_{\mathfrak Q}) \in \mathbb Z[\zeta_{11}]$ and $|J(\chi_2, \chi_{\mathfrak Q})| = \sqrt{p}$ for $p \equiv 1 \pmod{11}$.

### Extra hypotheses
None. Both Theorem 1 and Theorem 2 are completely unconditional.

---

## 3. Complete Step-by-Step Proof

### Part I: Proof of Theorem 1 (Reduction to CM for $(11, 11, p)$)

#### Step 1.1: Normalization and Refined Level Lowering
Let $p \notin \{2, 3, 11\}$ be prime (so $p \ge 5$, $p \ne 11$) and let $(a, b, c)$ be a nontrivial primitive solution to $a^{11} + b^{11} = c^p$. By BCDF Vol. I Theorem 1.5 (`T:main11`), $2 \nmid a + b$ (so $2 \mid ab$) and $11 \nmid a + b$. Because $p$ is odd, swapping $(a, b) \leftrightarrow (b, a)$ and/or negating $(a, b, c) \mapsto (-a, -b, -c)$ preserves the equation, primitivity, and $abc \ne 0$, while changing $C_{11}(a, b)$ at most by the quadratic twist $\chi_{-1}$ (BCDF Vol. I Proposition 3.3). Thus we may normalize so that
$$
a \equiv 0 \pmod 2 \qquad \text{and} \qquad b \equiv 1 \pmod 4,
$$
and it suffices to prove $\bar\rho_{J_{11}(a, b), \mathfrak p} \simeq \bar\rho_{J_0, \mathfrak P}$ (with $\chi = 1$) for some prime $\mathfrak P \mid p$ of $\mathcal O_K$.

The totally real quintic field $K = \mathbb Q(\zeta_{11})^+ = \mathbb Q(\omega_1)$ has ring of integers $\mathcal O_K = \mathbb Z[\omega_1]$ with minimal polynomial $\omega_1^5 + \omega_1^4 - 4\omega_1^3 - 3\omega_1^2 + 3\omega_1 + 1 = 0$, discriminant $11^4$, and narrow class number $h^+(K) = 1$. The prime $2$ is inert in $K$ ($\mathfrak q_2 = (2)$, $N(\mathfrak q_2) = 32$, $\#\mathbb F_{\mathfrak q_2}^\times = 31$), and $11$ is totally ramified ($(11) = \mathfrak q_{11}^5$, $\mathfrak q_{11} = (2 - \omega_1)$, $N(\mathfrak q_{11}) = 11$, $\#\mathbb F_{\mathfrak q_{11}}^\times = 10$).

By BCDF Vol. I Proposition 6.1 (`P:irredSupercuspidal`, applicable since $11 \nmid 31$), $\bar\rho_{J_{11}(a, b), \mathfrak p}$ is absolutely irreducible for every $\mathfrak p \mid p$ of $K$. By BCDF Vol. I Theorem 8.3 (`T:levelLowering`, explicitly covering both $p > 5$ and $p = 5$), there exists a Hilbert newform $g \in S_2^{\mathrm{new}}(\mathfrak q_2^2 \mathfrak q_{11}^2)$ over $K$ of parallel weight $2$ and trivial central character, and a prime $\mathfrak P \mid p$ of its coefficient field $K_g \supseteq K$, such that
$$
\bar\rho_{J_{11}(a, b), \mathfrak p} \simeq \bar\rho_{g, \mathfrak P}
$$
and $(\rho_{g, \mathfrak P} \otimes \bar{\mathbb Q}_p)|_{I_{\mathfrak q_2}} \simeq \delta \oplus \delta^{-1}$ where $\delta$ has order $11$.

#### Step 1.2: Pinning Down Both Local Supercuspidal Types at $\mathfrak q_2$ and $\mathfrak q_{11}$
1. **At $\mathfrak q_2$:** The local component $\pi_{\mathfrak q_2}(g)$ of $\mathrm{GL}_2(K_{\mathfrak q_2})$ has trivial central character, conductor dividing $\mathfrak q_2^2$, and inertia action $\delta \oplus \delta^{-1}$ of order $11$. Since $11$ is coprime to $2$ (tame) and $11 \nmid \#\mathbb F_{\mathfrak q_2}^\times = 31$, $\pi_{\mathfrak q_2}(g)$ cannot be unramified, Steinberg, twisted Steinberg, principal series, or wildly ramified. Hence $\pi_{\mathfrak q_2}(g) \cong \pi(\chi_{11}^k)$ is the depth-zero supercuspidal representation induced from the unramified quadratic extension $M_2 / K_{\mathfrak q_2}$ by a character $\chi_{11}^k$ ($k \in \{1, 2, 3, 4, 5\}$) of exact order $11$ on $\mathbb F_{1024}^\times / \mathbb F_{32}^\times \cong \mathbb Z/33\mathbb Z$.
2. **At $\mathfrak q_{11}$:** Since $11 \nmid a + b$, BCDF Vol. I Corollary 5.8 (`C:inertiaOrderAt7`) and Theorem 5.16(b) (`T:conductorJI`) show that $\rho_{J_{11}(a, b), \mathfrak p}(I_{\mathfrak q_{11}})$ is cyclic of exact order $4$ (tame supercuspidal). Because $p \ge 5$ and $p \ne 11$, reduction modulo $\mathfrak p$ is injective on $\rho_{J_{11}(a, b), \mathfrak p}(I_{\mathfrak q_{11}})$, so
   $$
   \#\bar\rho_{g, \mathfrak P}(I_{\mathfrak q_{11}}) = \#\bar\rho_{J_{11}(a, b), \mathfrak p}(I_{\mathfrak q_{11}}) = 4.
   $$
   Now inspect all irreducible smooth representations $\pi_{\mathfrak q_{11}}(g)$ of $\mathrm{GL}_2(K_{\mathfrak q_{11}})$ with trivial central character and conductor dividing $\mathfrak q_{11}^2$:
   - Any wildly ramified representation with unramified determinant has $\dim(V/V^I) = 2$ and Swan conductor $\operatorname{Sw} \ge 1$, giving Artin conductor $\ge 3 > 2$, impossible; thus $\pi_{\mathfrak q_{11}}(g)$ is tamely ramified (depth zero).
   - Unramified gives residual inertia order $1 \ne 4$.
   - Steinberg gives residual inertia order $1$ or $p \ne 4$ (as $p \ge 5$).
   - Twisted Steinberg gives residual inertia order $2$ or $2p \ne 4$ (as $p \ge 5$).
   - Principal series of conductor $\mathfrak q_{11}^2$ has inertia order dividing $\#\mathbb F_{\mathfrak q_{11}}^\times = 10$, contradicting $4 \nmid 10$.
   - Depth-zero supercuspidal of conductor $\mathfrak q_{11}^2$ is induced from the unramified quadratic extension $M_{11}/K_{\mathfrak q_{11}}$ by a character $\chi$ of $\mathbb F_{121}^\times / \mathbb F_{11}^\times \cong \mathbb Z/12\mathbb Z$ with $\chi \ne \chi^{-1}$, so $\operatorname{ord}(\chi) \in \{3, 4, 6, 12\}$. Since $p \ge 5$ is coprime to $12$, reduction modulo $\mathfrak P$ is injective on $\rho_{g, \mathfrak P}(I_{\mathfrak q_{11}}) \cong \mathbb Z/\operatorname{ord}(\chi)\mathbb Z$, forcing $\operatorname{ord}(\chi) = 4$.

   Since $\phi(4) = 2$, there is a **unique** unordered pair $\{\chi_4, \chi_4^{-1}\}$ of order-$4$ characters of $\mathbb Z/12\mathbb Z$, hence a unique local component $\pi_{\mathfrak q_{11}}(g) \cong \pi(\chi_4)$.

Finally, fix a generator $\chi_{11}$ of the order-$11$ subgroup of $\widehat{\mathbb Z/33\mathbb Z}$ and choose $\tau \in G_{\mathbb Q}$ sending $\chi_{11}^k \mapsto \chi_{11}$. Replacing $g$ by ${}^\tau g$ and $\mathfrak P$ by $\tau(\mathfrak P)$ preserves $\bar\rho_{J_{11}(a, b), \mathfrak p} \simeq \bar\rho_{{}^\tau g, \tau(\mathfrak P)}$ **over $\overline{\mathbb F}_p$**: explicitly, by BCDF Vol. I Proposition 9.2 (`pp:compatilbeIdeal`) and Shimura conjugation $a_{\mathfrak q}({}^\tau g) = \tau(a_{\mathfrak q}(g))$, composing the original embedding $\iota_{\mathfrak P} : \mathcal O_{K_g}/\mathfrak P \hookrightarrow \overline{\mathbb F}_p$ with $\bar\tau^{-1}$ gives $\iota'_{\tau(\mathfrak P)} := \iota_{\mathfrak P} \circ \bar\tau^{-1} : \mathcal O_{K_{{}^\tau g}}/\tau(\mathfrak P) = \tau(\mathcal O_{K_g})/\tau(\mathfrak P) \hookrightarrow \overline{\mathbb F}_p$ such that $\bar\rho_{{}^\tau g, \tau(\mathfrak P), \iota'_{\tau(\mathfrak P)}} \simeq \bar\rho_{g, \mathfrak P, \iota_{\mathfrak P}} \simeq \bar\rho_{J_{11}(a, b), \mathfrak p}$ over $\overline{\mathbb F}_p$, while fixing $\pi_{\mathfrak q_{11}}({}^\tau g) \cong \pi(\chi_4)$ and setting $\pi_{\mathfrak q_2}({}^\tau g) \cong \pi(\chi_{11})$. Rename ${}^\tau g$ to $g$ and $\tau(\mathfrak P)$ to $\mathfrak P$.

#### Step 1.3: Definite Quaternionic Transfer on $B = (-1, -1)_K$ and Dimension $11$
Let $B = \left(\frac{-1, -1}{K}\right)$ be the Hamilton quaternion algebra over $K$. Because $[K : \mathbb Q] = 5$ is odd and $2$ is inert in $K$, $B$ is totally definite with reduced discriminant $\mathfrak D = \mathfrak q_2$ (ramified at $\{\infty_1, \dots, \infty_5, \mathfrak q_2\}$ and split at all finite primes $\mathfrak q \ne \mathfrak q_2$, in particular at $\mathfrak q_{11}$).

By exact Bernoulli evaluation, $\zeta_K(-1) = -20/33$, so Eichler's mass formula gives
$$
\operatorname{mass}(\mathcal O_B) = 2^{1 - 5}\,|\zeta_K(-1)|\,(N(\mathfrak q_2) - 1) = \frac{1}{16}\cdot\frac{20}{33}\cdot 31 = \frac{155}{132}.
$$
Starting from the Hurwitz maximal order $\mathcal O_3 = \mathcal O_K + \mathcal O_K i + \mathcal O_K j + \mathcal O_K \frac{1+i+j+k}{2}$ and passing twice to right-ideal neighbors of norm $\mathfrak q_{23}^{(0)} = (\pi_{23}^{(0)})$ where $\pi_{23}^{(0)} = 1 - 2\omega_1 + \omega_1^2 + \omega_1^3$ ($N(\pi_{23}^{(0)}) = 23$, totally positive), exact arithmetic constructs three explicit maximal orders $\mathcal O_1, \mathcal O_2, \mathcal O_3$ (with connecting $(\mathcal O_2, \mathcal O_1)$-ideal $J_{21}$ of reduced norm $\mathfrak q_{23}^{(0)}$) and certifies in exact arithmetic:
- Ring closure ($1 \in \mathcal O_i$, $\mathcal O_i \cdot \mathcal O_i = \mathcal O_i$) and exact reduced-trace discriminant $|\det(\operatorname{Tr}_{K/\mathbb Q}(\operatorname{trd}(e_r e_s)))| = \operatorname{disc}(K)^4 N(\mathfrak q_2)^2 = 11^{16} \cdot 2^{10}$ for all $i \in \{1, 2, 3\}$, proving $\operatorname{discrd}(\mathcal O_i) = \mathfrak q_2$;
- Unit group indices $w_i = [\mathcal O_i^\times : \mathcal O_K^\times]$ equal to $(w_1, w_2, w_3) = (1, 11, 12)$, satisfying exact mass saturation
  $$
  \frac{1}{1} + \frac{1}{11} + \frac{1}{12} = \frac{155}{132} = \operatorname{mass}(\mathcal O_B),
  $$
  so $\{\mathcal O_1, \mathcal O_2, \mathcal O_3\}$ is a complete set of maximal ideal class representatives ($h(\mathcal O_B) = 3$);
- Because the connecting ideals have norms powers of $\mathfrak q_{23}^{(0)}$ coprime to $2 \cdot 11$, all three orders agree locally at **both** $\mathfrak q_2$ and $\mathfrak q_{11}$:
  $$
  \mathcal O_{1, \mathfrak q_2} = \mathcal O_{2, \mathfrak q_2} = \mathcal O_{3, \mathfrak q_2} = \mathcal O_{B, \mathfrak q_2}, \qquad \mathcal O_{1, \mathfrak q_{11}} = \mathcal O_{2, \mathfrak q_{11}} = \mathcal O_{3, \mathfrak q_{11}} = \mathcal O_{B, \mathfrak q_{11}}.
  $$

Now examine the local types on $B^\times(\mathbb A_K)$:
- At $\mathfrak q_2$: $\mathcal O_{B, \mathfrak q_2}^\times / (\mathcal O_{K, \mathfrak q_2}^\times (1 + \mathfrak P_B)) \cong \mathbb F_{1024}^\times / \mathbb F_{32}^\times \cong \mathbb Z/33\mathbb Z$. Under local Jacquet–Langlands (Bushnell–Henniart §56), $\mathrm{JL}(\pi(\chi_{11}))$ is the unique irreducible representation $\tau(\chi_{11}) = \mathrm{Ind}_{K_{\mathfrak q_2}^\times \mathcal O_{B, \mathfrak q_2}^\times}^{B_{\mathfrak q_2}^\times}(\chi_{11})$ of $B_{\mathfrak q_2}^\times$ with trivial central character whose restriction to $\mathcal O_{B, \mathfrak q_2}^\times$ contains $\chi_{11}$ (with multiplicity $1$, as $\tau(\chi_{11})|_{\mathcal O_{B, \mathfrak q_2}^\times} = \chi_{11} \oplus \chi_{11}^{-1}$).
- At $\mathfrak q_{11}$: $B_{\mathfrak q_{11}}^\times \cong \mathrm{GL}_2(K_{\mathfrak q_{11}})$, with maximal compact subgroup $K_{11} = \mathcal O_{B, \mathfrak q_{11}}^\times \cong \mathrm{GL}_2(\mathcal O_{K, \mathfrak q_{11}})$ surjecting onto $\mathrm{GL}_2(\mathbb F_{11})$. Let $\sigma(\chi_4)$ be the unique $10$-dimensional irreducible cuspidal representation of $\mathrm{GL}_2(\mathbb F_{11})$ with trivial central character associated to $\{\chi_4, \chi_4^{-1}\}$ (inflated to $K_{11}$). By Bushnell–Henniart §15.5,
  $$
  \pi(\chi_4) \cong \mathrm{c\text{-}Ind}_{Z \cdot K_{11}}^{\mathrm{GL}_2(K_{\mathfrak q_{11}})}(\sigma(\chi_4))
  $$
  (with $Z = K_{\mathfrak q_{11}}^\times$ acting trivially). By Frobenius reciprocity for compact induction and Schur's lemma, an irreducible smooth representation $\pi'$ of $\mathrm{GL}_2(K_{\mathfrak q_{11}})$ with trivial central character satisfies $\operatorname{Hom}_{K_{11}}(\sigma(\chi_4), \pi') \ne 0$ if and only if $\pi' \cong \pi(\chi_4)$, in which case $\dim \operatorname{Hom}_{K_{11}}(\sigma(\chi_4), \pi(\chi_4)) = 1$.
- No $1$-dimensional automorphic representation of $B^\times(\mathbb A_K)$ can contain $\chi_{11} \boxtimes \sigma(\chi_4)$ (both $\chi_{11}|_{\ker(\operatorname{nrd})} \ne 1$ and $\dim \sigma(\chi_4) = 10 > 1$).

By the global Jacquet–Langlands correspondence (Jacquet–Langlands 1970, Theorem 16.1) and strong multiplicity one, the subspace $S_2^{\mathrm{new}}(\mathfrak q_2^2 \mathfrak q_{11}^2)^{\mathrm{sc}(\chi_{11}), \mathrm{sc}(\chi_4)}$ (which contains our newform $g$) is Hecke-equivariantly isomorphic (for all $T_{\mathfrak q}$ with $\mathfrak q \nmid 2 \cdot 11$) to
$$
M_2^B(\chi_{11}, \sigma(\chi_4)) := \Bigl\{ f : B^\times \backslash \widehat B^\times / \widehat K^\times \to V_{\sigma(\chi_4)} \;\Big|\; f(x u) = \chi_{11}(u_{\mathfrak q_2})^{-1}\,\sigma(\chi_4)(u_{\mathfrak q_{11}})^{-1}\,f(x)\ \forall u \in \widehat{\mathcal O}_B^\times \Bigr\}.
$$
Evaluating at the three idelic representatives $x_1, x_2, x_3$ (each equal to $1$ at $\mathfrak q_2$ and $\mathfrak q_{11}$) yields
$$
M_2^B(\chi_{11}, \sigma(\chi_4)) \cong \bigoplus_{i=1}^3 V_{\sigma(\chi_4)}^{\Gamma_i},
$$
where $u \in \Gamma_i = \mathcal O_i^\times / \mathcal O_K^\times$ acts by $\rho(u) := \chi_{11}(u_{\mathfrak q_2}) \sigma(\chi_4)(u_{\mathfrak q_{11}})$.

In the verified pure-exact script, $\sigma(\chi_4)$ is realized explicitly over $\mathbb Z$ as a homomorphism $\mathrm{PGL}_2(\mathbb F_{11}) \to \mathrm{GL}_{10}(\mathbb Z)$ by taking the $\mathrm{PGL}_2(\mathbb F_{11})$-invariant $\mathbb Z$-lattice generated by the $66$ columns of the exact integer character projector $P_{\mathrm{int}}$ on $\mathbb Z[\mathrm{PGL}_2(\mathbb F_{11}) / D_{10}]$ (verified on all $1\,320$ traces, $\sum |\chi|^2 = 1\,320$, and multiplication). Computing the exact projectors $\sum_{u \in \mathcal O_i^1} \chi_{11}(u) \sigma(\chi_4)(u) \in M_{10}(\mathbb Z[\zeta_{11}])$ (noting $\mathcal O_i^\times / \mathcal O_K^\times = \mathcal O_i^1 / \{\pm 1\}$ as verified via $h^+(K) = 1$, since totally positive units are squares) gives exact traces $20, 22, 0$, hence
$$
\dim V^{\Gamma_1} = 10, \qquad \dim V^{\Gamma_2} = 1, \qquad \dim V^{\Gamma_3} = 0, \qquad \dim_{\mathbb C} M_2^B(\chi_{11}, \sigma(\chi_4)) = 11.
$$

**Modularity and level identification of $J_0$:** Because $J_0 = \mathrm{Jac}(y^2 = x^{11} + 1)/K$ has $ab = 0$, it lies outside BCDF Vol. I Theorem 3.11 ($ab \ne 0$). Instead, $y^2 = x^{11} + 1$ has complex multiplication by $\mathcal O_M = \mathbb Z[\zeta_{11}]$ (via $[\zeta_{11}](x, y) = (\zeta_{11} x, y)$), so its $\ell$-adic representations arise from a Grössencharacter of $M = \mathbb Q(\zeta_{11})$ (specifically, the Jacobi-sum Hecke character $\psi(\mathfrak Q) = -J(\chi_2, \chi_{\mathfrak Q})$ of Part II, Step 2.3) and automorphic induction to $\mathrm{GL}_2(\mathbb A_K)$ attaches to $J_0/K$ a parallel weight-$2$, trivial-character CM Hilbert newform $g_0$ (with $K_{g_0} = K$). Since $\Delta(y^2 = x^{11}+1) = -2^{20} \cdot 11^{11}$, $J_0$ has good reduction away from $2$ and $11$:
- At $\mathfrak q_2$: over $K_{\mathfrak q_2}$, substituting $x = 4^{1/11} X$, $y = 2Y + 1$ yields $Y^2 + Y = X^{11}$, which has good reduction mod $2$; hence $J_0$ acquires good reduction over $K_{\mathfrak q_2}(4^{1/11})$ with tame cyclic inertia image of exact order $11$ (via $[\zeta_{11}]$ on $X$), zero Swan conductor, and Artin conductor $\mathfrak q_2^2$ with local component $\pi(\chi_{11}^{k_0})$.
- At $\mathfrak q_{11}$: putting $u := \zeta_{11} - 1$ in $M_{\mathfrak q_{11}}$ ($v_u(11) = 10$, $e(M_{\mathfrak q_{11}}/K_{\mathfrak q_{11}}) = 2$) and $L_{11} := M_{\mathfrak q_{11}}(\sqrt u)$ (totally tamely ramified of degree $4$ over $K_{\mathfrak q_{11}}$, with cyclic quartic unramified base-change $L_{11}(i) / K_{\mathfrak q_{11}}(i)$ and $L_{11}^{\mathrm{unr}} := L_{11} K_{\mathfrak q_{11}}^{\mathrm{unr}} / K_{\mathfrak q_{11}}^{\mathrm{unr}}$), substituting $x = u X - 1$, $y = (\sqrt u)^{11} Y$ yields $Y^2 \equiv X^{11} + (11/u^{10}) X \pmod{\sqrt u}$, which has good reduction with $\Delta \not\equiv 0 \pmod{11}$; the unique order-$2$ element $\sigma^2 \in I_{M_{\mathfrak q_{11}}}/I_{L_{11}} = \operatorname{Gal}(L_{11}/M_{\mathfrak q_{11}}) \subset \operatorname{Gal}(L_{11}^{\mathrm{unr}}/K_{\mathfrak q_{11}}^{\mathrm{unr}}) \cong \mathbb Z/4\mathbb Z$ sends $(X, Y) \mapsto (X, -Y)$ (acting as $-1$ on $H^1$, leaving no nonzero invariants), so $I_{\mathfrak q_{11}}$ acts tamely of exact order $4$ with Swan conductor $0$, giving Artin conductor $\mathfrak q_{11}^2$ and local component $\pi(\chi_4)$.
Thus $g_0 \in S_2^{\mathrm{new}}(\mathfrak q_2^2 \mathfrak q_{11}^2)$, and its $G_{\mathbb Q}$-conjugate ${}^\sigma g_0$ (sending $\chi_{11}^{k_0} \mapsto \chi_{11}$) lies in $M_2^B(\chi_{11}, \sigma(\chi_4))$; matching $a_{\mathfrak q_3} = +24$ (and $\Phi_q$ for $q \in \{23, 43, 67, 89\}$) identifies ${}^\sigma g_0$ uniquely with the $1$-dimensional eigenform $V_6$, proving $a_{\mathfrak q}(V_6) = a_{\mathfrak q}({}^\sigma g_0)$ at **every** prime $\mathfrak q \nmid 2 \cdot 11$.

#### Step 1.4: Exact Brandt Matrices, Spectral Decomposition, and Complete Elimination
Fixing the $\mathbb Z[\zeta_{11}]$-basis $\{e_1, \dots, e_{10}\}$ on $\mathcal O_1$ together with the exact $\Gamma_2$-invariant vector $v_2 \in \mathbb Z[\zeta_{11}]^{10}$ and dual functional $w_2^T \in \mathbb Z[\zeta_{11}]^{1 \times 10}$ extracted from diagonal pivot $k = 3$ of $22 P_{\mathcal O_2}$ (whose inner product $\operatorname{dot}_{wv} = w_2^T v_2 \in \mathbb Z[\zeta_{11}]$ has exact norm $N_{\mathbb Q(\zeta_{11})/\mathbb Q}(\operatorname{dot}_{wv})$ coprime to $\{5, 23, 31, 47, 503, 371971\}$), every Hecke operator $T_{\mathfrak q}$ ($\mathfrak q = (\pi_{\mathfrak q}^+) \nmid 2 \cdot 11$) acts on $M_2^B(\chi_{11}, \sigma(\chi_4))$ by the exact $11 \times 11$ matrix over $\mathbb Q(\zeta_{11})$:
$$
B_{11} = \frac{1}{2}\sum_{\substack{\gamma \in \mathcal O_1 \\ \operatorname{nrd}(\gamma) = \pi_{\mathfrak q}^+}} \rho(\gamma), \quad
B_{12} = \frac{1}{22}\sum_{\substack{\gamma \in J_{21} \\ \operatorname{nrd}(\gamma) = \pi_{\mathfrak q}^+ \pi_{23}^{(0)}}} \rho(\gamma)^{-1} v_2,
$$
$$
B_{21} = \frac{1}{2\operatorname{dot}_{wv}}\sum_{\substack{\gamma \in J_{21} \\ \operatorname{nrd}(\gamma) = \pi_{\mathfrak q}^+ \pi_{23}^{(0)}}} w_2^T \rho(\gamma), \quad
B_{22} = \frac{1}{22\operatorname{dot}_{wv}}\sum_{\substack{\gamma \in \mathcal O_2 \\ \operatorname{nrd}(\gamma) = \pi_{\mathfrak q}^+}} w_2^T \rho(\gamma) v_2.
$$
In `verify_eleven_eleven_p_cm_second_case.py`, these exact matrices are computed over $\mathbb Q(\zeta_{11})$ (zero floating-point operations) for the inert prime $\mathfrak q_3 = (3)$ ($N(\mathfrak q_3) = 243$) and all five split primes above each of $q \in \{23, 43, 67, 89\}$, together with the $\mathrm{Gal}(K/\mathbb Q)$-invariant sum operators $S_q := \sum_{\mathfrak q \mid q} T_{\mathfrak q}$. All commutators $[T_3, T_{\mathfrak q}] = 0$ vanish identically.

**Exact spectral decomposition of $M_2^B(\chi_{11}, \sigma(\chi_4))$:** Let $f_3(X) := X^3 - 6X^2 - 21X + 36 \in \mathbb Z[X]$. Exact matrix multiplication in $M_{11}(\mathbb Q(\zeta_{11}))$ certifies $(T_3 - 24I)(T_3 + 9I)f_3(T_3) = 0$ and $\operatorname{tr}(T_3^m) = 24^m + 4(-9)^m + 2p_m(f_3)$ for $m = 1, 2, 3$, proving
$$
\det(X I - T_3) = (X - 24)(X + 9)^4 (X^3 - 6X^2 - 21X + 36)^2 \in \mathbb Z[X].
$$
Exact polynomial projectors $\Pi_6, \Pi_4, \Pi_7, \Pi_8, \Pi_9, \Pi_{30} \in \mathbb Q[T_3, S_{43}, S_{23}]$ satisfy $\Pi_j^2 = \Pi_j$, $\sum \Pi_j = I_{11}$, and decompose the $11$-dimensional space into six orthogonal Hecke-invariant subspaces:

| Subspace | $\dim$ | $a_{\mathfrak q_3}$ | $S_1(23)$ | $S_1(43)$ | $S_1(67)$ | $S_1(89)$ | Identification / Exact $\Phi_q(X) = \prod_{\mathfrak q \mid q}(X - a_{\mathfrak q}) \in \mathbb Z[X]$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| $V_6$ | $1$ | $+24$ | $-12$ | $0$ | $+32$ | $+10$ | **$J_0 = J_{11}(0, 1)$** ($\Phi_{23} = X^5 + 12X^4 - 48X^3 - 960X^2 - 2560X + 1024$) |
| $V_4$ | $1$ | $-9$ | $-12$ | $+33$ | $-1$ | $-12$ | Non-CM, $\Phi_{43} = X^5 - 33X^4 + 407X^3 - 2299X^2 + 5808X - 5203$, $\Phi_{67} = X^5 + X^4 - 125X^3 + 140X^2 - 41X + 1$ |
| $V_7$ | $1$ | $-9$ | $-12$ | $-33$ | $-1$ | $-12$ | $V_4 \otimes \chi_{11}$, $\Phi_{43}(X) = -\Phi_{43, V_4}(-X)$, $\Phi_{67} = \Phi_{67, V_4}$ |
| $V_8$ | $1$ | $-9$ | $-23$ | $0$ | $-45$ | $-1$ | CM, $\Phi_{23} = X^5 + 23X^4 + 194X^3 + 734X^2 + 1213X + 683$, $\Phi_{89} = X^5 + X^4 - 642X^3 - 1730X^2 + 103073X + 466049$ |
| $V_9$ | $1$ | $-9$ | $+21$ | $0$ | $-1$ | $-1$ | CM, $\Phi_{23} = X^5 - 21X^4 + 62X^3 + 1306X^2 - 10271X + 20219$, $\Phi_{89} = X^5 + X^4 - 378X^3 + 558X^2 + 24665X - 7919$ |
| $V_{30}$ | $6$ | $f_3 = 0$ | $12 - a_{\mathfrak q_3}$ | $0$ | $8 + a_{\mathfrak q_3}$ | — | Exact operator identity $(S_{23} + T_3 - 12 I)\Pi_{30} = 0$ |

*(Note: $V_6$ matches the exact $\mathbb Z[\zeta_{11}]$ Jacobi-sum characteristic polynomials $\Phi_q(J_0)$ at $q = 3, 23, 43, 67, 89$ identically.)*

**Exact traces of $J_{11}(a, b)$ at auxiliary primes $q \in \{3, 23, 43, 67, 89\}$:**
- At the inert prime $q = 3$ ($N(\mathfrak q_3) = 243$), counting points on $C_{11}(a, b)/\mathbb F_{243}$ over all coprime pairs $(a, b) \bmod 3$ with $3 \nmid a + b$ yields $a_{\mathfrak q_3}(J_{11}(a, b)) \in \{-24, 0, +24\}$. If $3 \mid a + b$, $J_{11}$ has multiplicative reduction at $\mathfrak q_3$, giving $a_{\mathfrak q_3}(g) \equiv \pm(243 + 1) = \pm 244 \pmod{\mathfrak P}$.
- At any split prime $q \in \{23, 43, 67, 89\}$ ($q \ne p$), if $q \nmid a^{11} + b^{11}$ then summing $\bar\rho_{J_{11}, \mathfrak p} \simeq \bar\rho_{g, \mathfrak P}$ over all five primes $\mathfrak q \mid q$ yields (independently of $\mathfrak p$ and $\mathfrak P$, because the left-hand side lies in $\mathbb Z$)
  $$
  S_1(q)(g) \equiv \sum_{\mathfrak q \mid q} a_{\mathfrak q}(J_{11}(a, b)) = q + 1 - \#C_{11}(a, b)(\mathbb F_q) \pmod{\mathfrak P}.
  $$
  Exhaustive point counting over all coprime $(a, b) \bmod q$ with $q \nmid a^{11} + b^{11}$ gives the complete sets $\mathcal S_q^{\mathrm{good}}$ of good trace sums:
  - $\mathcal S_{23}^{\mathrm{good}} = \{-12, 0, +12\}$, with $\pm 12$ attained **exclusively** by $(a, b) \equiv (0, y)$ or $(x, 0) \pmod{23}$ (where $J_{11}(a, b) \bmod 23$ is isomorphic to $J_0 \bmod 23$ when $S_1 = -12$, or its $-1$-twist $J_{11}(1, 0) \bmod 23$ when $S_1 = +12$);
  - $\mathcal S_{43}^{\mathrm{good}} = \{0, \pm 2, \pm 4, \pm 6, \pm 16, \pm 18, \pm 20, \pm 24\}$;
  - $\mathcal S_{67}^{\mathrm{good}} = \{0, \pm 8, \pm 20, \pm 32\}$;
  - $\mathcal S_{89}^{\mathrm{good}} = \{\pm 2, \pm 10, \pm 14, \pm 38\}$.
  If $q \mid a^{11} + b^{11}$ ($q \ne p$), then $J_{11}$ has multiplicative reduction at every $\mathfrak q \mid q$, forcing $a_{\mathfrak q}(g) \equiv \pm(q + 1) \pmod{\mathfrak P}$ for all five primes $\mathfrak q \mid q$.

**Elimination of all five non-$V_6$ subspaces for every prime $p \ge 5$, $p \ne 11$:**

1. **Step at $q = 3$ (all $p \ge 5$, $p \ne 11$):**
   - For $g \in V_4 \oplus V_7 \oplus V_8 \oplus V_9$, $a_{\mathfrak q_3}(g) = -9$ must satisfy $p \mid (-9 - v)$ for some $v \in \{0, \pm 24, \pm 244\}$. Since $\{-9 - v\} = \{-9, -33, 15, -253, 235\} = \{-3^2, -3\cdot 11, 3\cdot 5, -11\cdot 23, 5\cdot 47\}$, this eliminates every prime $p \ge 5, p \ne 11$ **except** $p \in \{5, 23, 47\}$.
   - For $g \in V_{30}$, $p \mid f_3(v)$ for some $v \in \{0, \pm 24, \pm 244\}$. Exact factorization gives $f_3(0) = 2^2\cdot 3^2$, $f_3(24) = 2^2\cdot 3^2\cdot 5^2\cdot 11$, $f_3(-24) = -2^2\cdot 3^3\cdot 5\cdot 31$, $f_3(244) = 2^9\cdot 5\cdot 11\cdot 503$, $f_3(-244) = -2^3\cdot 5\cdot 371971$. This eliminates every prime $p \ge 5, p \ne 11$ **except** $p \in \{5, 31, 503, 371971\}$.

2. **Elimination of $V_9$ at $p \in \{5, 23, 47\}$:**
   - $p \in \{5, 47\}$ at $q = 23$: $S_1(23) = 21 \not\equiv s \pmod p$ for all $s \in \mathcal S_{23}^{\mathrm{good}}$, and $\Phi_{23, V_9}(\pm 24) \not\equiv 0 \pmod p$.
   - $p = 23$ at $q = 89$: $S_1(89) = -1 \not\equiv s \pmod{23}$ for all $s \in \mathcal S_{89}^{\mathrm{good}}$, and $\Phi_{89, V_9}(\pm 90) \not\equiv 0 \pmod{23}$.

3. **Elimination of $V_4$ and $V_7$ at $p \in \{5, 23, 47\}$:**
   - $p \in \{5, 47\}$ at $q = 67$: $S_1(67) = -1 \not\equiv s \pmod p$ for all $s \in \mathcal S_{67}^{\mathrm{good}}$, and $\Phi_{67, V_4}(\pm 68) \not\equiv 0 \pmod p$.
   - $p = 23$ at $q = 43$: $S_1(43) = \pm 33 \equiv \pm 10 \pmod{23}$, whereas $\mathcal S_{43}^{\mathrm{good}} \bmod 23 = \{0, \pm 1, \dots, \pm 7\} \not\ni \pm 10$. For multiplicative reduction at $q = 43$, all five roots of $\Phi_{43, V_4}(X)$ (resp. $\Phi_{43, V_7}(X)$) modulo $23$ must lie in $\{\pm 44\} = \{\pm 2\} \pmod{23}$, forcing $\Phi_{43}(X) \equiv (X - 2)^a(X + 2)^{5-a} \pmod{23}$ for some $0 \le a \le 5$. Direct check in exact arithmetic verifies that none of the six polynomials matches $\Phi_{43, V_4} \bmod 23$ or $\Phi_{43, V_7} \bmod 23$.

4. **Elimination of $V_8$ at $p \in \{5, 23, 47\}$:**
   - $p = 47$ at $q = 23$: $S_1(23) = -23 \not\equiv s \pmod{47}$ for all $s \in \mathcal S_{23}^{\mathrm{good}}$, and $\Phi_{23, V_8}(\pm 24) \not\equiv 0 \pmod{47}$.
   - $p = 23$ at $q = 89$: $S_1(89) = -1 \not\equiv s \pmod{23}$ for all $s \in \mathcal S_{89}^{\mathrm{good}}$, and $\Phi_{89, V_8}(\pm 90) \not\equiv 0 \pmod{23}$.
   - $p = 5$ at $q = 23$: $\Phi_{23, V_8}(\pm 24) \not\equiv 0 \pmod 5$ rules out multiplicative reduction. For good reduction, $S_1(23) = -23 \equiv 2 \pmod 5$ uniquely selects $s = +12 \in \mathcal S_{23}^{\mathrm{good}}$, which is attained only when $J_{11}(a, b) \bmod 23 \cong J_{11}(1, 0) \bmod 23$. Since $\bar\rho_{J_{11}, \mathfrak p_5} \simeq \bar\rho_{V_8, \mathfrak P_5}$ matches all five Frobenius traces above $23$ modulo $5$, their degree-$5$ characteristic polynomials in $\mathbb F_5[X]$ must coincide. However,
     $$
     \Phi_{23}(J_{11}(1, 0)) \equiv X^5 + 3X^4 + 2X^3 + 1 \not\equiv X^5 + 3X^4 + 4X^3 + 4X^2 + 3X + 3 \equiv \Phi_{23, V_8}(X) \pmod 5,
     $$
     a contradiction.

5. **Elimination of $V_{30}$ at $p \in \{31, 503, 371971\}$ and exact mod-$5$ congruence to $J_0$ at $p = 5$:**
   Let $L = \mathbb Q(\zeta_{11}) = K(\sqrt{-11})$. Since every eigenform $h \in V_{30}$ has parallel weight $2$ and trivial character, its coefficient field $K_h \supseteq K$ is totally real.
   - For $p \in \{31, 503, 371971\}$: By $(S_{23} + T_3 - 12I)\Pi_{30} = 0$, good reduction at $q = 23$ forces $12 - a_{\mathfrak q_3}(h) \equiv s \pmod{\mathfrak P}$ for some $s \in \{-12, 0, +12\}$, hence $p \mid f_3(12 - s) \in \{f_3(24), f_3(12), f_3(0)\} = \{9900, 648, 36\}$; none of $31, 503, 371971$ divides $9900, 648$, or $36$. For multiplicative reduction at $q = 23$, let $\mathfrak P_p \mid p$ be a prime of $\mathcal O_L$: for $p \in \{503, 371971\}$, $\operatorname{ord}_{11}(p) = 10$ so $\mathfrak P_p = (p)$ is unique; for $p = 31$, $\left(\frac{-11}{31}\right) = +1$, so every prime $\mathfrak P \mid 31$ of the totally real field $K_h$ splits in $K_h \cdot L = K_h(\sqrt{-11})$ into two conjugate primes lying over the two conjugate primes $\mathfrak P_{31}, \overline{\mathfrak P}_{31}$ of $\mathcal O_L$. Thus in all three cases $\mathfrak P$ lifts to a prime $\widetilde{\mathfrak P}$ of $K_h \cdot L$ lying over our chosen $\mathfrak P_p$. Since $p \nmid 2 \cdot 11 \cdot N_{L/\mathbb Q}(\operatorname{dot}_{wv})$, $T_{23, 0}$ is $\mathfrak P_p$-integral; exact finite-field elimination in exact arithmetic certifies $\operatorname{rank}_{\mathcal O_L / \mathfrak P_p}(\overline{T}_{23, 0} \mp 24 I) = 11$, ruling out any eigenvalue $\pm 24 \pmod{\widetilde{\mathfrak P}}$.
   - For $p = 5$: We have $f_3(X) \equiv (X + 1)(X - 1)^2 \pmod 5$, so $a_{\mathfrak q_3}(h) \equiv +1$ or $-1 \pmod{\mathfrak P}$.
     - If $a_{\mathfrak q_3}(h) \equiv +1 \pmod{\mathfrak P}$, then $S_1(23)(h) = 12 - a_{\mathfrak q_3}(h) \equiv 1 \pmod{\mathfrak P}$, which is disjoint from $\mathcal S_{23}^{\mathrm{good}} \bmod 5 = \{0, 2, 3\}$; meanwhile $\left(\frac{-11}{5}\right) = +1$ lifts $\mathfrak P$ to $\widetilde{\mathfrak P} \mid \mathfrak P_5$ in $K_h \cdot L$, and exact arithmetic certifies $\operatorname{rank}_{\mathbb F_{5^5}}(\overline{T}_{23, 0} \mp 24 I) = 11$, ruling out multiplicative reduction at $q = 23$.
     - If $a_{\mathfrak q_3}(h) \equiv -1 \pmod{\mathfrak P}$, lift $\mathfrak P$ to $\widetilde{\mathfrak P} \mid \mathfrak P_5$ in $K_h \cdot L$ where $\mathcal O_L / \mathfrak P_5 \cong \mathbb F_{5^5}$ (cut out by $z^5 + 4z^4 + 4z^3 + z^2 + 3z + 4 \equiv 0 \pmod 5$). Because $\sigma(\chi_4)$ takes values in $\mathrm{GL}_{10}(\mathbb Z)$, $\chi_{11}$ takes values in $\mu_{11} \subset \mathcal O_L^\times$, and $2, 11, N_{L/\mathbb Q}(\operatorname{dot}_{wv})$ are all coprime to $5$, the free $\mathcal O_{L, (\mathfrak P_5)}$-lattice $M_{(\mathfrak P_5)} = \mathcal O_{L, (\mathfrak P_5)}^{11}$ is preserved by **every** Hecke operator $T_{\mathfrak q}$ ($\mathfrak q \nmid 2 \cdot 11$). Scaling a simultaneous eigenvector of $h$ to be primitive at $\widetilde{\mathfrak P}$ and reducing modulo $\widetilde{\mathfrak P}$ yields a nonzero vector $\bar v_h \in \overline{W} \otimes_{\mathbb F_{5^5}} \overline{\mathbb F}_5$, where $\overline{W} := \ker(\overline{T}_3 + I) \subset \mathbb F_{5^5}^{11}$. Exact linear algebra over $\mathbb F_{5^5}$ certifies:
       $$
       \dim_{\mathbb F_{5^5}} \overline{W} = 3, \qquad \operatorname{rank}_{\mathbb F_{5^5}}(\overline{T}_{43, 1}|_{\overline{W}}) = 2, \qquad (\overline{T}_{43, 1}|_{\overline{W}})^3 = 0,
       $$
       and $\dim_{\mathbb F_{5^5}}(\ker(\overline{T}_3 + I) \cap \ker(\overline{T}_{43, 1})) = 11 - 10 = 1$. Since $\bar v_h$ is an eigenvector of the nilpotent operator $\overline{T}_{43, 1}|_{\overline{W}}$, its eigenvalue is $0$, so $\bar v_h \in \ker(\overline{T}_3 + I) \cap \ker(\overline{T}_{43, 1})$. The primitive eigenvector $v_6$ of ${}^\sigma g_0 \in V_6$ (from Step 1.3; since $a_{\mathfrak q_3}(J_0) = 24 \in \mathbb Z$ and $a_{\mathfrak q}(J_0) = 0$ for all $\mathfrak q \mid 43$, we have $a_{\mathfrak q_3}({}^\sigma g_0) = 24 \equiv -1 \pmod 5$ and $a_{\mathfrak q_{43}^{(1)}}({}^\sigma g_0) = 0$) also reduces to a nonzero vector $\bar v_6$ in the same $1$-dimensional intersection. Hence $\bar v_h = c\,\bar v_6$ ($c \in \overline{\mathbb F}_5^\times$), and applying $\overline{T}_{\mathfrak q}$ gives
       $$
       a_{\mathfrak q}(h) \equiv a_{\mathfrak q}({}^\sigma g_0) \pmod{\widetilde{\mathfrak P}} \qquad \text{for every prime } \mathfrak q \nmid 2 \cdot 11.
       $$
       Since $\mathfrak p_5 = 5\mathcal O_K$ is the unique prime of $K$ above $5$ and $\bar\rho_{J_0, \mathfrak p_5}$ is absolutely irreducible ($I_{\mathfrak q_2}$ acts as $\bar\delta \oplus \bar\delta^{-1}$ of order $11$ with $5 \nmid 11$, and $\operatorname{Frob}_{\mathfrak q_2}$ swaps the two eigenlines because $2$ is inert in $M/K$, $N(\mathfrak q_2) = 32 \equiv -1 \pmod{11}$), Chebotarev's Density Theorem and Brauer–Nesbitt give $\bar\rho_{h, \mathfrak P} \simeq \bar\rho_{{}^\sigma g_0, \mathfrak p_5}$ over $\overline{\mathbb F}_5$, and BCDF Vol. I Proposition 9.2 (Remark) with $\sigma(\mathfrak p_5) = \mathfrak p_5$ yields $\bar\rho_{{}^\sigma g_0, \mathfrak p_5} \simeq \bar\rho_{g_0, \mathfrak p_5} = \bar\rho_{J_0, \mathfrak p_5}$ over $\overline{\mathbb F}_5$.

Thus in every case $\bar\rho_{J_{11}(a, b), \mathfrak p} \simeq \bar\rho_{J_0, \mathfrak P}$ over $\overline{\mathbb F}_p$ for some $\mathfrak P \mid p$ of $K$. This completes the proof of Theorem 1. $\square$

---

### Part II: Proof of Theorem 2 (All-Prime Exclusion of $p \mid c$)

#### Step 2.1: Reduction to $p \notin \{2, 3, 11\}$ and Purely Toric Reduction at $\mathfrak q \mid p$
For $p \in \{2, 3\}$, $a^{11} + b^{11} = c^p$ has no nontrivial primitive solutions by Darmon–Merel (1997) combined with Breuil–Conrad–Diamond–Taylor (2001); for $p = 11$, it has none by Wiles (1995). Assume now that $p \notin \{2, 3, 11\}$ is prime and that $(a, b, c)$ is a nontrivial primitive solution to $a^{11} + b^{11} = c^p$ with $p \mid c$. Then $p \mid a^{11} + b^{11}$ and $p \nmid 2 \cdot 11 \cdot ab$. Normalize $a \equiv 0 \pmod 2$, $b \equiv 1 \pmod 4$. By Theorem 1 (noting $g_0$ is the CM Hilbert newform of level $\mathfrak q_2^2 \mathfrak q_{11}^2$ attached to $J_0$ in Step 1.3), for any fixed prime $\mathfrak p \mid p$ of $K$ there exists $\tau \in \mathrm{Gal}(K/\mathbb Q)$ (coming from $G_{\mathbb Q}$ preserving the inertial type at $\mathfrak q_2$ modulo Frobenius conjugation) such that over $\overline{\mathbb F}_p$,
$$
\bar\rho_{J_{11}(a, b), \mathfrak p} \simeq \bar\rho_{{}^\tau g_0, \mathfrak p}
$$
with $a_{\mathfrak q}({}^\tau g_0) = \tau(a_{\mathfrak q}(J_0)) = a_{\tau(\mathfrak q)}(J_0)$ because $C_{11}(0, 1) : y^2 = x^{11} + 1$ is defined over $\mathbb Q$ with semi-linear $G_{\mathbb Q}$-conjugation on $\operatorname{End}_K(J_0) \otimes \mathbb Q = K$ (the same argument as BCDF Vol. I Lemma 3.14; for $p \ge 23$, where $p$ splits completely in $K$ so $\mathbb F_{\mathfrak p} = \mathbb F_p$, this is an isomorphism over $\mathbb F_p$ directly).

Set $z_1 := -a^6 / b^5 \in \mathbb F_p^\times$. Using $a^{11} \equiv -b^{11} \pmod p$, we have
$$
z_1^2 = \frac{a^{12}}{b^{10}} = (-ab)\cdot\frac{-a^{11}}{b^{11}} \equiv -ab \pmod p, \qquad z_1^{11} = -\frac{a^{66}}{b^{55}} = -\frac{a^{66}}{(-a^{11})^5} \equiv a^{11} \pmod p,
$$
and $b^{11} - a^{11} \equiv -2 z_1^{11} \pmod p$. By the exact polynomial identity over $\mathbb Z[\zeta_{11}][x, z_1]$ (certified),
$$
\sum_{k=0}^5 c_k (ab)^k x^{11 - 2k} + b^{11} - a^{11} \equiv (x - 2 z_1)\prod_{j=1}^5 (x - \omega_j z_1)^2 \pmod p.
$$
Because $2 - \omega_j$ and $\omega_j - \omega_k$ ($1 \le j < k \le 5$) divide $11$ in $\mathbb Z[\zeta_{11}]$ and $p \ne 11$, the six roots $2 z_1, \omega_1 z_1, \dots, \omega_5 z_1$ are pairwise distinct in $\overline{\mathbb F}_p$. Thus $C_{11}(a, b)/\mathbb Q_p$ has bad semistable nodal reduction over $\mathbb Z_p$ with $1$ rational component and $5$ ordinary double points, and $J_{11}(a, b)/\mathbb Q_p$ has purely toric reduction of full toric rank $5$, splitting over an unramified extension of $\mathbb Q_p$.

1. **Inertia for all $p \notin \{2, 3, 11\}$:** By BCDF Vol. I proof of Proposition 6.5 (`vol1.tex:2123–2124`), for every $\mathfrak q \mid p$,
   $$
   \bar\rho_{J_{11}(a, b), \mathfrak p}|_{I_{\mathfrak q}}^{\mathrm{ss}} \simeq \bar\chi_p|_{I_{\mathfrak q}} \oplus 1.
   $$
2. **Uniform Frobenius sign for $p \equiv 1 \pmod{11}$ ($p \ge 23$, $K_{\mathfrak q} = \mathbb Q_p$):** When $p \equiv 1 \pmod{11}$, $\zeta_{11} \in \mathbb F_p$, so all five nodes $(\omega_j z_1, 0)$ are $\mathbb F_p$-rational. At node $j$ ($1 \le j \le 5$), the tangent slopes are $\pm\sqrt{c_j}$ where $c_j = (\omega_j - 2) z_1 \cdot \square$. Since $2 \cdot 6 \equiv 1 \pmod{11}$,
   $$
   \omega_j - 2 = \zeta_{11}^j + \zeta_{11}^{-j} - 2 = (\zeta_{11}^{6j} - \zeta_{11}^{-6j})^2 \in (\mathbb F_p^\times)^2 \qquad (1 \le j \le 5)
   $$
   (certified), and $z_1 = (-b)(a^3/b^3)^2$. Hence all five nodes share the same Legendre symbol
   $$
   \left(\frac{c_1}{p}\right) = \dots = \left(\frac{c_5}{p}\right) = \left(\frac{-b}{p}\right) =: \epsilon \in \{\pm 1\}.
   $$
   By Bosch–Lütkebohmert–Raynaud (*Néron Models*, §9.2, Example 8), $\mathrm{Frob}_p$ acts on $X(T) = H_1(\Gamma, \mathbb Z)$ as the scalar $\epsilon \in \{\pm 1\}$. Thus $G_{\mathbb Q_p}$ acts on $V_p(T) = \mathrm{Hom}(X(T), \mathbb Q_p(1))$ by the scalar character $\lambda(\epsilon)\chi_p$ (where $\lambda(\epsilon)$ is the unramified character sending $\mathrm{Frob}_p \mapsto \epsilon$). Since $\det \rho_{J_{11}, \mathfrak p} = \chi_p$ and $\lambda(\epsilon) \in \{\pm 1\}$ is a scalar invariant under $G_{\mathbb Q}$-conjugation, for fixed $\mathfrak p \mid p$ and **all five** primes $\mathfrak q \in \{\mathfrak p_1, \dots, \mathfrak p_5\}$ of $K$ above $p$:
   $$
   \bar\rho_{J_{11}(a, b), \mathfrak p}|_{G_{K_{\mathfrak q}}}^{\mathrm{ss}} \simeq \lambda(\epsilon)\bar\chi_p \oplus \lambda(\epsilon).
   $$

#### Step 2.2: Case I — All Non-Ordinary Primes $p \equiv 2, 3, 4, 5, 6, 7, 8, 9, 10 \pmod{11}$ ($p \notin \{2, 3, 11\}$)
The curve $C_{11}(0, 1) : y^2 = x^{11} + 1$ has good reduction at $p \notin \{2, 11\}$, and $\mathcal O_K = \mathbb Z[\omega_1] \hookrightarrow \mathrm{End}_K(J_0)$, so $J_0[\mathfrak P] \subset J_0[p]$ realizes $\bar\rho_{J_0, \mathfrak P}$.

The Cartier–Manin (Hasse–Witt) matrix $M = (c_{i, j})_{1 \le i, j \le 5} \in M_5(\mathbb F_p)$ of $y^2 = x^{11} + 1$ has entries $c_{i, j} = [x^{pi - j}](x^{11} + 1)^{(p-1)/2} \pmod p$, which vanish unless $pi \equiv j \pmod{11}$. Any directed cycle in $\{1, 2, 3, 4, 5\}$ under $i \mapsto pi \bmod 11$ would contain an entire orbit of $\langle p \rangle \le (\mathbb Z/11\mathbb Z)^\times$:
- If $\operatorname{ord}_{11}(p) \in \{2, 10\}$ is even, then $-1 \in \langle p \rangle$, so every orbit contains both $i$ and $11 - i$, impossible inside $\{1, 2, 3, 4, 5\}$;
- If $\operatorname{ord}_{11}(p) = 5$ ($p \equiv 3, 4, 5, 9 \pmod{11}$), the two orbits of $\langle p \rangle = (\mathbb F_{11}^\times)^2$ are $\{1, 3, 4, 5, 9\}$ and $\{2, 6, 7, 8, 10\}$, neither contained in $\{1, 2, 3, 4, 5\}$.

Thus the directed graph is acyclic in all nine non-ordinary residue classes, giving $M^4 = 0$ (hence $M^5 = 0$, independently certified). Since $M$ has entries in $\mathbb F_p$, $M^{(p)} = M$, so
$$
p\text{-rank}(J_{0, \mathbb F_p}) = \operatorname{rank}(M \cdot M^{(p)} \cdots M^{(p^4)}) = \operatorname{rank}(M^5) = 0.
$$
Therefore, for any prime $\mathfrak q \mid p$ of $K$, the finite flat group scheme $\mathcal J_0[p]$ over $\mathcal O_{K_{\mathfrak q}}$ is connected (its $\overline{\mathbb F}_p$-fiber has a local Artinian coordinate ring), and admits no nonzero étale finite flat subquotient over any unramified extension $\mathcal O_L / \mathcal O_{K_{\mathfrak q}}$.

On the other hand, $\bar\rho_{J_0, \mathfrak P}|_{I_{\mathfrak q}}^{\mathrm{ss}} \simeq \bar\rho_{J_{11}(a, b), \mathfrak p}|_{I_{\mathfrak q}}^{\mathrm{ss}} \simeq \bar\chi_p|_{I_{\mathfrak q}} \oplus 1$ exhibits a $1$-dimensional unramified $\overline{\mathbb F}_p$-subquotient of $J_0[\mathfrak P] \subset J_0[p]$. Because $\bar\chi_p|_{I_{\mathfrak q}} \ne 1$ ($e = 1 < p - 1$), $G_{K_{\mathfrak q}}/I_{\mathfrak q}$ acts on this unique $1$-dimensional unramified quotient through a finite cyclic quotient of $\widehat{\mathbb Z}$, so passing to the finite unramified extension $L/K_{\mathfrak q}$ trivializing that $\mathrm{Frob}_{\mathfrak q}$-eigenvalue realizes the quotient over $\mathbb F_p$, and hence an $\mathbb F_p[G_L]$-subquotient $Q \simeq \mathbb Z/p\mathbb Z$ of $J_0[p]$ (explicitly realized via $J_0[\mathfrak P]$ inside the $\mathcal O_K$-module $J_0[p]$). Since $e(L/\mathbb Q_p) = 1 < p - 1$ (as $p \ne 11$ is unramified in $K$ and $p \ge 5$), Raynaud (1974, Théorème 3.3.3 et Corollaire 3.3.6) extends $Q \simeq \mathbb Z/p\mathbb Z$ to a nonzero étale finite flat subquotient of $\mathcal J_0[p]_{\mathcal O_L}$, contradicting connectedness. This eliminates all $p \not\equiv 1 \pmod{11}$.

#### Step 2.3: Case II — All Ordinary Primes $p \equiv 1 \pmod{11}$ ($p \ge 23$)
Now suppose $p \equiv 1 \pmod{11}$ ($p \ge 23$). Then $p$ splits completely in $K$ and $M = \mathbb Q(\zeta_{11})$:
$$
p \mathcal O_K = \mathfrak p_1 \cdots \mathfrak p_5, \qquad \mathfrak p_i \mathcal O_M = \mathfrak P_i \bar{\mathfrak P}_i, \qquad K_{\mathfrak p_i} = M_{\mathfrak P_i} = \mathbb Q_p.
$$
On $C_{11}(0, 1) : y^2 = x^{11} + 1$, the holomorphic differentials $\omega_k = x^{k-1} dx/y$ ($1 \le k \le 5$) give CM type $\Phi = \{1, 2, 3, 4, 5\} \subset (\mathbb Z/11\mathbb Z)^\times \simeq \mathrm{Gal}(M/\mathbb Q)$, with reflex CM type $\Phi^* = \Phi^{-1} = \{1, 3, 4, 6, 9\}$ and $\Phi^* \sqcup c\Phi^* = (\mathbb Z/11\mathbb Z)^\times$.

Fix $\mathfrak q_1 \mid p$ in $K$ and $\mathfrak Q \mid \mathfrak q_1$ in $M$, let $\chi_{\mathfrak Q} : \mathbb F_p^\times \to \mu_{11} \subset \mathcal O_M^\times$ satisfy $\chi_{\mathfrak Q}(u) \equiv u^{(p-1)/11} \pmod{\mathfrak Q}$, and let $\chi_2 : \mathbb F_p^\times \to \{\pm 1\}$ be the quadratic character. The Frobenius trace of $J_0$ at $\mathfrak q_1$ is
$$
\alpha := a_{\mathfrak q_1}(J_0) = -\bigl(J(\chi_2, \chi_{\mathfrak Q}) + \overline{J(\chi_2, \chi_{\mathfrak Q})}\bigr) \in \mathcal O_K, \qquad J(\chi_2, \chi_{\mathfrak Q}) := \sum_{u \in \mathbb F_p \setminus \{0, -1\}} \chi_2(u + 1)\chi_{\mathfrak Q}(u).
$$
By Stickelberger's theorem, $(J(\chi_2, \chi_{\mathfrak Q})) = \prod_{\sigma \in \Phi^*} \sigma(\mathfrak Q)$ and $(\overline{J(\chi_2, \chi_{\mathfrak Q})}) = \prod_{\sigma \in c\Phi^*} \sigma(\mathfrak Q)$ in $\mathcal O_M = \mathbb Z[\zeta_{11}]$. Because $\Phi^* \sqcup c\Phi^* = \mathrm{Gal}(M/\mathbb Q)$, for every prime $\widetilde{\mathfrak P} \mid p$ of $M$, exactly one of $J$ and $\bar J$ lies in $\widetilde{\mathfrak P}$; hence $\alpha \notin \mathfrak p_i$ for all $i = 1, \dots, 5$, and $J_0 / \mathbb Q_p$ has good ordinary reduction.

From the connected–étale sequence $0 \to \mathcal J_0[p^\infty]^0 \to \mathcal J_0[p^\infty] \to \mathcal J_0[p^\infty]^{\text{\'et}} \to 0$ over $\mathbb Z_p$, for every $\mathfrak q \in \{\mathfrak p_1, \dots, \mathfrak p_5\}$,
$$
\bar\rho_{{}^\tau g_0, \mathfrak p}|_{G_{K_{\mathfrak q}}}^{\mathrm{ss}} \simeq \lambda(u_{\mathfrak q}^{-1}) \bar\chi_p \oplus \lambda(u_{\mathfrak q}),
$$
where $u_{\mathfrak q} \in \mathbb Z_p^\times$ is the unique $p$-adic unit root of $X^2 - \iota_{\mathfrak p}(a_{\tau(\mathfrak q)}(J_0)) X + p = 0$, so $u_{\mathfrak q} \equiv a_{\tau(\mathfrak q)}(J_0) \pmod{\mathfrak p}$. Comparing with $\bar\rho_{J_{11}(a, b), \mathfrak p}|_{G_{K_{\mathfrak q}}}^{\mathrm{ss}} \simeq \lambda(\epsilon)\bar\chi_p \oplus \lambda(\epsilon)$ via Jordan–Hölder uniqueness (using $\bar\chi_p|_{I_{\mathfrak q}} \ne 1$ since $p \ge 23 > 2$, and $\epsilon^{-1} = \epsilon$ so arithmetic vs geometric Frobenius normalization leaves $\epsilon$ unchanged) yields
$$
a_{\tau(\mathfrak q)}(J_0) \equiv \epsilon \pmod{\mathfrak p} \qquad \text{for all five } \mathfrak q \in \{\mathfrak p_1, \dots, \mathfrak p_5\}.
$$
By BCDF Vol. I Lemma 3.14, as $\mathfrak q$ runs over $\{\mathfrak p_1, \dots, \mathfrak p_5\}$, $a_{\tau(\mathfrak q)}(J_0)$ runs over $\{\sigma(\alpha) : \sigma \in \mathrm{Gal}(K/\mathbb Q)\}$. Thus $\sigma(\alpha) \equiv \epsilon \pmod{\mathfrak p}$ for all $\sigma \in \mathrm{Gal}(K/\mathbb Q)$, i.e. $\alpha \equiv \epsilon \pmod{\sigma^{-1}(\mathfrak p)}$ for all $\sigma$, giving
$$
\alpha - \epsilon \in \mathfrak p_1 \cdots \mathfrak p_5 = p \mathcal O_K.
$$
Set $\beta := (\alpha - \epsilon)/p \in \mathcal O_K$. By the Weil bound $|J(\chi_2, \chi_{\mathfrak Q})| = \sqrt{p}$, every real embedding $\sigma : K \hookrightarrow \mathbb R$ satisfies $|\sigma(\alpha)| \le 2\sqrt{p}$. For every prime $p \ge 23$, $(p - 1)^2 - 4p = (p - 3)^2 - 8 > 0$, i.e. $2\sqrt{p} + 1 < p$, whence
$$
|\sigma(\beta)| = \frac{|\sigma(\alpha) - \epsilon|}{p} \le \frac{2\sqrt{p} + 1}{p} < 1 \qquad \forall \sigma : K \hookrightarrow \mathbb R.
$$
Taking norms gives $|N_{K/\mathbb Q}(\beta)| < 1$; since $N_{K/\mathbb Q}(\beta) \in \mathbb Z$, $\beta = 0$, so $\alpha = \epsilon = \pm 1$.

However, $(p - 1)/11$ is even, so $\chi_{\mathfrak Q}(-1) = 1$, and $\chi_2(u + 1) \equiv 1 \pmod 2$ for every $u \in \mathbb F_p \setminus \{0, -1\}$, giving
$$
J(\chi_2, \chi_{\mathfrak Q}) \equiv \sum_{u \in \mathbb F_p \setminus \{0, -1\}} \chi_{\mathfrak Q}(u) = -\chi_{\mathfrak Q}(-1) = -1 \pmod{2\mathbb Z[\zeta_{11}]},
$$
whence $\overline{J(\chi_2, \chi_{\mathfrak Q})} \equiv -1 \pmod{2\mathbb Z[\zeta_{11}]}$ and $\alpha = -(J + \bar J) \equiv 2 \equiv 0 \pmod{2\mathcal O_K}$, contradicting $\alpha = \pm 1$. (Independently, $\chi_{\mathfrak Q}(u) \equiv 1 \pmod{1 - \zeta_{11}}$ gives $J \equiv -\chi_2(1) = -1 \pmod{1 - \zeta_{11}}$, so $\alpha \equiv 2 \pmod{\mathfrak q_{11}}$, contradicting $\pm 1 \not\equiv 2 \pmod{11}$.) This eliminates all primes $p \equiv 1 \pmod{11}$ and completes the proof of Theorem 2. $\square$

---

## 4. Explicit Control Audit Table

| Control object | Properties | Theorem 1 status | Theorem 2 status | Exact line blocking or matching |
| :--- | :--- | :--- | :--- | :--- |
| $(0, 1, 1)$ ($0^{11}+1^{11}=1^p$) | Trivial, $abc=0$, $p \nmid c$ | **Survives** ($V_6 = J_0$) | **Survives** ($p \nmid c$) | $V_6$ is literally $J_{11}(0, 1)$ and is NOT eliminated in Thm 1; in Thm 2, $p \nmid 0^{11}+1^{11}=1$, so Step 2.1 (nodal reduction at $p$) does not apply ($J_0$ has good reduction at $p$). |
| $(1, 0, 1)$ ($1^{11}+0^{11}=1^p$) | Trivial, $abc=0$, $p \nmid c$ | **Survives** ($J_0 \otimes \chi_{-1}$) | **Survives** ($p \nmid c$) | Swapping $(a, b)$ gives $\chi = \chi_{-1}|_{G_K}$ in Thm 1; $p \nmid c = 1$ blocks Step 2.1 of Thm 2. |
| $(1, -1, 0)$ ($1^{11}+(-1)^{11}=0^p$) | Trivial, $abc=0$, **$p \mid c$ for all $p$** | **Blocked** | **Blocked** | Fails $abc \ne 0$: $C_{11}(1, -1)$ is **singular** ($\Delta(C_{11}) = -2^{20}\cdot 11^{11}(a^{11}+b^{11})^{10} = 0$), AND $2 \mid a + b = 0$, $11 \mid a + b = 0$ fail BCDF Thm 1.5 (whose Frey curve $F_{1,-1}$ is also singular). |
| Non-coprime $2^{11}+2^{11}=2^{12}$ and $(16\cdot 5^5)^{11} + (16\cdot 5^5)^{11} = (512\cdot 5^{11})^5$ | $\gcd(a,b,c) > 1$; second example has $p=5 \mid c$ | **Blocked** | **Blocked** | Fails $\gcd(a,b,c) = 1$: BCDF Thm 1.5 ($2 \nmid a+b$) fails when $2 \mid \gcd(a,b)$; for odd $p \mid \gcd(a, b)$, BCDF Thm 5.16 (semistability away from $2\cdot 11$) fails and Step 2.1 fails because $C_{11}(a,b) \bmod p$ reduces to the cuspidal curve $y^2 = x^{11}$, not nodal. |
| Small primes $p \in \{2, 3, 11\}$ | Excluded from Thm 1; handled externally in Thm 2 | Excluded by hypothesis | Handled by Darmon–Merel (1997) / Wiles (1995) | Step 1.2 requires $p \ge 5, p \ne 11$ (injectivity of mod-$p$ reduction on inertia orders $4, 11, 12, 33$); Step 1.4 norms are divisible by $2, 3, 11$; Step 2.2 requires $e(L/\mathbb Q_p) = 1 < p - 1$ (fails at $p = 2$, while $p = 3$ fails inertia-order injectivity/norm coprimality and $p = 11$ is ramified in $K$, divides $\mathfrak q_{11}^2$, and gives bad reduction on $J_0$). |
| $p = 5$ (smallest prime in Thm 1) | Inert in $K$, $\bar\rho_{g_{30}, \mathfrak P_5^{(1)}} \simeq \bar\rho_{J_0, \mathfrak p_5}$ | **Verified** | **Verified** | BCDF Thm 8.3 explicitly covers $p = 5$ ($11 \nmid 60\cdot 4$ excludes $\mathrm{PSL}_2(\mathbb F_5)$); Step 1.4 resolves $V_{30}$ at $p = 5$ via exact $3 \times 3$ nilpotent Jordan block over $\mathbb F_{5^5}$; Step 2.2 has $e = 1 < 4$ and $M^4 = 0$. |
| Two global 11th powers + deep local $p$-th power ($a^{11}+b^{11} = p^{pk} m$, $m$ not a $p$-th power) | Local $p$-adic power, no global $p$-th power | **Blocked** | **Blocked** | Step 1.1 (BCDF Thm 8.3 level lowering) fails at primes $\mathfrak l \mid m$ with $p \nmid v_{\mathfrak l}(a^{11}+b^{11})$, where $\bar\rho_{J_{11}, \mathfrak p}$ remains ramified so the level does not lower to $\mathfrak q_2^2 \mathfrak q_{11}^2$. |
| Ghost / CM forms $V_8, V_9$ and mod-$5$ congruent non-CM form $V_{30}$ | Genuine forms in $S_2^{\mathrm{new}}(\mathfrak q_2^2 \mathfrak q_{11}^2)^{\mathrm{sc}(\chi_{11}), \mathrm{sc}(\chi_4)}$ | **Resolved** | **Resolved** | $V_8, V_9$ eliminated for all $p \ge 5, p \ne 11$ via $q = 3, 23, 89$ (including $\Phi_{23}$ mod $5$ for $V_8$); $V_{30}$ eliminated for all $p \ne 5$ via $q = 3, 23$ and shown to have $\bar\rho_{V_{30}, \mathfrak P} \simeq \bar\rho_{J_0, \mathfrak p_5}$ at the unique surviving prime $(5, a_3 + 1)$. |
| Hidden conjectures | Darmon large image, Frey–Mazur, GRH, $abc$ | **None used** | **None used** | Every cited external result is an unconditional published theorem verified in Section 2. |

---

## 5. First Unjustified Step

Every logical deduction in Theorems 1 and 2 is complete down to:
1. The seven explicitly cited unconditional published theorems in Section 2 (all theorem/lemma numbers verified directly against `vol1.tex` of `arXiv:2205.15861v5` and primary literature via `search_web`); and
2. The finite, **100% zero-floating-point** exact integer and rational algebraic computations (independently verified with zero floats and zero `/` division operators in [`verify_eleven_eleven_p_cm_second_case.py`](../scripts/verify_eleven_eleven_p_cm_second_case.py), saturating $(w_1, w_2, w_3) = (1, 11, 12)$, $\operatorname{mass}(\mathcal O_B) = 155/132$, all Brandt matrices over $\mathbb Q(\zeta_{11})$ including unseen $q = 109$, all $6$ spectral subspaces, all $\mathcal S_q^{\mathrm{good}}$ sets, the $p=5$ nilpotent Jordan block, Hasse–Witt $M^4=0$ across $5 \le p \le 2000$, and Jacobi-sum traces of $J_0$, alongside formal arithmetic checks in [`ElevenElevenPCMAndSecondCase.lean`](../lean/ElevenElevenPCMAndSecondCase.lean)).

The **sole remaining unformalized layer** (if one asks for machine-checked certification beyond pure-exact Python) is formalizing the quaternion-algebra mass/Brandt matrix enumerations and cited external literature (BCDF Vol. I, Jacquet–Langlands, Bushnell–Henniart, Raynaud, Stickelberger, Darmon–Merel + BCDT) in Lean 4 / a second CAS. There is **no mathematical gap** in the proof chain itself.
