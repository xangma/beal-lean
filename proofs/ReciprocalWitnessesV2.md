# Complete Elimination of the 52 Reciprocal-Witness Equations and Off-Diagonal Reciprocal Witnesses for $H \le R^5$

## 1. Exact Quantified Theorem Statements

**Theorem A (Elimination of all 52 reciprocal-witness equations).**
Let $p \in \{5, 7\}$, let $i, j \in \{1, \dots, p - 1\}$, and let $k \in \{1, \dots, p - 1\}$ be the unique residue satisfying $k \equiv 2j \pmod p$. There exist no integers $A, B, C \in \mathbb{Z}$ satisfying all of:
1. $ABC \ne 0$,
2. $\gcd(A, p^i B, 2^j 3^k C) = 1$,
3. $v_2(2^j 3^k C^p) = j + p v_2(C) \ge 5$, and
4. $A^p + p^i B^p = 2^j 3^k C^p$.

Moreover, the dyadic threshold $v_2(2^j 3^k C^p) \ge 5$ is sharp across this 52-equation family: $(-1)^7 + 7^2 \cdot 1^7 = 2^4 \cdot 3^1 \cdot 1^7$ (at $(p, i, j, k) = (7, 2, 4, 1)$, $v_2 = 4$) and $(-1)^5 + 5^2 \cdot 1^5 = 2^3 \cdot 3^1 \cdot 1^5$ (at $(p, i, j, k) = (5, 2, 3, 1)$, $v_2 = 3$) satisfy (1), (2), and (4).

**Corollary B (All-height off-diagonal reciprocal witnesses for $H \le R^5$, stacking Theorem A on `ReciprocalWitnesses.md`).**
Assuming the reduction established in `ReciprocalWitnesses.md` (lines 12–80) and its cited inputs, let $X + Y = H$ be a primitive positive equality in three nonunit integer powers, with each reduced exponent label independently $4$ or an odd prime, and put $R = \operatorname{rad}(XYH)$. If $H \le R^5$, then there exist distinct terms $U, V \in \{X, Y, H\}$, actual reduced labels $p, e$ on $U, V$ respectively with $p \ge 5$ prime, and primes $\ell \mid V$ and $q \mid U$ such that
$$
\ell, q \ge 5, \qquad \ell \ne p, \qquad p \nmid v_\ell(V), \qquad e \nmid v_q(U).
$$

---

## 2. Explicit Hypotheses

### Setting hypotheses (Theorem A)
- $p \in \{5, 7\}$, $i, j, k \in \{1, \dots, p-1\}$ with $k \equiv 2j \pmod p$ (giving $4^2 + 6^2 = 52$ coefficient triples).
- $A, B, C \in \mathbb{Z}$ with $ABC \ne 0$, $\gcd(A, p^i B, 2^j 3^k C) = 1$, and $n_2 := v_2(2^j 3^k C^p) = j + p v_2(C) \ge 5$.

### Setting hypotheses (Corollary B)
- $X, Y, H \in \mathbb{Z}_{>1}$ with $X + Y = H$, $\gcd(X, Y, H) = 1$, each term a perfect $4$th or odd-prime power, and $H \le \operatorname{rad}(XYH)^5$.

### Reported external theorems (all verified against primary sources)
1. **Semistable modularity:** A. Wiles, *Modular elliptic curves and Fermat's Last Theorem*, Ann. of Math. (2) **141** (1995), no. 3, 443–551 (`https://annals.math.princeton.edu/1995/141-3/p01`), Main Theorem, and R. Taylor and A. Wiles, *Ring-theoretic properties of certain Hecke algebras*, Ann. of Math. (2) **141** (1995), no. 3, 553–572 (`https://annals.math.princeton.edu/1995/141-3/p02`). Every semistable elliptic curve over $\mathbb{Q}$ is modular.
2. **Level lowering (including $p \parallel N$):** A. Wiles, *Modular elliptic curves and Fermat's Last Theorem*, Ann. of Math. (2) **141** (1995), **Theorem 2.14**, pp. 503–504. If $\rho_0 : G_\mathbb{Q} \to \mathrm{GL}_2(k)$ is modular, odd, irreducible (condition `(1.1)`, p. 456; and irreducible over $\mathbb{Q}(\sqrt{(-1)^{(p-1)/2}p})$), $p > 3$, and of Selmer/ordinary deformation type $\mathcal{D} = (\mathrm{Se}, \Sigma, \mathcal{O}, \mathcal{M})$ (ordinary at $p$ with distinct characters $\chi_1 \ne \chi_2$ and unramified $\chi_2$), then for any finite prime set $\Sigma$ containing $p$ and all primes dividing $N(\rho_0)$ with $\mathcal{M} = \emptyset$, there exists a weight-2 newform $f$ and a prime $\lambda \mid p$ of $\mathcal{O}_f$ such that $\bar\rho_{f,\lambda} \simeq \rho_0$ over $\overline{\mathbb{F}}_p$, with nebentypus $\chi_f$ of order prime to $p$ and level $M$ dividing $N(\rho_0) p^{\delta(\rho_0)}$, where $N(\rho_0)$ is the prime-to-$p$ Artin conductor of $\rho_0$ and $\delta(\rho_0) \in \{0, 1\}$ ($\delta(\rho_0) = 1$ when $\rho_0|_{D_p}$ is not finite flat over $\mathbb{Z}_p$).
3. **Rational cyclic isogeny degrees:** B. Mazur, *Rational isogenies of prime degree*, Invent. Math. **44** (1978), 129–162, and M. A. Kenku, *On the number of $\mathbb{Q}$-isomorphism classes of elliptic curves in each $\mathbb{Q}$-isogeny class*, J. Number Theory **15** (1982), no. 2, 199–202 (also summarized in G. Chiloyan and Á. Lozano-Robledo, *A classification of isogeny-torsion graphs of $\mathbb{Q}$-isogeny classes of elliptic curves*, Trans. London Math. Soc., `https://doi.org/10.1112/tlm3.12024`). An elliptic curve over $\mathbb{Q}$ admits a $\mathbb{Q}$-rational cyclic $m$-isogeny if and only if $m \in \{1, \dots, 19, 21, 25, 27, 37, 43, 67, 163\}$; in particular, $m \notin \{20, 28\}$.
4. **Subgroups of $\mathrm{GL}_2(\mathbb{F}_p)$ of order divisible by $p$:** J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. **15** (1972), **Proposition 15**, p. 280. Any subgroup $G \subseteq \mathrm{GL}_2(\mathbb{F}_p)$ with $p \mid |G|$ is either contained in a Borel subgroup or contains $\mathrm{SL}_2(\mathbb{F}_p)$.
5. **Genus and old/new decomposition of $S_2(\Gamma_0(N))$:** G. Shimura, *Introduction to the Arithmetic Theory of Automorphic Functions* (1971), Propositions 1.40, 1.43, and Theorem 2.24 ($\dim_\mathbb{C} S_2(\Gamma_0(N)) = g(X_0(N))$ and exact formula for $g(X_0(N))$); F. Diamond and J. Shurman, *A First Course in Modular Forms*, GTM 228 (2005), **Theorem 5.8.3** (and A. O. L. Atkin and J. Lehner, *Hecke operators on $\Gamma_0(m)$*, Math. Ann. **185** (1970), 134–160, Theorem 5): $S_2(\Gamma_0(N)) = \bigoplus_{M \mid N} \bigoplus_{d \mid (N/M)} \alpha_d(S_2^{\text{new}}(\Gamma_0(M)))$.
6. **Tate curve uniformization and Weil pairing at multiplicative primes:** J. H. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, GTM 151 (1994), Ch. V, §3–5 (**Theorem 5.3**) for Tate uniformization $E_q \cong \mathbb{G}_m / q^\mathbb{Z}$; and A. Kraus and J. Oesterlé, *Sur une question de B. Mazur*, Math. Ann. **293** (1992), 259–275 (**Proposition 2**) for the universal Tate-curve Weil pairing sign $\epsilon \in \{+1, -1\}$ and $d(\phi) \equiv (n_F/n_E) \delta^2 \pmod p$ (cf. also N. Freitas and A. Kraus, Mem. Amer. Math. Soc. **277** (2022), no. 1361, `https://arxiv.org/abs/1607.01218`).
7. **For Corollary B only (reduction of $H \le R^5$ failure to the 52 equations):** Repository result in `ReciprocalWitnesses.md` (lines 12–80, with `ReciprocalWitnesses.lean`) and its linked repository inputs (including `FullConjecture.md`, `BoundedRadicalQuality.md`, `FreyDivisionFields.md`, `PairedMultiplicities.md`, `MixedPowerAssignments.md`, `ReciprocalRadical.md`, `DiagonalFreyPrime.md`, `FreyWitnessFrobenius.md`), which themselves rely on: Sikora's CCR computational search (`arXiv:2410.21552`, 2024, $M_3 = 2^{80}$ for $\min \le 113$), Matschke's `s-unit.sage` filtered database of $\mathrm{rad}(abc) < 10^7$ alongside von Känel–Matschke (`arXiv:1605.06079`, *Memoirs AMS* 2023, explicit $abc$ verification for $\max(a,b,c) \le 10^7$) as recorded in `FullConjecture.md`, Darmon–Merel (1997, Main Theorem (2)–(3)), Breuil–Conrad–Diamond–Taylor (2001), Chen–Siksek (2009, *J. Algebra* **322**, 638–656: Theorem 1 covering $d \equiv 2, 3 \pmod 5$ such as $p = 13$, and Theorem 2 covering density $0.681$ primes for $a^3 + b^3 = c^p$; together with Bruin 2000 for $p = 11$), Siksek–Stoll (2012, Theorem 1.1), Poonen–Schaefer–Stoll (2007, Theorem 1.1), Poonen (1998, Theorems 1–2), Bennett–Ellenberg–Ng (2010, Theorem 1), and Bennett (2021).

### Extra hypotheses
- **Theorem A:** None. Completely unconditional on peer-reviewed published theorems (no GRH, no $abc$, no Darmon Large Image Conjecture, no Frey–Mazur).
- **Corollary B:** Stacks Theorem A onto `ReciprocalWitnesses.md` (lines 12–80); thus contingent on `ReciprocalWitnesses.md`, its cited repository prerequisites, and Sikora's 2024 computational bound (`arXiv:2410.21552`).

---

## 3. Complete Step-by-Step Proof

### Proof of Theorem A

Suppose for contradiction that $(A, B, C) \in \mathbb{Z}^3$ satisfies (1)–(4) for some $p \in \{5, 7\}$ and $i, j, k \in \{1, \dots, p - 1\}$ with $k \equiv 2j \pmod p$.

#### Step 1. Pairwise coprimality and normalized Frey–Hellegouarch curve
Since $A^p + p^i B^p = 2^j 3^k C^p$, any prime dividing two of the three terms $A^p$, $p^i B^p$, $2^j 3^k C^p$ must divide the third, hence divides $\gcd(A^p, p^i B^p, 2^j 3^k C^p)$. Because $i, j, k \ge 1$, a prime divides one of $A^p, p^i B^p, 2^j 3^k C^p$ if and only if it divides $A, p^i B, 2^j 3^k C$ respectively. Thus $\gcd(A, p^i B, 2^j 3^k C) = 1$ implies that the three nonzero terms $A^p, p^i B^p, 2^j 3^k C^p$ are pairwise coprime; in particular $\gcd(A, 6p) = 1$, $\gcd(B, 6) = 1$, $\gcd(C, p) = 1$, and $A, B, C$ are pairwise coprime.

Write
$$
n_2 := v_2(2^j 3^k C^p) = j + p v_2(C) \ge 5, \qquad
n_3 := v_3(2^j 3^k C^p) = k + p v_3(C), \qquad
n_p := v_p(p^i B^p) = i + p v_p(B).
$$
Since $A$ is odd, there is a unique sign $\sigma \in \{+1, -1\}$ such that $\sigma A^p \equiv -1 \pmod 4$. Set
$$
a := \sigma A^p, \qquad b := -\sigma 2^j 3^k C^p, \qquad c := \sigma p^i B^p.
$$
Then $a, b, c$ are nonzero pairwise coprime integers satisfying $a + b + c = 0$, $a \equiv -1 \pmod 4$, and $32 \mid b$ (as $n_2 \ge 5$).

Define the Frey–Hellegouarch elliptic curve over $\mathbb{Q}$:
$$
E : y^2 = x(x - a)(x + b) = x^3 + (b - a) x^2 - ab x.
$$
Its standard Weierstrass invariants are
$$
c_4(E) = 16(a^2 + ab + b^2), \qquad \Delta(E) = 16 a^2 b^2 (a + b)^2 = 16 (abc)^2.
$$

#### Step 2. Local models, semistability, and minimal discriminant valuations
- **At every odd prime $\ell$:** If $\ell \mid abc$, pairwise coprimality implies $\ell$ divides exactly one of $a, b, c = -(a + b)$, so $a^2 + ab + b^2$ reduces modulo $\ell$ to $b^2$, $a^2$, or $a^2$ respectively, hence is nonzero modulo $\ell$. Thus $v_\ell(c_4(E)) = 0$. Therefore the model $E$ is minimal at every odd prime $\ell$; $E$ has good reduction if $\ell \nmid abc$ and multiplicative reduction if $\ell \mid abc$, with minimal discriminant valuation
  $$
  v_\ell(\Delta_{\min}(E)) = 2 v_\ell(abc).
  $$
  Specifically:
  - $v_3(\Delta_{\min}(E)) = 2 n_3 \equiv 2k \equiv 4j \not\equiv 0 \pmod p$ (since $1 \le k \le p - 1$),
  - $v_p(\Delta_{\min}(E)) = 2 n_p \equiv 2i \not\equiv 0 \pmod p$ (since $1 \le i \le p - 1$),
  - $v_\ell(\Delta_{\min}(E)) = 2p v_\ell(ABC) \equiv 0 \pmod p$ for every prime $\ell \mid ABC$ with $\ell \notin \{2, 3, p\}$.
- **At $\ell = 2$:** Since $a \equiv -1 \pmod 4$ and $16 \mid b$, we have $4 \mid (b - a - 1)$ and $16 \mid ab$. Substituting $x = 4X$, $y = 8Y + 4X$ gives the integral Weierstrass model
  $$
  E' : Y^2 + XY = X^3 + \frac{b - a - 1}{4} X^2 - \frac{ab}{16} X,
  $$
  with invariants
  $$
  c_4(E') = \frac{c_4(E)}{2^4} = a^2 + ab + b^2 \equiv 1 \pmod 2, \qquad
  \Delta(E') = \frac{\Delta(E)}{2^{12}} = \frac{(abc)^2}{2^8}.
  $$
  Because $c_4(E')$ is odd, $E'$ is minimal at $2$. Because $n_2 = v_2(b) \ge 5$,
  $$
  v_2(\Delta_{\min}(E)) = 2(n_2 - 4) \ge 2 > 0.
  $$
  Hence $E$ has **multiplicative reduction at $2$** (this is the exact point where $n_2 \ge 5$ is used).

Consequently, $E$ is **semistable everywhere**, with conductor $N(E) = \operatorname{rad}(abc)$.

#### Step 3. Absolute irreducibility and surjectivity of $\bar\rho_{E, p}$
Let $\bar\rho_{E, p} : G_\mathbb{Q} \to \mathrm{GL}(E[p]) \cong \mathrm{GL}_2(\mathbb{F}_p)$ be the mod-$p$ Galois representation of $E$.
1. Suppose $\bar\rho_{E, p}$ were reducible over $\overline{\mathbb{F}}_p$, leaving a $1$-dimensional subspace $L \subset E[p] \otimes_{\mathbb{F}_p} \overline{\mathbb{F}}_p$ invariant. Complex conjugation $c \in G_\mathbb{Q}$ satisfies $c^2 = 1$ and $\det \bar\rho_{E, p}(c) = \chi_p(c) = -1$, so its eigenvalues on $E[p]$ are $+1$ and $-1$, which are distinct (since $p \ge 5 > 2$) and lie in $\mathbb{F}_p$. As $L$ is $c$-invariant, $L$ must be one of the two eigenspaces of $c$, hence is already defined over $\mathbb{F}_p$. Thus $E$ admits a $\mathbb{Q}$-rational cyclic subgroup $C_p \subset E[p]$ of order $p$.
2. The curve $E$ has full rational $2$-torsion $E(\mathbb{Q})[2] = \{\mathcal{O}, P_1, P_2, P_3\}$ with $P_1 = (0, 0)$, $P_2 = (a, 0)$, $P_3 = (-b, 0)$. Let $\phi_1 : E \to E_1 := E / \langle P_1 \rangle$ and $\phi_2 : E \to E_2 := E / \langle P_2 \rangle$ be the corresponding $\mathbb{Q}$-rational $2$-isogenies, and let $\hat\phi_1 : E_1 \to E$ be the dual isogeny of $\phi_1$. Then $\psi := \phi_2 \circ \hat\phi_1 : E_1 \to E_2$ is a $\mathbb{Q}$-rational $4$-isogeny. Any $Q \in \ker(\psi)$ with $\hat\phi_1(Q) = P_2$ satisfies $2Q = \phi_1(\hat\phi_1(Q)) = \phi_1(P_2) \ne \mathcal{O}$ (as $P_2 \notin \langle P_1 \rangle = \ker(\phi_1)$), so $Q$ has exact order $4$ and $\ker(\psi) \cong \mathbb{Z}/4\mathbb{Z}$ is cyclic. Since $\gcd(4, p) = 1$, $\ker(\psi) \oplus \phi_1(C_p)$ is a $\mathbb{Q}$-rational cyclic subgroup of $E_1$ of order $4p \in \{20, 28\}$, contradicting the Mazur–Kenku classification of rational cyclic isogeny degrees (Reported Theorem 3).
3. Therefore $\bar\rho_{E, p}$ is **absolutely irreducible**. Moreover, at $\ell = 3 \ne p$, $E$ has multiplicative reduction with $p \nmid v_3(\Delta_{\min}(E))$. By Tate uniformization over the unramified quadratic extension $K_3/\mathbb{Q}_3$ (Silverman, Ch. V, Theorem 5.3), inertia $I_3 \subset G_{K_3}$ acts on $E[p]$ via a nontrivial unipotent matrix of order $p$, so $p \mid |\operatorname{im}(\bar\rho_{E, p})|$. By Serre (1972), Proposition 15 (Reported Theorem 4), $\mathrm{SL}_2(\mathbb{F}_p) \subseteq \operatorname{im}(\bar\rho_{E, p})$. Since $\det \bar\rho_{E, p} = \chi_p : G_\mathbb{Q} \to \mathbb{F}_p^\times$ is surjective, $\operatorname{im}(\bar\rho_{E, p}) = \mathrm{GL}_2(\mathbb{F}_p)$.

#### Step 4. Modularity, level lowering, and exact identification $E[p] \cong F_N[p]$
1. Since $E$ is semistable, $E$ is modular by Wiles (1995) and Taylor–Wiles (1995) (Reported Theorem 1), hence $\bar\rho_{E, p}$ is modular.
2. **Prime-to-$p$ Artin conductor $N(\bar\rho_{E, p})$:** For every prime $\ell \ne p$ of multiplicative reduction, Tate uniformization over the unramified quadratic extension $K_\ell/\mathbb{Q}_\ell$ shows that $\bar\rho_{E, p}|_{I_\ell}$ is unipotent: trivial if $p \mid v_\ell(\Delta_{\min}(E))$, and nontrivial tamely ramified with $1$-dimensional fixed subspace (conductor exponent $1$) if $p \nmid v_\ell(\Delta_{\min}(E))$. By Step 2:
   - every bad prime $\ell \notin \{2, 3, p\}$ has $p \mid v_\ell(\Delta_{\min}(E))$, hence contributes $0$;
   - $\ell = 3$ has $p \nmid v_3(\Delta_{\min}(E)) = 2n_3$, hence contributes $1$;
   - $\ell = 2$ has $v_2(\Delta_{\min}(E)) = 2(n_2 - 4) \equiv 2(j - 4) \pmod p$, hence contributes $0$ if $j = 4$ and $1$ if $j \ne 4$.

   Therefore
   $$
   N(\bar\rho_{E, p}) = \begin{cases} 3 & \text{if } j = 4, \\ 6 & \text{if } j \ne 4. \end{cases}
   $$
3. **Local behavior at $p$:** Since $E$ has multiplicative reduction at $p$ with $v_p(\Delta_{\min}(E)) = 2n_p \equiv 2i \not\equiv 0 \pmod p$, Tate uniformization over $\mathbb{Q}_p$ gives
   $$
   \bar\rho_{E, p}|_{D_p} \sim \begin{pmatrix} \chi_p \psi & * \\ 0 & \psi \end{pmatrix},
   $$
   where $\psi : D_p \to \{\pm 1\}$ is unramified (trivial if split, quadratic unramified if nonsplit). Since $\chi_p|_{I_p} \ne 1$ ($p \ge 5$), $\bar\rho_{E, p}$ is ordinary (Selmer type) at $p$ with distinct characters $\chi_p \psi \ne \psi$ and $\det \bar\rho_{E, p} = \chi_p$. Furthermore, because $p \nmid v_p(q_E) = 2n_p$, the Kummer class $[q_E] \in \mathbb{Q}_p^{\text{unr},\times}/(\mathbb{Q}_p^{\text{unr},\times})^p$ is not represented by a unit, so $\bar\rho_{E, p}|_{D_p}$ is not finite flat over $\mathbb{Z}_p$.
4. **Level lowering:** By Step 3, $\operatorname{im}(\bar\rho_{E, p}) = \mathrm{GL}_2(\mathbb{F}_p)$, so $\bar\rho_{E, p}$ is odd and irreducible (condition `(1.1)`); since $p \ge 5$, $\mathrm{SL}_2(\mathbb{F}_p)$ has no subgroup of index $2$, so $\bar\rho_{E, p}$ remains irreducible over $\mathbb{Q}(\sqrt{(-1)^{(p-1)/2}p})$. Setting $\Sigma := \{p\} \cup \{\ell \mid N(\bar\rho_{E, p})\}$ and $\mathcal{M} := \emptyset$, because $p \in \{5, 7\} > 3$ and $\bar\rho_{E, p}$ is modular, semistable away from $p$, and ordinary at $p$, Wiles (1995), Theorem 2.14 (Reported Theorem 2) yields a weight-$2$ newform $f$ of level $M$ dividing $N := N(\bar\rho_{E, p}) \cdot p \in \{15, 30, 21, 42\}$ and nebentypus $\chi_f$ of order prime to $p$, together with a prime $\lambda \mid p$ of $\mathcal{O}_f$, such that $\bar\rho_{E, p} \cong \bar\rho_{f, \lambda}$ over $\overline{\mathbb{F}}_p$.
   - Comparing determinants at all primes $\ell \nmid pN(E)$ gives $(\chi_f(\ell) \bmod \lambda) \cdot \ell \equiv \ell \pmod \lambda$, so $\chi_f \equiv 1 \pmod \lambda$. Because $\chi_f$ has order prime to $p$ (and in fact $\varphi(N) \in \{8, 12\}$ is coprime to $p$ for all four values of $N$), $\chi_f$ is the trivial character, so $f \in S_2^{\text{new}}(\Gamma_0(M))$.
   - Because $\rho_{f, \lambda}$ is unramified outside $pM$, every prime $\ell \ne p$ dividing $N(\bar\rho_{E, p})$ must divide $M$. Thus $N(\bar\rho_{E, p}) \mid M \mid N(\bar\rho_{E, p}) p$.
5. **Exact newspace dimensions and unique explicit elliptic curve $F_N$:** For every squarefree $d \mid 30$ and $d \mid 42$, the Shimura genus formula (Reported Theorem 5, verified) gives:
   $$
   g(X_0(d)) = 0 \quad (d \in \{1, 2, 3, 5, 6, 7, 10\}), \qquad
   g(X_0(14)) = g(X_0(15)) = g(X_0(21)) = 1, \qquad
   g(X_0(30)) = 3, \qquad g(X_0(42)) = 5.
   $$
   In particular, $S_2(\Gamma_0(3)) = S_2(\Gamma_0(6)) = 0$, forcing $M = N = N(\bar\rho_{E, p}) \cdot p \in \{15, 30, 21, 42\}$.
   By Diamond–Shurman, Theorem 5.8.3 (Reported Theorem 5), $\dim_\mathbb{C} S_2(\Gamma_0(N)) = \sum_{d \mid N} \tau(N/d) \dim_\mathbb{C} S_2^{\text{new}}(\Gamma_0(d))$, which yields:
   - $\dim S_2^{\text{new}}(\Gamma_0(15)) = 1 - 0 = 1$,
   - $\dim S_2^{\text{new}}(\Gamma_0(30)) = 3 - 2 \cdot 1 = 1$,
   - $\dim S_2^{\text{new}}(\Gamma_0(21)) = 1 - 0 = 1$,
   - $\dim S_2^{\text{new}}(\Gamma_0(42)) = 5 - 2 \cdot 1 - 2 \cdot 1 = 1$.

   Therefore, for each $N \in \{15, 30, 21, 42\}$, $S_2^{\text{new}}(\Gamma_0(N))$ is spanned by a unique normalized newform $f_N$, necessarily with rational integer Fourier coefficients ($\mathcal{O}_{f_N} = \mathbb{Z}$, $\lambda = (p)$).
   Consider the four explicit integral Weierstrass curves (constructed from the primitive identities $15 - 16 + 1 = 0$, $3 - 128 + 125 = 0$, $-1 - 48 + 49 = 0$, and $-81 + 32 + 49 = 0$ via $x = 4X$, $y = 8Y + 4X$):
   $$
   \begin{aligned}
   F_{15} &: Y^2 + XY = X^3 - 8X^2 + 15X, & \Delta(F_{15}) &= 3^2 \cdot 5^2, \\
   F_{30} &: Y^2 + XY = X^3 - 33X^2 + 24X, & \Delta(F_{30}) &= 2^6 \cdot 3^2 \cdot 5^6, \\
   F_{21} &: Y^2 + XY = X^3 - 12X^2 - 3X, & \Delta(F_{21}) &= 3^2 \cdot 7^4, \\
   F_{42} &: Y^2 + XY = X^3 + 28X^2 + 162X, & \Delta(F_{42}) &= 2^2 \cdot 3^8 \cdot 7^4.
   \end{aligned}
   $$
   Direct calculation confirms $\gcd(c_4(F_N), \Delta(F_N)) = 1$ for all four curves, so each $F_N$ is globally minimal and semistable with exact conductor $N$. By semistable modularity (Reported Theorem 1) and $\dim S_2^{\text{new}}(\Gamma_0(N)) = 1$, the newform attached to $F_N$ must be $f_N$. Thus $\operatorname{tr}(\bar\rho_{E, p}(\mathrm{Frob}_\ell)) = \operatorname{tr}(\bar\rho_{F_N, p}(\mathrm{Frob}_\ell))$ and $\det(\bar\rho_{E, p}(\mathrm{Frob}_\ell)) = \det(\bar\rho_{F_N, p}(\mathrm{Frob}_\ell))$ for all primes $\ell \nmid pN(E)$. By Chebotarev density, Brauer–Nesbitt, and absolute irreducibility of $\bar\rho_{E, p}$, we have $\bar\rho_{E, p} \cong \bar\rho_{F_N, p}$ over $\overline{\mathbb{F}}_p$. Since $\operatorname{Hom}_{\mathbb{F}_p[G_\mathbb{Q}]}(E[p], F_N[p]) \otimes_{\mathbb{F}_p} \overline{\mathbb{F}}_p \cong \operatorname{Hom}_{\overline{\mathbb{F}}_p[G_\mathbb{Q}]}(E[p] \otimes \overline{\mathbb{F}}_p, F_N[p] \otimes \overline{\mathbb{F}}_p) \ne 0$ and both modules are irreducible of dimension $2$, there exists a $G_\mathbb{Q}$-module isomorphism over $\mathbb{F}_p$:
   $$
   \phi : E[p] \xrightarrow{\;\sim\;} F_N[p].
   $$

We now partition all $52$ pairs $(p, i, j)$ (with $k = 2j \bmod p$) into four exhaustive cases and derive a contradiction in each.

#### Step 5. Case 1: $j = 4$ (10 equations: 4 at $p = 5$, 6 at $p = 7$)
Here $N = 3p \in \{15, 21\}$, so $F_N$ has **good** reduction at $2$. Meanwhile, by Step 2 (using $n_2 \ge 5 > 4$), $E$ has **multiplicative** reduction at $2$ with $p \mid v_2(\Delta_{\min}(E)) = 2(n_2 - 4)$. By Tate uniformization over $\mathbb{Q}_2$, $E[p]$ is unramified at $2$ and sits in a $G_{\mathbb{Q}_2}$-equivariant exact sequence $0 \to \mu_p(\psi_2) \to E[p] \to (\mathbb{Z}/p\mathbb{Z})(\psi_2) \to 0$ with $\psi_2 : G_{\mathbb{Q}_2}/I_2 \to \{\pm 1\}$ unramified. Hence $\operatorname{tr}(\mathrm{Frob}_2|_{E[p]}) = \psi_2(\mathrm{Frob}_2)(2 + 1) \equiv \pm 3 \pmod p$. Since $F_N[p] \cong E[p]$ is also unramified at $2$, comparing traces of $\mathrm{Frob}_2$ yields
$$
a_2(F_N) \equiv \pm 3 \pmod p.
$$
Direct point counting over $\mathbb{F}_2$ gives $a_2(F_{15}) = -1$ and $a_2(F_{21}) = -1$.
- For $p = 5$: $-1 \equiv 4 \notin \{2, 3\} \pmod 5$.
- For $p = 7$: $-1 \equiv 6 \notin \{3, 4\} \pmod 7$.

Contradiction in all $10$ equations with $j = 4$.

#### Step 6. Case 2: $j \ne 4$, Tame Weil-pairing multiplier at $\ell \in \{2, 3\}$ (26 equations: 8 at $p = 5$, 18 at $p = 7$)
For $j \ne 4$, we have $N = 6p \in \{30, 42\}$, and both $E$ and $F_N$ have multiplicative reduction at both $\ell = 2$ and $\ell = 3$ (both $\ne p$), with $p \nmid v_\ell(\Delta_{\min}(E)) v_\ell(\Delta_{\min}(F_N))$.

**Claim (Two-prime Weil-pairing multiplier criterion).**
Let $\chi_p$ denote the Legendre symbol modulo $p$. Then
$$
\chi_p\!\left(\frac{v_2(\Delta_{\min}(E))}{v_3(\Delta_{\min}(E))}\right)
= \chi_p\!\left(\frac{v_2(\Delta_{\min}(F_N))}{v_3(\Delta_{\min}(F_N))}\right).
$$

*Proof of Claim.* Let $d(\phi) \in \mathbb{F}_p^\times$ be the global Weil-pairing multiplier of $\phi : E[p] \xrightarrow{\sim} F_N[p]$, uniquely determined by $e_{p, F_N}(\phi(P), \phi(Q)) = e_{p, E}(P, Q)^{d(\phi)}$ for all $P, Q \in E[p]$. Fix $\ell \in \{2, 3\}$ and set $n_E = v_\ell(\Delta_{\min}(E))$, $n_F = v_\ell(\Delta_{\min}(F_N))$. Over the unramified quadratic extension $K_\ell/\mathbb{Q}_\ell$, both $E$ and $F_N$ have split multiplicative reduction, so Tate's uniformization (Silverman, Ch. V, Theorem 5.3) supplies $G_{K_\ell}$-equivariant (hence $I_\ell$-equivariant) isomorphisms of elliptic curves $\tau_E : E_{q_E} \xrightarrow{\sim} E$ and $\tau_F : E_{q_F} \xrightarrow{\sim} F_N$ over $K_\ell$, with $v_\ell(q_E) = -v_\ell(j(E)) = n_E$ and $v_\ell(q_F) = -v_\ell(j(F_N)) = n_F$. Being degree-$1$ isomorphisms of elliptic curves, $\tau_E$ and $\tau_F$ preserve the Weil pairing strictly.

Fix a primitive $p$-th root of unity $\zeta_p$ and a $p$-th root $\ell^{1/p} \in \overline{\mathbb{Q}}_\ell$. Write $q_E = \ell^{n_E} u_E$ and $q_F = \ell^{n_F} u_F$ with $u_E, u_F \in \mathbb{Z}_\ell^\times$. Because $\ell \ne p$, Hensel's lemma over the maximal unramified extension $\mathbb{Q}_\ell^{\text{unr}}$ yields $p$-th roots $u_E^{1/p}, u_F^{1/p} \in \mathbb{Q}_\ell^{\text{unr},\times}$ fixed by $I_\ell$. Set $q_E^{1/p} = (\ell^{1/p})^{n_E} u_E^{1/p}$ and $q_F^{1/p} = (\ell^{1/p})^{n_F} u_F^{1/p}$. In the ordered $\mathbb{F}_p$-bases $B_E = (\tau_E(\zeta_p), \tau_E(q_E^{1/p}))$ of $E[p]$ and $B_F = (\tau_F(\zeta_p), \tau_F(q_F^{1/p}))$ of $F_N[p]$:
- $e_{p, E}(\tau_E(\zeta_p), \tau_E(q_E^{1/p})) = \zeta_p^\epsilon = e_{p, F_N}(\tau_F(\zeta_p), \tau_F(q_F^{1/p}))$ for the same universal sign $\epsilon \in \{+1, -1\}$ independent of $q$ and $\ell$ (Kraus–Oesterlé 1992, Proposition 2);
- each $\sigma \in I_\ell$ fixes $\zeta_p, u_E^{1/p}, u_F^{1/p}$ and acts on $\ell^{1/p}$ via $\sigma(\ell^{1/p}) = \zeta_p^{t(\sigma)} \ell^{1/p}$ for a surjective homomorphism $t : I_\ell \to \mathbb{F}_p$, hence acts in bases $B_E$ and $B_F$ by $\begin{pmatrix} 1 & n_E t(\sigma) \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & n_F t(\sigma) \\ 0 & 1 \end{pmatrix}$ respectively.

Let $M = \begin{pmatrix} \alpha & \beta \\ \gamma & \delta \end{pmatrix} \in \mathrm{GL}_2(\mathbb{F}_p)$ be the matrix of $\phi$ with respect to $B_E$ and $B_F$. Choosing $\sigma \in I_\ell$ with $t(\sigma) = 1$, $I_\ell$-equivariance gives
$$
\begin{pmatrix} 1 & n_F \\ 0 & 1 \end{pmatrix} \begin{pmatrix} \alpha & \beta \\ \gamma & \delta \end{pmatrix}
= \begin{pmatrix} \alpha & \beta \\ \gamma & \delta \end{pmatrix} \begin{pmatrix} 1 & n_E \\ 0 & 1 \end{pmatrix}.
$$
Comparing the $(1, 1)$ entries gives $n_F \gamma \equiv 0 \pmod p$, hence $\gamma = 0$ (as $p \nmid n_F$). Comparing the $(1, 2)$ entries gives $n_F \delta \equiv n_E \alpha \pmod p$, hence $\alpha \equiv (n_F / n_E) \delta \pmod p$. Computing the Weil pairing on $B_E$ yields $e_{p, F_N}(\phi(\tau_E(\zeta_p)), \phi(\tau_E(q_E^{1/p}))) = \zeta_p^{\epsilon \det(M)} = e_{p, E}(\tau_E(\zeta_p), \tau_E(q_E^{1/p}))^{\det(M)}$, so
$$
d(\phi) = \det(M) = \alpha \delta \equiv \frac{n_F}{n_E} \delta^2 \pmod p.
$$
Taking Legendre symbols gives $\chi_p(d(\phi)) = \chi_p(n_F / n_E)$ for each $\ell \in \{2, 3\}$; equating $\ell = 2$ and $\ell = 3$ proves the Claim. $\square$

Now evaluate both sides of the Claim. By Step 2,
$$
\frac{v_2(\Delta_{\min}(E))}{v_3(\Delta_{\min}(E))} = \frac{2(n_2 - 4)}{2 n_3} \equiv \frac{j - 4}{k} \equiv \frac{j - 4}{2j} \pmod p.
$$
- **For $p = 5$ ($N = 30$):** $F_{30}$ has $(v_2, v_3) = (6, 2)$, so $\chi_5(6/2) = \chi_5(3) = -1$.
  - $j = 1$: $(1 - 4)/2 \equiv 1 \pmod 5$, $\chi_5(1) = +1 \ne -1$ (eliminates all $4$ equations with $j = 1$).
  - $j = 3$: $(3 - 4)/6 \equiv 4 \pmod 5$, $\chi_5(4) = +1 \ne -1$ (eliminates all $4$ equations with $j = 3$).
  - Only $j = 2$ ($k = 4$) survives: $(2 - 4)/4 \equiv 2 \pmod 5$, $\chi_5(2) = -1$.
- **For $p = 7$ ($N = 42$):** $F_{42}$ has $(v_2, v_3) = (2, 8)$, so $\chi_7(2/8) = \chi_7(1/4) = +1$.
  - $j = 2$: $(2 - 4)/4 \equiv 3 \pmod 7$, $\chi_7(3) = -1 \ne +1$ (eliminates all $6$ equations with $j = 2$).
  - $j = 5$: $(5 - 4)/10 \equiv 5 \pmod 7$, $\chi_7(5) = -1 \ne +1$ (eliminates all $6$ equations with $j = 5$).
  - $j = 6$: $(6 - 4)/12 \equiv 6 \pmod 7$, $\chi_7(6) = -1 \ne +1$ (eliminates all $6$ equations with $j = 6$).
  - Only $j \in \{1, 3\}$ survive: $j = 1 \implies -3/2 \equiv 2$ ($\chi_7 = +1$); $j = 3 \implies -1/6 \equiv 1$ ($\chi_7 = +1$).

This eliminates $8 + 18 = 26$ equations.

#### Step 7. Case 3: $p = 7$, $j \in \{1, 3\}$, $1 \le i \le 6$ (all 12 remaining $p = 7$ equations)
Here $N = 42$ and $E[7] \cong F_{42}[7]$. Consider the prime $q = 43 \equiv 1 \pmod 7$.
The subgroup of nonzero $7$th powers modulo $43$ is $U_{43} := (\mathbb{F}_{43}^\times)^7 = \{1, 6, 7, 36, 37, 42\}$ (order $6$). Observe that $7^2 = 49 \equiv 6$ and $6^3 = 216 \equiv 1 \pmod{43}$, so $7^7 \equiv 7 \pmod{43}$; hence $7^i \in U_{43}$ for **every** $i \in \{1, 2, 3, 4, 5, 6\}$. Consequently, for every $i \in \{1, \dots, 6\}$, the left-hand side $A^7 + 7^i B^7 \bmod 43$ lies in the $19$-element set
$$
S := \{u + v \bmod 43 : u, v \in U_{43} \cup \{0\}\} = \{0, 1, 2, 5, 6, 7, 8, 12, 13, 14, 29, 30, 31, 35, 36, 37, 38, 41, 42\}.
$$
On the right-hand side:
- for $(j, k) = (1, 2)$: $2^1 3^2 = 18$, and $18 \cdot U_{43} = \{3, 18, 21, 22, 25, 40\}$, disjoint from $S$;
- for $(j, k) = (3, 6)$: $2^3 3^6 = 5832 \equiv 27 \pmod{43}$, and $27 \cdot U_{43} = \{10, 16, 17, 26, 27, 33\}$, disjoint from $S$.

(Verified exhaustively over all $43^2$ pairs $(A, B) \in \mathbb{F}_{43}^2$.) Hence $C \equiv 0 \pmod{43}$ is forced in all $12$ equations. Since $43 \mid C$ and $43 \notin \{2, 3, 7\}$, $E$ has multiplicative reduction at $43$ with $7 \mid v_{43}(\Delta_{\min}(E))$, while $F_{42}$ has good reduction at $43$. As in Step 5, comparing $\operatorname{tr}(\mathrm{Frob}_{43})$ on $E[7] \cong F_{42}[7]$ yields
$$
a_{43}(F_{42}) \equiv \pm(43 + 1) = \pm 44 \equiv \pm 2 \pmod 7.
$$
Direct point counting gives $a_{43}(F_{42}) = -4 \equiv 3 \pmod 7$, contradicting $3 \notin \{2, 5\} \pmod 7$. This eliminates all $12$ remaining $p = 7$ equations (all $36/36$ septic equations eliminated).

#### Step 8. Case 4: $p = 5$, $(j, k) = (2, 4)$, $1 \le i \le 4$ (all 4 remaining $p = 5$ equations)
The remaining four equations are $A^5 + 5^i B^5 = 324 C^5$ ($i \in \{1, 2, 3, 4\}$), with $N = 30$ and $E[5] \cong F_{30}[5]$.

- **Subcase 4a: $i \in \{2, 4\}$ (local insolubility modulo $11$).**
  Modulo $11$, the $5$th powers are $\{0, \pm 1\}$ and $324 \equiv 5 \pmod{11}$.
  - For $i = 2$, $5^2 \equiv 3 \pmod{11}$: $\{0, \pm 1\} + 3\{0, \pm 1\} = \{0, \pm 1, \pm 2, \pm 3, \pm 4\}$ intersects $5\{0, \pm 1\} = \{0, \pm 5\}$ only at $0$, forcing $C \equiv 0$ and then $A \equiv B \equiv 0 \pmod{11}$.
  - For $i = 4$, $5^4 \equiv 9 \equiv -2 \pmod{11}$: $\{0, \pm 1\} - 2\{0, \pm 1\} = \{0, \pm 1, \pm 2, \pm 3\}$ intersects $\{0, \pm 5\}$ only at $0$, again forcing $A \equiv B \equiv C \equiv 0 \pmod{11}$.

  Both contradict $\gcd(A, 5^i B, 324 C) = 1$.

- **Subcase 4b: $i = 3$ ($A^5 + 125 B^5 = 324 C^5$, Kraus trace test at $q = 11$).**
  Direct point counting gives $a_{11}(F_{30}) = 0$. Modulo $11$, $125 \equiv 4$ and $324 \equiv 5$, so $A^5 + 4 B^5 \equiv 5 C^5 \pmod{11}$ with $A^5, B^5, C^5 \in \{0, \pm 1\}$ not all zero.
  - If $11 \mid ABC$, one term vanishes modulo $11$, forcing $\pm 4 \equiv \pm 5$, $\pm 1 \equiv \pm 5$, or $\pm 1 \equiv \pm 4 \pmod{11}$, all impossible (and independently, multiplicative reduction at $11$ would require $a_{11}(F_{30}) \equiv \pm 12 \equiv \pm 2 \pmod 5$, contradicting $0 \not\equiv \pm 2 \pmod 5$).
  - Thus $11 \nmid ABC$, so $E$ has good reduction at $11$. Setting $u = (A/C)^5$, $v = (B/C)^5 \in \{\pm 1\}$ gives $u + 4v \equiv 5 \pmod{11}$, whose unique solution is $(u, v) = (1, 1)$. Over $\mathbb{F}_{11}$, substituting $x = d X$, $y = d Y$ with $d := \sigma C^5 \in \mathbb{F}_{11}^\times$ transforms $E_{\mathbb{F}_{11}} : y^2 = x(x - \sigma A^5)(x - \sigma \cdot 324 C^5)$ into $Y^2 = d X(X - 1)(X - 5)$, the quadratic twist by $d$ of $E_0 : Y^2 = X(X - 1)(X - 5)$. Direct point counting gives $\#E_0(\mathbb{F}_{11}) = 8$, hence $a_{11}(E_0) = 12 - 8 = 4$ and
    $$
    a_{11}(E) = \left(\frac{d}{11}\right) a_{11}(E_0) = \pm 4 \not\equiv 0 = a_{11}(F_{30}) \pmod 5,
    $$
    contradicting $E[5] \cong F_{30}[5]$.

- **Subcase 4c: $i = 1$ ($A^5 + 5 B^5 = 324 C^5$, Kraus trace test at $q = 61$).**
  Direct point counting gives $a_{61}(F_{30}) = -10 \equiv 0 \pmod 5$. Modulo $61$, $324 \equiv 19$, and the subgroup of nonzero $5$th powers is
  $$
  U_{61} := (\mathbb{F}_{61}^\times)^5 = \{1, 11, 13, 14, 21, 29, 32, 40, 47, 48, 50, 60\}.
  $$
  - Since $5, 19, 5 \cdot 19^{-1} \equiv 42 \notin U_{61}$, no coordinate can vanish modulo $61$ (and independently, $61 \mid ABC$ would give multiplicative reduction at $61$ requiring $a_{61}(F_{30}) \equiv \pm 62 \equiv \pm 2 \pmod 5$, contradicting $0 \not\equiv \pm 2 \pmod 5$).
  - Thus $61 \nmid ABC$ and $E$ has good reduction at $61$. Setting $u = (A/C)^5$, $v = (B/C)^5 \in U_{61}$ gives $u + 5v \equiv 19 \pmod{61}$. Exhaustive check over $U_{61}$ (and over all $61^2 + 61 + 1$ projective triples in $\mathbb{P}^2(\mathbb{F}_{61})$) shows that there are exactly two solutions:
    $$
    (u, v) \in \{(13, 50),\; (14, 1)\}.
    $$
    As in Subcase 4b, substituting $x = d X$, $y = d Y$ with $d := \sigma C^5 \in \mathbb{F}_{61}^\times$ identifies $E_{\mathbb{F}_{61}}$ with the quadratic twist by $d$ of $E_0(u) : Y^2 = X(X - u)(X - 19)$. Direct point counting over $\mathbb{F}_{61}$ gives:
    - for $u = 13$: $\#E_0(13)(\mathbb{F}_{61}) = 56$, so $a_{61}(E_0(13)) = 62 - 56 = 6 \equiv 1 \pmod 5$;
    - for $u = 14$: $\#E_0(14)(\mathbb{F}_{61}) = 64$, so $a_{61}(E_0(14)) = 62 - 64 = -2 \equiv 3 \pmod 5$.

    In both cases, $a_{61}(E) = \left(\frac{d}{61}\right) a_{61}(E_0(u)) \in \{\pm 6, \pm 2\}$, which is never $0 \equiv a_{61}(F_{30}) \pmod 5$, contradicting $E[5] \cong F_{30}[5]$.

All $10 + 26 + 12 + 4 = 52$ equations are eliminated. $\square$

---

### Proof of Corollary B

Suppose $X + Y = H$ is a primitive positive equality of three nonunit powers with $H \le R^5$ failing the conclusion of Corollary B. By `ReciprocalWitnesses.md` (Sections "Which term supplies each witness", "The radical comparison", "Locating the witness and both small primes", and "The remaining signed equation", lines 12–80), there exist $p \in \{5, 7\}$, $e \in \{3, 4\}$, a prime $t \ge 5$ with $t \ne p$, integers $h \ge 1$ ($p \nmid h$) and $\alpha, \beta \ge 1$ ($t \mid \gcd(\alpha, \beta)$, $p \nmid \alpha \beta$, $\beta \equiv 2\alpha \pmod p$), and pairwise coprime positive integers $x, y, z$ coprime to $6p$ such that the three absolute terms are
$$
U = x^p, \qquad V = p^{eh} y^{ep}, \qquad W = 2^\alpha 3^\beta z^{pt},
$$
with $W \in \{U + V, U - V, V - U\}$. Writing $eh = i + p m_B$, $\alpha = j + p m_2$, $\beta = k + p m_3$ with $i, j, k \in \{1, \dots, p - 1\}$, $k \equiv 2j \pmod p$, and $m_B, m_2, m_3 \ge 0$, and absorbing signs (using that $p$ is odd) and $p$-th powers into integer roots $(A, B, C)$ gives a solution to
$$
A^p + p^i B^p = 2^j 3^k C^p
$$
with $ABC \ne 0$ and pairwise coprime terms (hence $\gcd(A, p^i B, 2^j 3^k C) = 1$). Because $\alpha > 0$ and $t \mid \alpha$ with $t \ge 5$ prime, we have
$$
v_2(2^j 3^k C^p) = \alpha \ge t \ge 5.
$$
This contradicts Theorem A. $\square$

---

## 4. Explicit Control Audit Table

| Control object | Properties | Status under Theorem A / Corollary B & exact blocking line |
| --- | --- | --- |
| $(-1)^5 + 5^2 \cdot 1^5 = 2^3 \cdot 3^1 \cdot 1^5$ | Exact solution of $(p,i,j,k) = (5,2,3,1)$ with $ABC \ne 0$, coprime terms | **Survives (sharpness control).** Fails Theorem A hypothesis (3): $v_2 = 3 < 5$. In Step 2, $E$ has additive reduction at $2$ (conductor $120$, not $30$), blocking Step 4. |
| $(-1)^7 + 7^2 \cdot 1^7 = 2^4 \cdot 3^1 \cdot 1^7$ | Exact solution of $(p,i,j,k) = (7,2,4,1)$ with $ABC \ne 0$, coprime terms | **Survives (sharpness control).** Fails Theorem A hypothesis (3): $v_2 = 4 < 5$. In Step 2, $v_2(\Delta_{\min}(E)) = 2(4-4) = 0$, so $E$ has **good** reduction at $2$ (literally $F_{21}$ itself!), blocking Step 5 (which requires multiplicative reduction at $2$ to force $a_2 \equiv \pm 3 \pmod 7$). |
| $7^2 + 2^5 = 3^4$ ($49 + 32 = 81$) | Primitive, $v_2 = 5$, conductor $42$ (Frey curve is $F_{42}$ itself!) | **Survives.** Fails Theorem A setting: $(i, j, k) = (2, 5, 4)$ has $k = 4 \not\equiv 2j \equiv 3 \pmod 7$, and $2, 3$ lie on distinct terms; also fails Corollary B (exponent $2$ on $7^2$). Its tame ratio $\chi_7((5-4)/4) = +1$ matches $F_{42}$. |
| Trivial solutions $(0, 1, 1), (1, 0, 1), (1, -1, 0)$ | $ABC = 0$ | **Survive.** Fail Theorem A hypothesis (1) ($ABC \ne 0$) and Corollary B (positive nonunit terms). At Step 1, $\Delta(E) = 16(abc)^2 = 0$, so $E$ is singular and not an elliptic curve. |
| $1414^3 + 2213459^2 = 65^7$ | Primitive, $H \le R^3 \le R^5$, $65 = 5 \cdot 13$ has no prime $\equiv 1 \pmod 7$ | **Survives.** Fails Corollary B hypothesis (exponent $2$ on $2213459^2$), and moreover *already satisfies* the conclusion of Corollary B with $U = 65^7$ ($p = 7$), $V = 1414^3$ ($e = 3$), $\ell = 101 \mid V$ ($7 \nmid 3$), $q = 5 \mid U$ ($3 \nmid 7$). |
| $2^3 + 1^p = 3^2$, $13^2 + 7^3 = 2^9$, $2^7 + 17^3 = 71^2$, $17^7 + 76271^3 = 21063928^2$ | Hyperbolic / Catalan solutions with exponent $\le 2$ or unit base | **Survive.** Fail Corollary B setting (unit term $1^p$ or exponent $2$); fail Theorem A setting (not of the form $A^p + p^i B^p = 2^j 3^k C^p$). |
| Non-coprime: $2^3 + 2^3 = 2^4$, $3^3 + 6^3 = 3^5$, $7^3 + 7^4 = 14^3$ | $\gcd(X, Y, H) > 1$ | **Survive.** Fail Theorem A hypothesis (2) ($\gcd = 1$) and Corollary B primitivity. In Step 2, shared primes divide $c_4(E) = 16(a^2 + ab + b^2)$, breaking semistability and minimal discriminant valuations. |
| Two global powers + arbitrarily deep local third power | Local congruence control | **Survives.** Theorem A uses the global elliptic curve $E/\mathbb{Q}$ constructed from the exact integer identity $A^p + p^i B^p = 2^j 3^k C^p$ and global modularity + level lowering in Step 4; a merely local third power produces no global semistable curve of lowered level $N \in \{15, 30, 21, 42\}$. |
| Ghost / CM forms & trace collisions | E.g. $p = 5$ at $q = 31$ where $a_{31}(F_{30}) = 8 \equiv -32 \pmod 5$ | **Handled.** At $q = 31$, $a_{31}(F_{30}) = 8$ collides with $-(31+1) \pmod 5$, so $q = 31$ is *not* used; instead Step 8 uses $q = 11$ ($a_{11}(F_{30}) = 0$) and $q = 61$ ($a_{61}(F_{30}) = -10 \equiv 0 \pmod 5$), where no collision occurs. All four spaces $S_2^{\text{new}}(\Gamma_0(N))$ ($N \in \{15, 30, 21, 42\}$) are $1$-dimensional with non-CM rational elliptic curves, so no ghost or CM form exists. |

---

## 5. First Unjustified Step

- **For Theorem A:** **None** (every step is complete down to verified published theorems and exact pure-stdlib finite arithmetic). Specifically:
  - Steps 1–2 (Weierstrass invariants, semistability, minimal discriminant valuations) are elementary algebra verified symbolically and on the explicit reference curves.
  - Step 3 (absolute irreducibility and $\mathrm{GL}_2(\mathbb{F}_p)$ surjectivity) rests on the Mazur–Kenku classification of rational cyclic isogeny degrees (excluding $4p \in \{20, 28\}$) and Serre (1972) Proposition 15.
  - Step 4 (modularity and exact match $E[p] \cong F_N[p]$) rests on Wiles (1995) + Taylor–Wiles (1995) semistable modularity, Wiles (1995) Theorem 2.14 (pp. 503–504) for level lowering of modular odd irreducible ordinary representations at $p > 3$ to level $N(\bar\rho) p^{\delta(\bar\rho)}$ with prime-to-$p$-order character, Shimura's genus formula + Diamond–Shurman Theorem 5.8.3, and Chebotarev + Brauer–Nesbitt + Noether–Deuring.
  - Steps 5–8 (local/modular elimination of all 52 equations) are completely self-contained given $E[p] \cong F_N[p]$, Tate uniformization (Silverman, Ch. V, Theorem 5.3), and the universal Tate-curve Weil pairing sign (Kraus–Oesterlé 1992, Proposition 2), with every finite congruence, genus value, discriminant factorization, and Frobenius trace independently verified with zero shortcuts.
- **For Corollary B:** **None within this proof**, contingent solely on the prior repository reduction in `ReciprocalWitnesses.md` (lines 12–80) and its cited published inputs (Sikora 2024, von Känel–Matschke, Darmon–Merel, Breuil–Conrad–Diamond–Taylor, Chen–Siksek, Siksek–Stoll, Poonen–Schaefer–Stoll, Poonen, Bennett–Ellenberg–Ng, Bennett) being correct as stated in the repository. No new unjustified step is introduced when combining that reduction with Theorem A (the only bridge required is $v_2(2^j 3^k C^p) = \alpha \ge t \ge 5$, which follows directly from $t \mid \alpha$, $\alpha > 0$, and $t \ge 5$ prime in `ReciprocalWitnesses.md` eqs. (4)–(5)).
