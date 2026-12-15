# Beal (13, 13, n): Unconditional 4 | ab, 2 ∤ c, Elimination of E_{1,1}, and Density-1 Second-Case Exclusion

For $a^{13}+b^{13}=c^n$, which curve can match the Frey curve of Dieulefait and Freitas at a prime exponent? [Best, Dahmen and Freitas](https://arxiv.org/abs/2510.12092v2) supply the alternatives $E_{1,0}$ and $E_{1,1}$ in the setting of §1. The calculation here compares conductors at 2, using both a quadratic twist and a field extension, to remove $E_{1,1}$. We use the model in [Billerey, Chen, Dieulefait and Freitas, §7.1](https://arxiv.org/abs/1703.06530). Here the coefficient of $c^n$ is one. Compare the [equation with coefficient three](https://arxiv.org/abs/1802.04330).

For nonzero coprime integers $a,b,c$, the parity conclusion applies to every $n\ge2$. For the residual comparison, take an eligible prime divisor $p$ of $n$ and replace $c$ by $c^{n/p}$ as in §2. With prime exponent $p$, the exclusion of $p\mid\phi_{13}(a,b)$ holds for every prime, while the exclusion of $p\mid c$ has density one. [Research record](../research/results/signatures.md#four-divides-ab-and-second-case-for-13-13-p)

## Main Theorem

Let $(a,b,c)$ be a nontrivial primitive integer solution ($abc \ne 0$, $\gcd(a,b,c) = 1$) to $a^{13} + b^{13} = c^n$. Unconditionally, at every height and every prime support away from the exponent:

1. **(All exponents $n \ge 2$):** Every nontrivial primitive solution satisfies
   $$4 \mid ab \qquad \text{and} \qquad 2 \nmid c$$
   (together with $13 \nmid c$ from Best–Dahmen–Freitas 2025, Theorem 1.2).
2. **(Unconditional elimination of $E_{1,1}$ for all primes $p \ge 5,\ p \ne 13$):** The mod-$p$ Galois representation of the Frey curve $E_{a,b}/\mathbb Q(\sqrt{13})$ satisfies
   $$\bar\rho_{E_{a,b}, p} \simeq \bar\rho_{E_{1,0}, p}$$
   exclusively (eliminating $E_{1,1}$ alongside $E_{1,-1}$).
3. **(All-prime exclusion of $p \mid \phi_{13}(a,b)$):** For every prime $p$, $a^{13} + b^{13} = c^p$ has no nontrivial primitive solution with $p \mid \phi_{13}(a,b) = (a^{13}+b^{13})/(a+b)$. In particular, $p \mid c$ forces $p \mid a+b$.
4. **(Natural-density-$1$ exclusion of $p \mid c$ across all split and inert primes):** There exists a set of primes $p$ of **natural density $1$** (including $p \in \{2, 3, 5, 7, 11, 13\}$, all $609/609$ primes split in $\mathbb Q(\sqrt{13})$ in $[17, 10\,000]$, and all $20/20$ inert primes in $[17, 200]$) for which $a^{13} + b^{13} = c^p$ has no nontrivial primitive solution with $p \mid c$. In particular, the second case $p \mid c$ is ruled out unconditionally (without GRH) for $p = 7$ and $p = 11$.

---

## 1. Setup and Reported Modular Input

Let $K = \mathbb Q(\sqrt{13})$ with ring of integers $\mathcal O_K = \mathbb Z[\alpha]$, where $\alpha = (1 + w)/2$, $w = \sqrt{13} = 2\alpha - 1$, and $\alpha^2 = \alpha + 3$. The rational prime $2$ is inert in $K$, with residue field $\mathcal O_K / (2) \cong \mathbb F_4 = \mathbb F_2[\alpha]/(\alpha^2 + \alpha + 1)$.

Write $\zeta = \zeta_{13}$ and $\eta_k = \zeta^k + \zeta^{-k}$. Following Billerey–Chen–Dieulefait–Freitas (2019, §7.1), define
$$A_{a,b} = (\eta_4 - \eta_3)(a^2 + \eta_1 ab + b^2),\quad B_{a,b} = (\eta_1 - \eta_4)(a^2 + \eta_3 ab + b^2),\quad C_{a,b} = (\eta_3 - \eta_1)(a^2 + \eta_4 ab + b^2),$$
which satisfy $A_{a,b} + B_{a,b} + C_{a,b} = 0$. The short Weierstrass Frey curve $E_{a,b}/K$ is
$$E_{a,b} : y^2 = x^3 + a_4(a,b) x + a_6(a,b),$$
with
$$a_4(a,b) = 27(A_{a,b}B_{a,b} + A_{a,b}C_{a,b} + B_{a,b}C_{a,b}) = c_0(a^4+b^4) + c_1(a^3b+ab^3) + c_2 a^2b^2,$$
$$a_6(a,b) = -27(2A_{a,b}^3 + 3A_{a,b}^2 B_{a,b} - 3A_{a,b} B_{a,b}^2 - 2B_{a,b}^3) = d_0(a^6+b^6) + d_1(a^5b+ab^5) + d_2(a^4b^2+a^2b^4) + d_3 a^3b^3,$$
where in $\mathbb Z[\alpha]$:
$$c_0 = -189 + 27\alpha,\qquad c_1 = 459 - 216\alpha,\qquad c_2 = -810 + 216\alpha,$$
$$d_0 = 837 - 270\alpha,\quad d_1 = -4455 + 1539\alpha,\quad d_2 = 9396 - 4050\alpha,\quad d_3 = -12744 + 4779\alpha.$$
Its discriminant is
$$\Delta(E_{a,b}) = 2^4 \cdot 3^{12} (A_{a,b}B_{a,b}C_{a,b})^2 = 2^4 \cdot 3^{12} \cdot 13 \cdot \psi_{13}(a,b)^2,$$
where $\psi_{13}(a,b) = \prod_{k \in \{1,3,4\}}(a^2 + \eta_k ab + b^2) \in \mathcal O_K$ satisfies $\phi_{13}(a,b) = \psi_{13}(a,b)\psi_{13}^\sigma(a,b) = N_{K/\mathbb Q}(\psi_{13}(a,b))$ (here $\sigma \in \Gal(K/\mathbb Q)$ is the nontrivial automorphism $\alpha \mapsto 1 - \alpha$).

The three trivial-solution specializations are:
- $E_{1,-1}$: $a_4 = -2106 + 702\alpha = -1755 + 351w$, $a_6 = 42120 - 16497\alpha = (67743 - 16497w)/2$, $j = 146432 - 13312w$;
- $E_{1,0}$: $a_4 = -189 + 27\alpha = (-351 + 27w)/2$, $a_6 = 837 - 270\alpha = 702 - 135w$, $j = 6656 - 1280w$;
- $E_{1,1}$: $a_4 = -270 - 162\alpha = -351 - 81w$, $a_6 = -1188 - 783\alpha = (-3159 - 783w)/2$, $j = 13312 - 3072w$.

**Reported input from the literature:**
- For exponents $n$ divisible by $2, 3,$ or $13$, $a^{13}+b^{13}=c^n$ has no nontrivial primitive solutions (Bennett–Skinner 2004; Bennett–Vatsal–Yazdani 2004; Wiles 1995). For $n = 5$, Best–Dahmen–Freitas (2025, `arXiv:2510.12092v2`, Theorem 1.1) also prove unconditionally that there are no nontrivial primitive solutions.
- For every prime $p \ge 5$, $p \ne 13$, any nontrivial primitive solution $(a,b,c)$ to $a^{13}+b^{13}=c^p$ satisfies:
  1. $13 \nmid c$ (equivalently $13 \nmid a+b$) (Best–Dahmen–Freitas 2025, Theorem 1.2);
  2. $\bar\rho_{E_{a,b},p}$ is irreducible and satisfies (Best–Dahmen–Freitas 2025, Propositions 4.1–4.2 and equation (5.13)):
     $$\bar\rho_{E_{a,b}, p} \simeq \bar\rho_{E_{1,0}, p} \qquad \text{or} \qquad \bar\rho_{E_{a,b}, p} \simeq \bar\rho_{E_{1,1}, p}.$$
- For every coprime pair $(a,b) \in \mathbb Z^2$, $E_{a,b}$ has potentially good reduction at $2$ with minimal discriminant valuation $v_2(\Delta_{\min}) = 4$ (Dieulefait–Freitas 2013, Proposition 3.3; Best–Dahmen–Freitas 2025, proof of Proposition 4.1), and away from $2$ and $13$ has bad reduction precisely at the primes $\mathfrak q \mid \psi_{13}(a,b)$, where reduction is multiplicative with residual characteristic $\equiv 1 \pmod{13}$ (BCDF 2019, Lemma 5).

---

## 2. Proof of Parts (1) and (2): 4 | ab, 2 ∤ c, and Elimination of E_{1,1}

If $n \ge 2$ is divisible by $2, 3,$ or $13$, no nontrivial primitive solution exists, so Parts (1)–(2) hold vacuously. Otherwise $n$ has a prime divisor $p \ge 5$, $p \ne 13$, and replacing $c$ by $c^{n/p}$ yields a nontrivial primitive solution to $a^{13}+b^{13}=c^p$ with the same $(a,b)$ and the same parity of $c$. Thus we assume $n = p \ge 5$, $p \ne 13$, so $\bar\rho_{E_{a,b},p} \simeq \bar\rho_{Z,p}$ for some $Z \in \{E_{1,0}, E_{1,1}\}$.

### Exactness of the 2-adic Artin conductor for every p ≥ 5

Let $L/K_2$ be any finite extension (we use $L = K_2$ and $L = M_{\mathfrak q'}$ below) and let $E/L$ be any elliptic curve with potentially good reduction at the unique prime $\mathfrak q$ of $L$ above $2$ (this holds for $E_{a,b}$ and its quadratic twist $E_{a,b}^{(-1)}$ over both $K_2$ and $M_{\mathfrak q'}$). By Serre–Tate and Kraus (1990), the image of the inertia group $G_0 = \rho_{E,p}(I_{\mathfrak q})$ is a finite group whose order divides $24$. Since $p \ge 5$ satisfies $\gcd(p, 24) = 1$, Maschke's theorem implies that reduction modulo $p$ is injective on $G_0$ and preserves $\dim(V/V^{G_i})$ for every higher ramification subgroup $G_i \le G_0$. Consequently, the $\mathfrak q$-adic Artin conductor exponent is preserved identically modulo $p$:
$$\bar\rho_{E_1/L, p} \simeq \bar\rho_{E_2/L, p} \implies v_{\mathfrak q}(N(E_1/L)) = v_{\mathfrak q}(N(E_2/L)).$$

### Exhaustive 2-adic Tate classification of E_{a,b} and E_{a,b}^{(-1)} over K_2

Let $E_{a,b}^{(-1)} : y^2 = x^3 + a_4(a,b)x - a_6(a,b)$ be the quadratic twist of $E_{a,b}$ by $\chi_{-1}$. Both $E_{a,b}$ and $E_{a,b}^{(-1)}$ have $v_2(\Delta) = 4$ across all $48$ coprime residue classes $(a,b) \bmod 8$, so these models are minimal at $2$. Applying Tate's algorithm over $\mathcal O_K$ at the inert prime $2$ yields the complete classification (formally proved universally for all $k, m \in \mathbb Z$ in `ThirteenThirteenP.lean` and cross-checked on all $48$ classes mod $8$ in `verify_thirteen_thirteen_p.py`):

| Coprime class | Shift $(r, s, t)$ | $E_{a,b}$ Kodaira type & $v_2(N)$ | $E_{a,b}^{(-1)}$ Kodaira type & $v_2(N)$ |
| :--- | :--- | :--- | :--- |
| $2 \parallel ab$ | $(\alpha, 1+\alpha, 1)$ | Type $\mathrm{II}$ ($v_2(a_6')=1$), $v_2(N) = 4$ | **Type $\mathrm{IV}$** ($a_3'=2$, $4\mid a_4', a_6'$, $v_2(b_6')=2$, $8\mid b_8'$), **$v_2(N) = 2$** |
| $4 \mid ab$ (incl. $E_{1,0}$) | $(\alpha, 1+\alpha, 1)$ | Type $\mathrm{III}$ ($v_2(b_8')=2$), $v_2(N) = 3$ | Type $\mathrm{II}$ ($v_2(a_6')=1$), $v_2(N) = 4$ |
| $2 \parallel a+b$ (incl. $E_{1,1}$) | $(0, 0, 1+\alpha)$ | Type $\mathrm{II}$ ($v_2(a_6')=1$), $v_2(N) = 4$ | **Type $\mathrm{III}$** ($v_2(b_8')=2$), **$v_2(N) = 3$** |
| $4 \mid a+b$ (incl. $E_{1,-1}$) | $(0, 0, 1+\alpha)$ | Type $\mathrm{III}$ ($v_2(b_8')=2$), $v_2(N) = 3$ | Type $\mathrm{II}$ ($v_2(a_6')=1$), $v_2(N) = 4$ |

In the $2 \parallel ab$ row for $E_{a,b}^{(-1)}$, Tate's Step 5 checks that $Y^2 + (a_3'/2)Y - (a_6'/4) \in \mathbb F_4[Y]$ has distinct roots in $\bar{\mathbb F}_4$. Because $a_3' = 2$, the linear coefficient $a_3'/2 = 1 \ne 0$ in characteristic $2$, so the derivative is $1 \ne 0$ and the polynomial is unconditionally separable. Hence the Kodaira type is $\mathrm{IV}$ ($m = 3$ components), and Ogg's formula gives $v_2(N(E_{a,b}^{(-1)})) = v_2(\Delta) - (m - 1) = 4 - 2 = 2$.

### Step 2a: Elimination of 2 ‖ ab via quadratic twisting

Suppose $2 \parallel ab$. Then $v_2(N(E_{a,b})) = 4 \ne 3 = v_2(N(E_{1,0}))$, so exactness of the $2$-adic Artin conductor excludes $Z = E_{1,0}$ and forces $\bar\rho_{E_{a,b}, p} \simeq \bar\rho_{E_{1,1}, p}$. Twisting both sides by $\chi_{-1}$ gives
$$\bar\rho_{E_{a,b}^{(-1)}, p} \simeq \bar\rho_{E_{1,1}^{(-1)}, p}.$$
Again by exactness of the $2$-adic Artin conductor for $p \ge 5$, this forces $v_2(N(E_{a,b}^{(-1)})) = v_2(N(E_{1,1}^{(-1)}))$, contradicting $2 \ne 3$. Hence $2 \parallel ab$ is impossible.

### Step 2b: Elimination of 2 | c via base change to the degree-8 3-torsion field M

Suppose $2 \mid c$. Since $\gcd(a,b) = 1$, $a$ and $b$ are both odd, so $\phi_{13}(a,b) = \sum_{j=0}^{12} (-1)^j a^{12-j} b^j \equiv 13 \equiv 1 \pmod 2$ is odd. Thus $2^p \mid a+b$, and since $p \ge 5$, we have $32 \mid a+b$ (in particular $4 \mid a+b$). By the table above, $v_2(N(E_{a,b})) = 3 \ne 4 = v_2(N(E_{1,1}))$, so $Z = E_{1,1}$ is excluded and we must have
$$\bar\rho_{E_{a,b}, p} \simeq \bar\rho_{E_{1,0}, p}.$$

Let $M = K(x, y)$ be the degree-$8$ extension of $K$ obtained by adjoining a $3$-torsion point $(x, y)$ of $E_{1,-1}$ (BCDF 2019, Proof of Theorem 7(B)):
$$x^4 + 2 a_4(1,-1) x^2 + 4 a_6(1,-1) x - \tfrac{1}{3} a_4(1,-1)^2 = 0, \qquad y^2 = x^3 + a_4(1,-1) x + a_6(1,-1).$$
Setting $t = y - (1 + \alpha)$ and computing norms $N_{M/K}$ over $K_2$ (`verify_thirteen_thirteen_p.py`) gives
$$v_2(N_{M/K}(2)) = 8, \qquad v_2(N_{M/K}(x)) = 4, \qquad v_2(N_{M/K}(t)) = 7.$$
Since $\gcd(7, 8) = 1$, there is a unique prime $\mathfrak q' \mid 2$ of $M$, totally ramified of degree $e(\mathfrak q'/2) = 8$ over $K_2$, with residue field $\mathbb F_4$ and explicit uniformizer $\pi = 2/t$ ($v_{\mathfrak q'}(\pi) = 1$). Running Tate's algorithm directly over $M_{\mathfrak q'}$ (`verify_thirteen_thirteen_p.py`, matching BCDF's published Magma log `13-curveE_inertia.out`) gives:
- **$E_{1,-1}/M_{\mathfrak q'}$:** An explicit coordinate change $(U, R, S, T)$ with valuations $(v_{\mathfrak q'}(U), v_{\mathfrak q'}(R), v_{\mathfrak q'}(S), v_{\mathfrak q'}(T)) = (2, 4, 2, 0)$ yields a minimal model with $v_{\mathfrak q'}(\Delta') = 32 - 24 = 8$ and coefficient valuations
  $$(v_{\mathfrak q'}(a_1'),\ v_{\mathfrak q'}(a_2'),\ v_{\mathfrak q'}(a_3'),\ v_{\mathfrak q'}(a_4'),\ v_{\mathfrak q'}(a_6')) = (8,\ 8,\ 2,\ 3,\ 7).$$
  This passes Tate's Step 8 directly: $Y^2 + (a_3'/\pi^2)Y - (a_6'/\pi^4) \in \mathbb F_4[Y]$ is separable because $\operatorname{char}(\mathbb F_4) = 2$ and $v_{\mathfrak q'}(a_3') = 2$ gives nonzero derivative $a_3'/\pi^2 \ne 0$. Hence $E_{1,-1}/M_{\mathfrak q'}$ has Kodaira type $\mathrm{IV}^*$ ($m = 7$) and conductor exponent $v_{\mathfrak q'}(N(E_{1,-1}/M)) = 8 - 6 = 2$.
- **$E_{1,0}/M_{\mathfrak q'}$:** Minimizing to $v_{\mathfrak q'}(\Delta') = 8$ yields coefficient valuations $(6, 6, 2, 2, 3)$ and Step 6 cubic
  $$P(T) = T^3 + (1 + \alpha)T + (1 + \alpha) \in \mathbb F_4[T].$$
  In $\mathbb F_4$, $P'(T) = T^2 + (1 + \alpha) = (T + \alpha)^2$ has unique root $T = \alpha$, and $P(\alpha) = \alpha^3 + (1+\alpha)\alpha + (1+\alpha) = 1 + 1 + (1+\alpha) = 1 + \alpha \ne 0$. Hence $P(T)$ is separable over $\mathbb F_4$, giving Kodaira type $\mathrm{I}_0^*$ ($m = 5$) and conductor exponent $v_{\mathfrak q'}(N(E_{1,0}/M)) = 8 - 4 = 4$.

Now let $(a, b)$ be any coprime pair with $4 \mid a+b$ (which holds with huge margin when $32 \mid a+b$). Since $a$ is odd, the $\mathcal O_K$-isomorphism $(x, y) \mapsto (a^2 x, a^3 y)$ transforms $E_{a,b}$ into $\widetilde E_{a,b} : y^2 = x^3 + \tilde a_4 x + \tilde a_6$ with $\tilde a_4 \equiv a_4(1,-1) \pmod{4\mathcal O_K}$ and $\tilde a_6 \equiv a_6(1,-1) \pmod{4\mathcal O_K}$, so $v_{\mathfrak q'}(\tilde a_4 - a_4(1,-1)) \ge 16$ and $v_{\mathfrak q'}(\tilde a_6 - a_6(1,-1)) \ge 16$. Applying the exact same minimalizing transformation $(U, R, S, T)$ of $E_{1,-1}/M_{\mathfrak q'}$ to $\widetilde E_{a,b}$ yields a model with:
- $a_1'(\widetilde E_{a,b}) = a_1'(E_{1,-1})$ ($v_{\mathfrak q'} = 8 \ge 1$),
- $a_2'(\widetilde E_{a,b}) = a_2'(E_{1,-1})$ ($v_{\mathfrak q'} = 8 \ge 2$),
- $a_3'(\widetilde E_{a,b}) = a_3'(E_{1,-1})$ ($v_{\mathfrak q'} = 2$ identically!),
- $v_{\mathfrak q'}(a_4'(\widetilde E_{a,b}) - a_4'(E_{1,-1})) = v_{\mathfrak q'}((\tilde a_4 - a_4(1,-1))/U^4) \ge 16 - 8 = 8 > 3 \implies v_{\mathfrak q'}(a_4'(\widetilde E_{a,b})) = 3$,
- $v_{\mathfrak q'}(a_6'(\widetilde E_{a,b}) - a_6'(E_{1,-1})) = v_{\mathfrak q'}(((\tilde a_6 - a_6(1,-1)) + R(\tilde a_4 - a_4(1,-1)))/U^6) \ge 16 - 12 = 4 \implies v_{\mathfrak q'}(a_6'(\widetilde E_{a,b})) \ge 4$,
- $v_{\mathfrak q'}(\Delta'(\widetilde E_{a,b})) = 32 - 24 = 8$.

Because $v_{\mathfrak q'}(a_3') = 2$ is unchanged, the Step 8 quadratic $Y^2 + (a_3'/\pi^2)Y - (a_6'/\pi^4) \in \mathbb F_4[Y]$ remains separable in characteristic $2$, so $E_{a,b}/M_{\mathfrak q'}$ has Kodaira type $\mathrm{IV}^*$ and conductor exponent $v_{\mathfrak q'}(N(E_{a,b}/M)) = 2$.

Restricting $\bar\rho_{E_{a,b},p} \simeq \bar\rho_{E_{1,0},p}$ to $G_M$ and applying exactness of the $\mathfrak q'$-adic Artin conductor for $p \ge 5$ yields $2 = v_{\mathfrak q'}(N(E_{a,b}/M)) = v_{\mathfrak q'}(N(E_{1,0}/M)) = 4$, a contradiction. Thus $2 \nmid c$.

### Step 2c: Deduction of 4 | ab and exclusive matching with E_{1,0}

Since $2 \nmid c$, $a$ and $b$ have opposite parity, so $2 \mid ab$. Step 2a rules out $2 \parallel ab$, leaving $4 \mid ab$ unconditionally for every $n \ge 2$. Finally, for every prime $p \ge 5$, $p \ne 13$, $4 \mid ab$ gives $v_2(N(E_{a,b})) = 3 \ne 4 = v_2(N(E_{1,1}))$, eliminating $E_{1,1}$ and forcing $\bar\rho_{E_{a,b}, p} \simeq \bar\rho_{E_{1,0}, p}$ exclusively. This proves Parts (1) and (2). $\square$

---

## 3. Proof of Part (3): All-Prime Exclusion of p | φ_{13}(a,b)

For $p \in \{2, 3, 13\}$, $a^{13}+b^{13}=c^p$ has no nontrivial primitive solution at all. Let $p \ge 5$, $p \ne 13$, and suppose $p \mid \phi_{13}(a,b)$.

1. Since $\gcd(a,b) = 1$ and $p \ne 13$, every prime dividing $\phi_{13}(a,b)$ satisfies $p \equiv 1 \pmod{13}$ (in particular, $p \ge 53$), so $p$ splits completely in $\mathbb Q(\zeta_{13})$ and splits in $K = \mathbb Q(\sqrt{13})$ as $p\mathcal O_K = \mathfrak p_1 \mathfrak p_2$ with residue fields $\mathcal O_K/\mathfrak p_i \cong \mathbb F_p$.
2. Because $\phi_{13}(a,b) = \psi_{13}(a,b)\psi_{13}^\sigma(a,b)$, either $\mathfrak p_1 \mid \psi_{13}(a,b)$ or $\mathfrak p_1 \mid \psi_{13}^\sigma(a,b)$; in the latter case applying $\sigma$ gives $\mathfrak p_2 \mid \psi_{13}(a,b)$. Thus some split prime $\mathfrak p \in \{\mathfrak p_1, \mathfrak p_2\}$ divides $\psi_{13}(a,b)$.
3. At $\mathfrak p$, $K_{\mathfrak p} \cong \mathbb Q_p$. By BCDF (2019, Lemma 5), $E_{a,b}$ has bad multiplicative reduction at $\mathfrak p$ with $v_{\mathfrak p}(\Delta(E_{a,b})) = 2 v_{\mathfrak p}(\psi_{13}(a,b)) = 2p v_p(c)$ divisible by $p$. By Tate's $p$-adic uniformization, $\bar\rho_{E_{a,b},p}|_{G_{\mathbb Q_p}}$ is an extension of an unramified quadratic character $\mu$ ($\mu(\operatorname{Frob}_{\mathfrak p}) = \pm 1$) by $\chi_p \mu$.
4. Meanwhile, $\Delta(E_{1,0}) = 2^4 \cdot 3^{12} \cdot 13$ is coprime to $p \ge 53$, so $E_{1,0}$ has good reduction at $\mathfrak p$. Since $\bar\rho_{E_{1,0},p}|_{G_{\mathbb Q_p}} \simeq \bar\rho_{E_{a,b},p}|_{G_{\mathbb Q_p}}$ is reducible on inertia $I_{\mathfrak p}$, $E_{1,0}$ must be ordinary at $\mathfrak p$ with unique unramified quotient character $\lambda = \mu$ (unique because $\chi_p|_{I_{\mathfrak p}} \ne 1$). Hence $a_{\mathfrak p}(E_{1,0}) \equiv \pm 1 \pmod p$. By Hasse's bound, $|a_{\mathfrak p}(E_{1,0})| \le 2\sqrt{p} < p - 1$ for all $p \ge 53$, forcing exact equality
   $$a_{\mathfrak p}(E_{1,0}) = \pm 1 \qquad (\text{in particular, } a_{\mathfrak p}(E_{1,0}) \text{ is odd}).$$
5. On the other hand, in any commutative ring $R$ and any $A, B, C \in R$ with $A + B + C = 0$, the exact algebraic identity (`Beal.ThirteenThirteenP.two_torsion_splits_over_ring` in `ThirteenThirteenP.lean`)
   $$(x - 3(B - A))(x - 3(2A + B))(x + 3(A + 2B)) = x^3 + 27(AB + AC + BC)x - 27(2A^3 + 3A^2B - 3AB^2 - 2B^3)$$
   splits the $2$-torsion cubic of $E_{1,0}$ completely into linear factors. Since $p \equiv 1 \pmod{13}$ splits completely in $\mathbb Q(\zeta_{13})$, choosing a prime $\mathfrak P \mid \mathfrak p$ of $\mathbb Z[\zeta_{13}]$ yields a ring homomorphism $\mathbb Z[\zeta_{13}] \to \mathcal O_{\mathbb Q(\zeta_{13})}/\mathfrak P \cong \mathbb F_p$ extending $\mathcal O_K \to \mathcal O_K/\mathfrak p \cong \mathbb F_p$. Thus $A_{1,0}, B_{1,0}, C_{1,0}$ reduce into $\mathbb F_p$, giving full $\mathbb F_p$-rational $2$-torsion $E_{1,0}(\mathbb F_p)[2] \cong (\mathbb Z/2\mathbb Z)^2$. Therefore $4 \mid \#E_{1,0}(\mathbb F_p) = p + 1 - a_{\mathfrak p}(E_{1,0})$, so $a_{\mathfrak p}(E_{1,0})$ is even, contradicting $a_{\mathfrak p}(E_{1,0}) = \pm 1$.

Hence $p \nmid \phi_{13}(a,b)$ for every prime $p$. Since $a^{13}+b^{13} = (a+b)\phi_{13}(a,b) = c^p$, $p \mid c$ forces $p \mid a+b$. $\square$

---

## 4. Proof of Part (4): Density-1 Exclusion of p | c Across Split and Inert Primes

Suppose $p \ge 5$, $p \ne 13$, and $p \mid c$ in a nontrivial primitive solution $(a,b,c)$ to $a^{13}+b^{13}=c^p$. By Part (3), $p \mid a+b$, so $b \equiv -a \pmod p$ with $p \nmid a$, and $p \nmid \phi_{13}(a,b) = N_{K/\mathbb Q}(\psi_{13}(a,b))$. Hence for every prime $\mathfrak p \mid p$ of $\mathcal O_K$, both $E_{a,b}$ and $E_{1,0}$ have good reduction at $\mathfrak p$, and the scaling $(x,y) \mapsto (a^2 x, a^3 y)$ over $\mathcal O_K/\mathfrak p$ gives an isomorphism of reductions
$$E_{a,b} \bmod \mathfrak p \cong E_{1,-1} \bmod \mathfrak p \qquad \text{over } k(\mathfrak p).$$

### Local good-reduction trace congruence at both split and inert primes

Let $\mathfrak p \mid p$ be any prime of $\mathcal O_K$. Since $p \ne 13$, the completion $K_{\mathfrak p}/\mathbb Q_p$ is **unramified** ($e = 1$, $f \in \{1, 2\}$), and $p \ge 5$ satisfies $e = 1 < p - 1$:
- If $E/K_{\mathfrak p}$ has good **ordinary** reduction, its Néron model $\mathcal E/\mathcal O_{K_{\mathfrak p}}$ sits in the connected–étale exact sequence $0 \to \mathcal E[p]^0 \to \mathcal E[p] \to \mathcal E[p]^{\text{ét}} \to 0$, giving a reducible inertia action with characters $\chi_p$ and $1$ and a unique unramified quotient character $\lambda$ (unique since $\chi_p|_{I_{\mathfrak p}} \ne 1$ for $e = 1, p \ge 3$). On $\tilde E[p](\bar{\mathbb F}_p)$, the $q_{\mathfrak p}$-power Frobenius ($q_{\mathfrak p} = N(\mathfrak p) \in \{p, p^2\}$) satisfies $\pi_{\mathfrak p}^2 - a_{\mathfrak p}(E)\pi_{\mathfrak p} + q_{\mathfrak p} = 0$, so $\lambda(\operatorname{Frob}_{\mathfrak p})^2 \equiv a_{\mathfrak p}(E)\lambda(\operatorname{Frob}_{\mathfrak p}) \pmod p$, whence $\lambda(\operatorname{Frob}_{\mathfrak p}) \equiv a_{\mathfrak p}(E) \pmod p$ (nonzero).
- If $E/K_{\mathfrak p}$ has good **supersingular** reduction, $\mathcal E[p]$ has no rank-$p$ finite flat subgroup scheme over $\mathcal O_{K_{\mathfrak p}}$ (by Oort–Tate/Raynaud, for $e = 1$ any rank-$p$ finite flat group scheme is étale or multiplicative, neither of which embeds into a connected-connected supersingular $\tilde E[p]$). By Raynaud (1974, Corollary 3.4.4, applicable since $e = 1 < p - 1$), $\bar\rho_{E,p}|_{I_{\mathfrak p}} \simeq \psi_2 \oplus \psi_2^p$ is irreducible, and $a_{\mathfrak p}(E) \equiv 0 \pmod p$.

Therefore, $\bar\rho_{E_{a,b},p}|_{G_{K_{\mathfrak p}}} \simeq \bar\rho_{E_{1,0},p}|_{G_{K_{\mathfrak p}}}$ forces both reductions to have the same ordinary/supersingular type and forces
$$a_{\mathfrak p}(E_{1,-1}) = a_{\mathfrak p}(E_{a,b}) \equiv a_{\mathfrak p}(E_{1,0}) \pmod p$$
for **every** prime $\mathfrak p \mid p$ of $\mathcal O_K$ (split or inert!).

**Immediate unconditional exclusion of $p = 5, 7, 11$:** The primes $5, 7, 11$ are inert in $K$, and direct point counting over $\mathbb F_{p^2}$ (`verify_thirteen_thirteen_p.py`) gives:
- $p = 5$: $a_{(5)}(E_{1,-1}) = -2$, $a_{(5)}(E_{1,0}) = -6$, difference $4 \not\equiv 0 \pmod 5$;
- $p = 7$: $a_{(7)}(E_{1,-1}) = -11$, $a_{(7)}(E_{1,0}) = -5$, difference $-6 \not\equiv 0 \pmod 7$;
- $p = 11$: $a_{(11)}(E_{1,-1}) = -15$, $a_{(11)}(E_{1,0}) = 15$, difference $-30 \not\equiv 0 \pmod{11}$.

Thus $p \mid c$ is impossible for $p \in \{2, 3, 5, 7, 11, 13\}$ unconditionally (without GRH).

Now assume $p \ge 17$:
- **If $p$ splits in $K$ ($p\mathcal O_K = \mathfrak p_1 \mathfrak p_2$):** Hasse's bound gives $|a_{\mathfrak p_i}(E_{1,-1}) - a_{\mathfrak p_i}(E_{1,0})| \le 4\sqrt{p} < p$ for every $p \ge 17$, forcing exact simultaneous trace equality at both primes:
  $$a_{\mathfrak p_1}(E_{1,-1}) = a_{\mathfrak p_1}(E_{1,0}) \qquad \text{and} \qquad a_{\mathfrak p_2}(E_{1,-1}) = a_{\mathfrak p_2}(E_{1,0}).$$
- **If $p$ is inert in $K$ ($\mathfrak p = p\mathcal O_K$):** Hasse's bound over $\mathbb F_{p^2}$ gives $|a_{\mathfrak p}(E_{1,-1}) - a_{\mathfrak p}(E_{1,0})| \le 4p$, forcing
  $$a_{\mathfrak p}(E_{1,-1}) - a_{\mathfrak p}(E_{1,0}) = k p \qquad \text{for some } k \in \{-4, -3, -2, -1, 0, 1, 2, 3, 4\}.$$

### Non-CM and pairwise Goursat non-entanglement across all 4 conjugates

Write $(C_0, C_1, C_2, C_3) := (E_{1,-1}, E_{1,-1}^\sigma, E_{1,0}, E_{1,0}^\sigma)$ over $K$. At the split primes $\mathfrak q_1^{(q)}$ above $q \in \{17, 23, 29\}$ (defined by $\alpha \equiv 5 \pmod{17}$, $\alpha \equiv 9 \pmod{23}$, $\alpha \equiv 10 \pmod{29}$), direct point counting (`verify_thirteen_thirteen_p.py`) gives:
- $q = 17$: $(a_{\mathfrak q_1}(C_0), a_{\mathfrak q_1}(C_1), a_{\mathfrak q_1}(C_2), a_{\mathfrak q_1}(C_3)) = (-3,\ 1,\ -5,\ -1)$;
- $q = 23$: $(-9,\ -3,\ -9,\ 5)$;
- $q = 29$: $(-7,\ 5,\ -3,\ 1)$.

1. **Non-CM certification:** At $q = 17$, the Frobenius endomorphism discriminants $a_{\mathfrak q}^2 - 4q$ for $E_{1,-1}$ at the two split primes above $17$ are $-59$ and $-67$ (distinct negative primes), and for $E_{1,0}$ are $-43$ and $-67$ (distinct negative primes). A CM elliptic curve over $K$ has all ordinary Frobenius discriminants in a single quadratic imaginary order, so none of $C_0, C_1, C_2, C_3$ has complex multiplication.
2. **Pairwise projective non-entanglement for all $\ell \ge 5$:** If two curves $C_i, C_j$ ($i < j$) had projectively isomorphic mod-$\ell$ representations over $K$, then $\bar\rho_{C_j,\ell} \simeq \bar\rho_{C_i,\ell} \otimes \eta$ for a character $\eta : G_K \to \bar{\mathbb F}_\ell^\times$. Comparing determinants (both equal $\chi_\ell|_{G_K}$) forces $\eta^2 = 1$, hence $a_{\mathfrak q}(C_i)^2 \equiv a_{\mathfrak q}(C_j)^2 \pmod \ell$ for every good prime $\mathfrak q \nmid 2\cdot 13\cdot \ell$. However, for all $6$ pairs $0 \le i < j \le 3$,
   $$\gcd_{q \in \{17, 23, 29\}}\!\big(a_{\mathfrak q_1^{(q)}}(C_i)^2 - a_{\mathfrak q_1^{(q)}}(C_j)^2\big) = 8 = 2^3$$
   (`Beal.ThirteenThirteenP.non_cm_and_goursat_non_entanglement` in `ThirteenThirteenP.lean`), indivisible by every prime $\ell \ge 5$.

### Wreath-product Serre–Goursat–Chebotarev over ℚ

By Serre's Open Image Theorem over $K$ (Serre 1972, *Invent. Math.* 15, Theorem 2), there exists a bound $B \ge 13$ such that for every prime $\ell > B$ and every $i \in \{0, 1, 2, 3\}$, $\bar\rho_{C_i,\ell}(G_K) = \mathrm{GL}_2(\mathbb F_\ell)$. For any such prime $\ell > B$, let $L_\ell = K(C_0[\ell], C_1[\ell], C_2[\ell], C_3[\ell])$. Because $\{C_0, C_1, C_2, C_3\}$ is stable under $\sigma \in \Gal(K/\mathbb Q)$, $L_\ell/\mathbb Q$ is Galois.

1. **Structure of $H_\ell := \Gal(L_\ell / K)$:** By the Weil pairing, $H_\ell$ embeds into
   $$\Delta_\ell := \{(g_0, g_1, g_2, g_3) \in \mathrm{GL}_2(\mathbb F_\ell)^4 : \det g_0 = \det g_1 = \det g_2 = \det g_3\}.$$
   Let $S_\ell := H_\ell \cap \mathrm{SL}_2(\mathbb F_\ell)^4$. Because $[\mathrm{GL}_2(\mathbb F_\ell), \mathrm{GL}_2(\mathbb F_\ell)] = \mathrm{SL}_2(\mathbb F_\ell)$, $S_\ell$ projects onto every factor $\mathrm{SL}_2(\mathbb F_\ell)$. By Goursat's lemma and the simplicity of $\mathrm{PSL}_2(\mathbb F_\ell)$ ($\ell \ge 5$), pairwise projective non-entanglement implies that the image of $S_\ell$ in $\mathrm{PSL}_2(\mathbb F_\ell)^4$ is all of $\mathrm{PSL}_2(\mathbb F_\ell)^4$, so $S_\ell \cdot \{\pm I\}^4 = \mathrm{SL}_2(\mathbb F_\ell)^4$. Taking derived subgroups (since $\{\pm I\}^4$ is central and $\mathrm{SL}_2(\mathbb F_\ell)$ is perfect for $\ell \ge 5$) gives $S_\ell \ge [S_\ell, S_\ell] = [\mathrm{SL}_2(\mathbb F_\ell)^4, \mathrm{SL}_2(\mathbb F_\ell)^4] = \mathrm{SL}_2(\mathbb F_\ell)^4$. Since $\det(H_\ell) = \chi_\ell(G_K) = \mathbb F_\ell^\times$ (as $\ell \ne 13$), we obtain $H_\ell = \Delta_\ell$.
2. **Linear disjointness across finite prime sets:** Let $S = \{\ell_1, \dots, \ell_r\}$ be any finite set of distinct primes with $\ell_i > B$ (in particular $\ell_i \ge 17$, $\ell_i \ne 13$), and set $L_S = L_{\ell_1} \cdots L_{\ell_r}$. The Jordan–Hölder factors of $\Delta_\ell$ are $\mathrm{PSL}_2(\mathbb F_\ell)$ (distinct across distinct $\ell_i$) and abelian factors, while the abelianization $\Delta_\ell^{\mathrm{ab}} = \Delta_\ell / \mathrm{SL}_2(\mathbb F_\ell)^4 \cong \mathbb F_\ell^\times$ is cut out by the cyclotomic subfield $K(\zeta_\ell)$. Since $K(\zeta_{\ell_1}), \dots, K(\zeta_{\ell_r})$ are linearly disjoint over $K$ (as $\ell_i \ne 13$), the fields $L_{\ell_1}, \dots, L_{\ell_r}$ are linearly disjoint over $K$, giving
   $$H_S := \Gal(L_S / K) \cong \prod_{i=1}^r \Delta_{\ell_i}.$$
3. **Forbidden coset fractions in $G_S := \Gal(L_S / \mathbb Q)$:**
   - **Split coset ($H_S$):** For each prime $\ell \in S$, every determinant-trace fiber $\{X \in \mathrm{GL}_2(\mathbb F_\ell) : \det X = d,\ \operatorname{tr} X = t\}$ has size $\ell^2 + (r - 1)\ell \le \ell^2 + \ell$, where $r \in \{0, 1, 2\}$ is the number of roots of $T^2 - tT + d$ in $\mathbb F_\ell$. Dividing by $|\mathrm{SL}_2(\mathbb F_\ell)| = \ell(\ell^2 - 1)$ gives probability at most $1/(\ell - 1)$ per trace match. In $\Delta_\ell$, simultaneous equality $\operatorname{tr} g_0 = \operatorname{tr} g_2$ and $\operatorname{tr} g_1 = \operatorname{tr} g_3$ holds on a fraction at most $1/(\ell - 1)^2$ of $\Delta_\ell$, so across $H_S$ the split forbidden set has fraction at most $\prod_{i=1}^r (\ell_i - 1)^{-2}$.
   - **Inert coset ($G_S \setminus H_S$):** Fix any single element $\tau_0 \in G_S \setminus H_S$ (so $\tau_0|_K = \sigma$). Every element of $G_S \setminus H_S$ is uniquely of the form $\gamma = h \tau_0$ with $h = (h^{(1)}, \dots, h^{(r)}) \in \prod_{i=1}^r \Delta_{\ell_i}$, projecting independently to $\gamma_i = h^{(i)} \tau_{0,i} \in G_{\ell_i} \setminus H_{\ell_i}$. Fix $\ell = \ell_i \in S$ and choose $\mathbb F_\ell$-bases of $C_0[\ell], C_2[\ell]$, transferring them via $\tau_{0,i}$ to $C_1[\ell], C_3[\ell]$. Then $\tau_{0,i}$ maps $C_0[\ell] \xrightarrow{I} C_1[\ell] \xrightarrow{A_0} C_0[\ell]$ and $C_2[\ell] \xrightarrow{I} C_3[\ell] \xrightarrow{A_2} C_2[\ell]$ where $\tau_{0,i}^2 = (A_0, A_0, A_2, A_2) \in \Delta_\ell$ satisfies $\det A_0 = \det A_2$. For $h^{(i)} = (g_0, g_1, g_2, g_3) \in \Delta_\ell$ with common determinant $d \in \mathbb F_\ell^\times$, direct composition gives
     $$\gamma_i^2|_{C_0[\ell]} = g_0 A_0 g_1, \qquad \gamma_i^2|_{C_2[\ell]} = g_2 A_2 g_3, \qquad D := \det(g_0 A_0 g_1) = \det(g_2 A_2 g_3) = d^2 \det A_0 \in \mathbb F_\ell^\times.$$
     For an inert prime $p \nmid 2\cdot 13\cdot \ell$ with $\operatorname{Frob}_p = \gamma$ (up to conjugacy), $\operatorname{Frob}_{\mathfrak p} = \operatorname{Frob}_p^2$ satisfies $\det(\operatorname{Frob}_{\mathfrak p}) = p^2 \equiv D \pmod \ell$, so $a_{\mathfrak p}(E_{1,-1}) - a_{\mathfrak p}(E_{1,0}) = kp$ ($|k| \le 4$) forces
     $$\big(\operatorname{tr}(g_0 A_0 g_1) - \operatorname{tr}(g_2 A_2 g_3)\big)^2 \equiv k^2 D \pmod \ell \qquad \text{for some } k \in \{0, \pm 1, \pm 2, \pm 3, \pm 4\}.$$
     Holding $(g_0, g_1, g_2)$ fixed, as $g_3$ ranges uniformly over $\det^{-1}(d)$ (size $|\mathrm{SL}_2(\mathbb F_\ell)|$), the product $X = g_2 A_2 g_3$ ranges uniformly over $\det^{-1}(D)$ (since $g_2 A_2$ is invertible). For each fixed $t_0 = \operatorname{tr}(g_0 A_0 g_1)$, there are at most $1 + 2\cdot 4 = 9$ values of $t_2 = \operatorname{tr}(X) \in \mathbb F_\ell$ satisfying $(t_0 - t_2)^2 = k^2 D$ for some $|k| \le 4$. Each such value occurs on at most $\ell^2 + \ell$ matrices in $\det^{-1}(D)$, so the fraction of $h^{(i)} \in \Delta_\ell$ satisfying the inert collision condition is at most
     $$\frac{9(\ell^2 + \ell)}{\ell(\ell^2 - 1)} = \frac{9}{\ell - 1}$$
     (`Beal.ThirteenThirteenP.inert_coset_density_bound` in `ThirteenThirteenP.lean`). By independence across $S$, the forbidden subset of the inert coset $G_S \setminus H_S$ has fraction at most $\prod_{i=1}^r \frac{9}{\ell_i - 1}$.

Combining both cosets (each of size $\frac{1}{2}|G_S|$) and applying Chebotarev's Density Theorem to the Galois extension $L_S/\mathbb Q$, the upper natural density of primes $p \ge 17$ (split or inert) admitting a nontrivial primitive solution to $a^{13}+b^{13}=c^p$ with $p \mid c$ is bounded above by
$$\frac{1}{2}\prod_{i=1}^r \frac{1}{(\ell_i - 1)^2} + \frac{1}{2}\prod_{i=1}^r \frac{9}{\ell_i - 1} \le \prod_{i=1}^r \frac{9}{\ell_i - 1}.$$
Because $\ell_i > B \ge 13$ gives $9/(\ell_i - 1) \le 9/16 < 1$ and there are infinitely many primes, taking $r \to \infty$ forces the upper natural density to be $0$. Hence $p \mid c$ is excluded on a set of primes of natural density $1$. $\square$

---

## 5. Verification Summary and Remaining Gap

- **Lean 4 formalization ([ThirteenThirteenP.lean](../lean/ThirteenThirteenP.lean)):** Certifies with standard axioms only:
  - `specializations_invariants`: exact $a_4, a_6, c_4, \Delta, j$ for $E_{1,-1}, E_{1,0}, E_{1,1}$;
  - `tate_2ab_and_twist_type_IV`, `tate_4ab_type_III`, `tate_4apb_type_III`, `tate_E11_and_twist`: universal $\mathbb Z[\alpha]$ Tate Step 3/4/5 certificates across all integers $k, m \in \mathbb Z$;
  - `two_torsion_splits_over_ring`: exact $2$-torsion splitting identity over any commutative ring with $A + B + C = 0$;
  - `non_cm_and_goursat_non_entanglement`: $q = 17$ non-CM discriminants and all $6$ pairwise $\gcd = 8$ non-entanglement bounds for every prime $\ell \ge 5$;
  - `inert_coset_density_bound`: exact algebraic bound $9(\ell^2+\ell)/(\ell(\ell^2-1)) = 9/(\ell-1) \le 9/10$ for $\ell \ge 11$.
- **Independent Python verifier ([verify_thirteen_thirteen_p.py](../scripts/verify_thirteen_thirteen_p.py)):** Independently derives $a_4(a,b), a_6(a,b)$ from $\mathbb Z[\zeta_{13}]$, verifies all $48$ coprime classes mod $8$, executes exact Tate's algorithm in the degree-$8$ field $M$ confirming $E_{1,-1}/M_{\mathfrak q'}$ (`IV*`, $v_{\mathfrak q'}(N) = 2$) and $E_{1,0}/M_{\mathfrak q'}$ (`I_0*`, $v_{\mathfrak q'}(N) = 4$), confirms $4 \mid \#E_{1,0}(\mathbb F_p)$ at both split primes for all $99/99$ primes $p \equiv 1 \pmod{13}$ in $[17, 10\,000]$, confirms $0/3$ collisions at $p \in \{5, 7, 11\}$, **$0/609$ full collisions** across all split primes in $[17, 10\,000]$, and **$0/20$ collisions** across all inert primes in $[17, 200]$.
- **Remaining gap for $(13, 13, p)$:** The first-case branch matching the trivial solution $(1, 0, 1) \mapsto E_{1,0}$ ($4 \mid ab$, $2 \nmid c$, $13 \nmid c$, $p \nmid c$, $\bar\rho_{E_{a,b},p} \simeq \bar\rho_{E_{1,0},p}$) and the natural-density-$0$ set of trace-collision primes in the second case remain open for general primes $p \ge 7$ (with $p = 7$ solved under GRH by Best–Dahmen–Freitas 2025).
