# Unconditional $4 \mid ab$ for Beal's Signature $(11, 11, n)$ ($a^{11} + b^{11} = c^n$)

Let $n \ge 2$ be any integer and let $(a, b, c) \in \mathbb Z^3$ be any nontrivial primitive integer solution ($abc \ne 0$, $\gcd(a, b, c) = 1$) to the generalized Fermat equation
$$
a^{11} + b^{11} = c^n.
$$
(Because odd eleventh powers preserve sign, every placement of a primitive positive Beal equality with two eleventh powers—$A^{11} + B^{11} = C^n$, $A^{11} + C^n = B^{11}$, or $C^n + B^{11} = A^{11}$—reduces to this equation.)

In *On Darmon's program for the generalized Fermat equation, I* (Billerey–Chen–Dieulefait–Freitas, *J. Reine Angew. Math.* 2025; `arXiv:2205.15861v5`, Theorem 1.1 / `T:main11`), the authors proved via a multi-Frey approach over $K = \mathbb Q(\zeta_{11})^+$—combining the Type-1 Freitas elliptic curve $F_{a,b} = E_{(a,b)}^{(1,2)}$ and Kraus's genus-$5$ hyperelliptic Jacobian $J_{11}(a,b)$—that every nontrivial primitive solution satisfies $2 \nmid a + b$ (equivalently $2 \mid ab$) and $11 \nmid a + b$ (equivalently $11 \nmid c$) for all $n \ge 2$. Here we upgrade $2 \mid ab$ unconditionally to **$4 \mid ab$** for **every** integer $n \ge 2$ (at unrestricted height and prime support, in both first and second cases), by twisting the Type-2 Freitas elliptic curve $E_{(a,b)}^{(1,2,4)}$ by $-11\epsilon_4$ over $K$ and resolving the resulting $2$-dimensional depth-zero supercuspidal Hilbert newform space via exact Brandt matrices on the definite quaternion algebra $B = (-1, -1)_K$. [Lean 4 certificate](../lean/ElevenElevenPTwist.lean) · [Verification script](../scripts/verify_eleven_eleven_p_twist.py) · [Research record](../research/results/signatures.md#four-divides-ab-for-11-11-n)

**Theorem.** For every integer $n \ge 2$, every nontrivial primitive integer solution $(a, b, c)$ ($abc \ne 0$, $\gcd(a, b, c) = 1$) to $a^{11} + b^{11} = c^n$ satisfies
$$
4 \mid ab \qquad \text{(together with } 2 \nmid c \text{ and } 11 \nmid c\text{)}.
$$

---

## 1. Setup and Reported Input

Let $K = \mathbb Q(\zeta_{11})^+ = \mathbb Q(\omega_1)$ where $\omega_j = \zeta_{11}^j + \zeta_{11}^{-j} = 2\cos(2\pi j/11)$. Then:
- $[K : \mathbb Q] = 5$ (odd and prime), $\mathcal O_K = \mathbb Z[\omega_1]$ with defining minimal polynomial
  $$
  \omega_1^5 + \omega_1^4 - 4\omega_1^3 - 3\omega_1^2 + 3\omega_1 + 1 = 0,
  $$
  discriminant $\operatorname{disc}(K) = 11^4 = 14\,641$, and narrow class number $h^+(K) = 1$ (BCDF Vol. I, §10.1, `L3300`).
- The rational prime $2$ is inert in $K$: $\mathfrak q_2 = (2)$ is the unique prime above $2$, with residue field $\mathbb F_{\mathfrak q_2} = \mathbb F_2[\omega_1]/(\omega_1^5 + \omega_1^4 + \omega_1^2 + \omega_1 + 1) \cong \mathbb F_{32}$ and $\#\mathbb F_{\mathfrak q_2}^\times = 31$.
- The rational prime $11$ is totally ramified in $K$: $(11) = \mathfrak q_{11}^5$ with unique prime $\mathfrak q_{11} = (\omega_1 - 2) = (2 - \omega_1)$, totally positive uniformizer $\pi_{11}^+ := 2 - \omega_1$ ($N_{K/\mathbb Q}(\pi_{11}^+) = 11$, $\operatorname{Tr}_{K/\mathbb Q}(\pi_{11}^+) = 11$), and residue field $\mathbb F_{\mathfrak q_{11}} \cong \mathbb F_{11}$. Moreover, every difference $\omega_j - \omega_k$ ($0 \le j < k \le 5$, setting $\omega_0 = 2$) has $N_{K/\mathbb Q}(\omega_j - \omega_k) = \pm 11$ and therefore generates $\mathfrak q_{11}$.
- The element
  $$
  \epsilon_4 := -\omega_1^4 - \omega_1^3 + 3\omega_1^2 + 3\omega_1 \in \mathcal O_K^\times
  $$
  (one of the fundamental units listed in BCDF Vol. I, `L3290`) is a global unit of norm $+1$, with explicit inverse $\epsilon_4^{-1} = -\omega_4 = -2 + 4\omega_1^2 - \omega_1^4$ (`Beal.ElevenElevenPTwist.eps4_is_unit`).

**Reported input from the literature:**
1. **Small and Fermat exponents:** $x^{11} + y^{11} = z^2$ and $x^{11} + y^{11} = z^3$ have no nontrivial primitive solutions by Darmon–Merel (1997, *J. Reine Angew. Math.* 490); $x^{11} + y^{11} = z^{11}$ has no nontrivial solutions by Wiles (1995).
2. **Parity and $11$-adic non-divisibility:** By Billerey–Chen–Dieulefait–Freitas (2025, `arXiv:2205.15861v5`, Theorem `T:main11`), every nontrivial primitive solution to $x^{11} + y^{11} = z^n$ ($n \ge 2$) satisfies $2 \nmid a + b$ (hence $2 \mid ab$ and $2 \nmid c$) and $11 \nmid a + b$ (hence $11 \nmid c$).
3. **Modularity of elliptic curves over totally real fields:** By Thorne (2016, *Math. Ann.* 364, Theorem 1.1), if $K$ is a totally real field with $5 \notin (K^\times)^2$ and $E/K$ is an elliptic curve having no $K$-rational $5$-isogeny, then $E$ is modular. (Independently, Freitas–Le Hung–Siksek 2015, *Invent. Math.* 201, Theorem 3 gives modularity whenever $\bar\rho_{E, 5}|_{G_{K(\zeta_5)}}$ is absolutely irreducible.)
4. **Hilbert level lowering:** By Freitas–Siksek (2015, *Compos. Math.* 151, Theorem 7; `arXiv:1307.3162`, assembling Fujiwara 2006, Jarvis 1999 & 2004, and Rajaei 2001), let $K$ be a totally real field, $E/K$ a modular elliptic curve of conductor $\mathcal N$, and $p \ge 5$ a rational prime such that: (i) $e(\mathfrak q/p) < p - 1$ for all $\mathfrak q \mid p$ and $\mathbb Q(\zeta_p)^+ \not\subseteq K$; (ii) $\bar\rho_{E,p}$ is irreducible; (iii) $E$ is semistable at all $\mathfrak q \mid p$; and (iv) $p \mid \operatorname{ord}_{\mathfrak q}(\Delta_{\mathfrak q})$ for all $\mathfrak q \mid p$. Setting $\mathcal M_p = \prod_{\mathfrak q \parallel \mathcal N,\; p \mid \operatorname{ord}_{\mathfrak q}(\Delta_{\mathfrak q})} \mathfrak q$ and $\mathcal N_p = \mathcal N / \mathcal M_p$, there exists a Hilbert eigenform $g$ of parallel weight $2$, trivial character, and level $\mathcal N_p$ (hence a Hilbert newform of level dividing $\mathcal N_p$) and a prime $\mathfrak P \mid p$ of its coefficient field $K_g$ such that $\bar\rho_{E,p} \simeq \bar\rho_{g,\mathfrak P}$. (For $p \ge 7$, Breuil–Diamond 2014, *Ann. Sci. ÉNS* 47, Theorem 3.2.2 also applies directly with prescribed inertial types.)

---

## 2. Reduction to Prime Exponents $p \ge 5$, $p \ne 11$ with $2 \parallel ab$ and $11 \nmid a + b$

If $n \ge 2$ is divisible by $2$, $3$, or $11$, no nontrivial primitive solution exists, so the theorem holds vacuously. Otherwise $n$ has a prime divisor $p \ge 5$ with $p \ne 11$; replacing $c$ by $c^{n/p}$ yields a nontrivial primitive solution $(a, b, c)$ to
$$
a^{11} + b^{11} = c^p, \qquad p \ge 5,\quad p \ne 11.
$$
By BCDF Theorem `T:main11`, $2 \mid ab$ and $11 \nmid a + b$. Suppose for contradiction that **$2 \parallel ab$**. By symmetry in $(a, b)$, we may write
$$
a = 2k + 1, \qquad b = 4m + 2 \qquad (k, m \in \mathbb Z),
$$
so that $a^2 + b^2 \equiv 5 \pmod 8$ and $ab \equiv \pm 2 \pmod 8$ (in particular, $a^2 + b^2 \equiv 1 \pmod 4$ and $ab \equiv 2 \pmod 4$).

---

## 3. The Twisted Type-2 Freitas Curve $E_{(a,b)}^{(1,2,4), (-11\epsilon_4)}$ and Its Local Conductors

In $K = \mathbb Q(\zeta_{11})^+$, the cyclotomic factorization is
$$
a^{11} + b^{11} = (a + b)\prod_{k=1}^5 f_k(a, b), \qquad f_k(a, b) := a^2 + \omega_k ab + b^2.
$$
Consider the Type-2 Freitas triple $(k_1, k_2, k_3) = (1, 2, 4)$ (which belongs to a $5$-curve Galois orbit $\{(1,2,4),(1,2,5),(1,3,5),(2,3,4),(3,4,5)\}$ uniquely exhibiting the Type-$\mathrm{IV}$ conductor drop below; all $10$ Type-1 curves and the $(1,2,3)$ orbit stay at $\mathfrak q_2^3$ across all $128$ local twists):
$$
A := (\omega_4 - \omega_2)\,f_1(a,b), \qquad B := (\omega_1 - \omega_4)\,f_2(a,b), \qquad C := (\omega_2 - \omega_1)\,f_4(a,b).
$$
These satisfy $A + B + C = 0$ identically (`Beal.ElevenElevenPTwist.freitas_ABC_sum_zero`). Define the global twist parameter $\delta := -11\epsilon_4 \in \mathcal O_K$ and the twisted Frey elliptic curve over $K$:
$$
E^{(\delta)} := E_{(a,b)}^{(1,2,4),(-11\epsilon_4)} \;:\; Y^2 = X(X - \delta A)(X + \delta B) = X^3 + a_2 X^2 + a_4 X,
$$
where $a_2 = \delta(B - A)$ and $a_4 = -\delta^2 A B$. Its discriminant satisfies the exact identity (`Beal.ElevenElevenPTwist.twisted_disc_identity`)
$$
\Delta(E^{(\delta)}) = 16\,\delta^6 (A B C)^2.
$$

### 3.1 Primes $\mathfrak q \nmid 2 \cdot 11$ (semistable with $p \mid v_{\mathfrak q}(\Delta_{\min})$)

Let $\mathfrak q \nmid 2 \cdot 11$ be a prime of $\mathcal O_K$. Since $\omega_j - \omega_k$ and $\delta = -11\epsilon_4$ are $\mathfrak q$-adic units, any common divisor $\mathfrak q \mid \gcd(A, B)$ divides both $f_1(a,b)$ and $f_2(a,b)$, hence divides $(\omega_1 - \omega_2)ab$, forcing $\mathfrak q \mid ab$ and then $\mathfrak q \mid a^2 + b^2$, contradicting $\gcd(a, b) = 1$. The same argument shows $A, B, C$ are pairwise coprime away from $\mathfrak q_{11}$.

Consequently, $E^{(\delta)}$ is semistable at every $\mathfrak q \nmid 2 \cdot 11$, with good reduction if $\mathfrak q \nmid f_1 f_2 f_4$ and minimal multiplicative reduction if $\mathfrak q \mid f_1 f_2 f_4$. Because $a+b, f_1, \dots, f_5$ are pairwise coprime away from $\mathfrak q_{11}$ and their product is $a^{11}+b^{11} = c^p$, every prime $\mathfrak q \nmid 2 \cdot 11$ dividing $f_1 f_2 f_4$ satisfies $v_{\mathfrak q}(f_1 f_2 f_4) = v_{\mathfrak q}(c^p) = p\,v_{\mathfrak q}(c)$, so
$$
v_{\mathfrak q}(\Delta_{\min}(E^{(\delta)})) = 2 v_{\mathfrak q}(f_1 f_2 f_4) = 2 p\,v_{\mathfrak q}(c) \equiv 0 \pmod p.
$$

### 3.2 Good reduction and constant trace at $\mathfrak q_{11}$ ($11 \nmid a + b$)

Since $\omega_k \equiv 2 \pmod{\mathfrak q_{11}}$, we have $f_k(a,b) \equiv (a+b)^2 \not\equiv 0 \pmod{\mathfrak q_{11}}$ for $k \in \{1, 2, 4\}$. Because each $\omega_j - \omega_k$ generates $\mathfrak q_{11}$, we get $v_{\mathfrak q_{11}}(A) = v_{\mathfrak q_{11}}(B) = v_{\mathfrak q_{11}}(C) = 1$. With $\pi_{11} := \omega_1 - 2$ ($v_{\mathfrak q_{11}}(\pi_{11}) = 1$), the defining polynomial gives $\pi_{11}^5 + 11\pi_{11}^4 + 44\pi_{11}^3 + 77\pi_{11}^2 + 55\pi_{11} + 11 = 0$, so $-11 / \pi_{11}^5 \equiv 1 \pmod{\mathfrak q_{11}}$, while $\epsilon_4 \equiv 5 \pmod{\mathfrak q_{11}}$ and $(\omega_k - 2)/\pi_{11} \equiv k^2 \pmod{\mathfrak q_{11}}$. Thus $v_{\mathfrak q_{11}}(\delta A) = v_{\mathfrak q_{11}}(\delta B) = 6$, and scaling $(X, Y) \mapsto (\pi_{11}^6 X, \pi_{11}^9 Y)$ divides $\Delta(E^{(\delta)})$ by $\pi_{11}^{36}$, yielding an integral model at $\mathfrak q_{11}$ whose reduction modulo $\mathfrak q_{11}$ is
$$
\widetilde E^{(\delta)}/\mathbb F_{11} \;:\; Y^2 = X\bigl(X - 5(a+b)^2\bigr)\bigl(X + 2(a+b)^2\bigr).
$$
Since $s := (a+b) \bmod 11 \in \mathbb F_{11}^\times$, the scaling $(X, Y) \mapsto (s^2 X, s^3 Y)$ is an $\mathbb F_{11}$-isomorphism onto the **constant** nonsingular elliptic curve $Y^2 = X(X - 5)(X + 2)$ over $\mathbb F_{11}$ ($\Delta \equiv 16(5 \cdot 2 \cdot 7)^2 \equiv 3 \not\equiv 0 \pmod{11}$). Direct point counting (`Beal.ElevenElevenPTwist.good_reduction_trace_at_11`, cross-checked over all $110$ pairs $(a,b) \bmod 11$ with $11 \nmid a+b$ in `verify_eleven_eleven_p_twist.py`) gives $\#\widetilde E^{(\delta)}(\mathbb F_{11}) = 16$, whence $E^{(\delta)}$ has **good reduction at $\mathfrak q_{11}$** with constant Frobenius trace
$$
a_{\mathfrak q_{11}}(E^{(\delta)}) = 11 + 1 - 16 = -4.
$$

### 3.3 Kodaira Type $\mathrm{IV}$ and tame order-$3$ supercuspidal type at $\mathfrak q_2$ ($2 \parallel ab$)

Apply the single universal unimodular shift $(X, Y) = (X' + r,\, Y' + s X' + t)$ over $\mathcal O_K$ with
$$
r = \omega_1^3 + \omega_1^4, \qquad s = 1 + \omega_1, \qquad t = 1 + \omega_1 + \omega_1^3 + \omega_1^4.
$$
By the universal Lean certificate `Beal.ElevenElevenPTwist.tate_2ab_type_IV` (valid for all $k, m \in \mathbb Z$ with $a = 2k+1$, $b = 4m+2$, and cross-checked on all $16$ coprime classes mod $8$ with $2 \parallel ab$ in `verify_eleven_eleven_p_twist.py`), the shifted Weierstrass invariants satisfy
$$
v_{\mathfrak q_2}(\Delta) = 4, \quad v_{\mathfrak q_2}(a_1', a_2', a_3') = (1, 1, 1), \quad v_{\mathfrak q_2}(a_4') \ge 2, \quad v_{\mathfrak q_2}(a_6') \ge 2,
$$
$$
v_{\mathfrak q_2}(b_2') \ge 2, \qquad v_{\mathfrak q_2}(b_6') = 2, \qquad v_{\mathfrak q_2}(b_8') \ge 3.
$$
1. **Kodaira type and conductor:** Because $v_{\mathfrak q_2}(\Delta) = 4 < 12$, the model is minimal at $\mathfrak q_2$. Since $2 \mid a_1', a_2', a_3'$, $4 \mid a_4', a_6'$, $8 \mid b_8'$, and $8 \nmid b_6'$, Tate's algorithm (Silverman IV.9.4, Step 5) terminates at **Kodaira type $\mathrm{IV}$** ($m = 3$ components). By Ogg–Saito's formula,
   $$
   v_{\mathfrak q_2}(N(E^{(\delta)})) = v_{\mathfrak q_2}(\Delta) - (m - 1) = 4 - 2 = 2.
   $$
2. **Inertial type at $\mathfrak q_2$:** Over the ramified cubic extension $L = K_{\mathfrak q_2}(\pi)$ ($\pi^3 = 2$, $v_L(2) = 3$), rescaling $(X', Y') = (\pi^2 \tilde X, \pi^3 \tilde Y)$ divides $(a_1', a_2', a_3', a_4', a_6')$ by $(\pi, \pi^2, \pi^3, \pi^4, \pi^6)$ and $\Delta$ by $\pi^{12} = 2^4$, yielding an integral Weierstrass model with unit discriminant and smooth supersingular reduction $\tilde Y^2 + t \tilde Y \equiv \tilde X^3 + (a_6'/4) \pmod{\pi}$ over $\mathbb F_{32}$ (since $t \equiv 1 + \omega_1 + \omega_1^3 + \omega_1^4 \ne 0$ in $\mathbb F_{32}$). On the other hand, $v_{\mathfrak q_2}(\Delta) = 4 \not\equiv 0 \pmod{12}$ implies that $E^{(\delta)}$ cannot attain good reduction over any unramified extension of $K_{\mathfrak q_2}$. Hence $\rho_{E^{(\delta)}, p}(I_{\mathfrak q_2})$ is cyclic of exact order $3$ (tame). Because $3 \nmid \#\mathbb F_{\mathfrak q_2}^\times = 31$ (while $3 \mid 32^2 - 1 = 1023$), local class field theory implies that no abelian extension of $K_{\mathfrak q_2}$ has ramification index $3$; therefore $\rho_{E^{(\delta)}, p}|_{D_{\mathfrak q_2}}$ is **tame supercuspidal**, induced from the unramified quadratic extension $M/K_{\mathfrak q_2}$ of a tame character $\chi_3$ of order $3$ on inertia.

Combining §§3.1–3.3, the exact global conductor of $E^{(\delta)}/K$ is
$$
\mathcal N(E^{(\delta)}) = \mathfrak q_2^2 \prod_{\substack{\mathfrak q \nmid 2\cdot 11 \\ \mathfrak q \mid f_1 f_2 f_4}} \mathfrak q.
$$

---

## 4. Irreducibility, Modularity, and Level Lowering (Including $p = 5$)

Let $p \ge 5$, $p \ne 11$ be any prime dividing $n$.

1. **Absolute irreducibility of $\bar\rho_{E^{(\delta)}, p}$ (for all $p \ge 5$):** Because $\rho_{E^{(\delta)}, p}|_{D_{\mathfrak q_2}}$ is an irreducible induction from the unramified quadratic extension $M/K_{\mathfrak q_2}$ of a character of order $3$ on inertia, and $p \nmid 2 \cdot 3 = 6$, the kernel of reduction modulo $p$ intersects the inertia image trivially. Hence $\bar\rho_{E^{(\delta)}, p}|_{D_{\mathfrak q_2}}$ remains an irreducible induction from $M/K_{\mathfrak q_2}$ with inertia image of exact order $3$ (identical to BCDF Vol. I, `Prop. P:irredSupercuspidal`, `L2036–2043`). In particular, $\bar\rho_{E^{(\delta)}, p}$ is absolutely irreducible for **every** prime $p \ge 5$ (including $p = 5$). Furthermore, since $p > 3$ is unramified in $K$ and $E^{(\delta)}$ is semistable at all $\mathfrak q \mid p$, BCDF Vol. I, `Lemma L:badDihedral` (`L2181–2227`) gives that $\bar\rho_{E^{(\delta)}, p}|_{G_{K(\zeta_p)}}$ is also absolutely irreducible.
2. **Modularity of $E^{(\delta)}/K$:** Since $[K : \mathbb Q] = 5$ is odd, $K$ has no quadratic subfield and in particular $5 \notin (K^\times)^2$. By (1) at $p = 5$, $\bar\rho_{E^{(\delta)}, 5}$ is irreducible, so $E^{(\delta)}$ has no $K$-rational $5$-isogeny. By **Thorne (2016, Theorem 1.1)**, $E^{(\delta)}$ is modular over $K$. (Equivalently, $\bar\rho_{E^{(\delta)}, 5}|_{G_{K(\zeta_5)}}$ is absolutely irreducible, so **Freitas–Le Hung–Siksek 2015, Theorem 3** also proves modularity.)
3. **Level lowering to $S_2^{\mathrm{new}}(\mathfrak q_2^2)^{\mathrm{sc}(\chi_3)}$ (for all $p \ge 5$, $p \ne 11$):** We verify every hypothesis of **Freitas–Siksek (2015, Theorem 7)** (from Fujiwara–Jarvis–Rajaei; note that because $[K:\mathbb Q] = 5$ is odd, the Shimura curve of discriminant $(1)$ ramified at $4$ infinite places and $0$ finite places handles all levels without requiring a finite Steinberg prime, and no $\mathrm{PSL}_2(\mathbb F_5)$ exclusion arises):
   - $p \ge 5$ and $p \ne 11$ is unramified in $K$, so $e(\mathfrak q/p) = 1 < p - 1$ for all $\mathfrak q \mid p$ (in particular $1 < 4$ for $p = 5$). Moreover, $\mathbb Q(\zeta_p)^+ \not\subseteq K$ because $p$ ramifies in $\mathbb Q(\zeta_p)^+$ (which has degree $(p-1)/2 \ge 2$) whereas $p$ is unramified in $K$ (for $p = 5$, $[\mathbb Q(\sqrt{5}):\mathbb Q] = 2 \nmid 5$).
   - $E^{(\delta)}$ is modular and $\bar\rho_{E^{(\delta)}, p}$ is irreducible.
   - $E^{(\delta)}$ is semistable at all $\mathfrak q \mid p$ with $p \mid v_{\mathfrak q}(\Delta_{\mathfrak q})$ (§3.1).
   - Every prime $\mathfrak q \parallel \mathcal N(E^{(\delta)})$ satisfies $\mathfrak q \nmid 2 \cdot 11$ and $p \mid v_{\mathfrak q}(\Delta_{\mathfrak q})$, so $\mathcal N_p = \mathfrak q_2^2$.

   Therefore, there exists a Hilbert newform $g$ of parallel weight $2$, trivial character, and level $\mathfrak N_g \mid \mathfrak q_2^2$, and a prime $\mathfrak P \mid p$ of its coefficient field $K_g$, such that
   $$
   \bar\rho_{E^{(\delta)}, p} \simeq \bar\rho_{g, \mathfrak P}.
   $$
   *(For all $p \ge 7, p \ne 11$, Breuil–Diamond 2014, Theorem 3.2.2 also yields $g$ directly with prescribed inertial type at $\mathfrak q_2$.)*

4. **Pinning down the local type of $g$ at $\mathfrak q_2$:** Because $\#\bar\rho_{E^{(\delta)}, p}(I_{\mathfrak q_2}) = 3$ and $p \notin \{2, 3, 11\}$, the local component $\pi_{\mathfrak q_2}(g)$ of $\mathrm{GL}_2(K_{\mathfrak q_2})$ (trivial central character, conductor dividing $\mathfrak q_2^2$) must satisfy:
   - $\mathfrak N_g \ne 1$ (unramified gives trivial inertia image, order $1 \ne 3$);
   - $\mathfrak N_g \ne \mathfrak q_2$ (Steinberg gives unipotent inertia image of order $1$ or $p \ne 3$);
   - $\pi_{\mathfrak q_2}(g)$ cannot be a principal series of conductor $\mathfrak q_2^2$ (inertia order divides $\#\mathbb F_{\mathfrak q_2}^\times = 31$, coprime to $3$);
   - $\pi_{\mathfrak q_2}(g)$ cannot be twisted Steinberg (every ramified quadratic character of $K_{\mathfrak q_2}^\times$ has conductor $\ge \mathfrak q_2^2$, giving conductor $\ge \mathfrak q_2^4$);
   - $\pi_{\mathfrak q_2}(g)$ cannot be a depth-zero supercuspidal of order $11$ or $33$ (on $\mathbb F_{1024}^\times / \mathbb F_{32}^\times \cong \mathbb Z/33\mathbb Z$), because $p \notin \{3, 11\}$ preserves inertia orders $11$ and $33$ injectively modulo $\mathfrak P$, contradicting order $3$.

   Hence $g \in S_2^{\mathrm{new}}(\mathfrak q_2^2)$ **must** have depth-zero supercuspidal local component $\pi_{\mathfrak q_2}(g)$ attached to the unique unordered pair $\{\chi_3, \chi_3^{-1}\}$ of order-$3$ characters of $\mathbb F_{1024}^\times / \mathbb F_{32}^\times \cong \mathbb Z/33\mathbb Z$.

---

## 5. Exact Jacquet–Langlands Reduction on $B = (-1, -1)_K$ and One-Line Elimination

Let $B = \left(\frac{-1, -1}{K}\right) = K \oplus K i \oplus K j \oplus K k$ be the Hamilton quaternion algebra over $K$. Because $[K : \mathbb Q] = 5$ is odd and $2$ is inert in $K$, $B$ is **definite** and ramified at precisely the $6$ places $\{\infty_1, \dots, \infty_5, \mathfrak q_2\}$ (reduced discriminant $\mathfrak D = \mathfrak q_2$).

### 5.1 Complete set of maximal ideal classes ($h(\mathcal O_B) = 3$)

Exact generalized Bernoulli evaluation gives $\zeta_K(-1) = -20/33$ (`verify_eleven_eleven_p_twist.py`), so by Eichler's mass formula (with $h(K) = h^+(K) = 1$, $d = 5$, $N(\mathfrak q_2) = 32$), the mass of a maximal order $\mathcal O_B$ of $B$ is
$$
\operatorname{mass}(\mathcal O_B) = \sum_{[I] \in \operatorname{Cls}(\mathcal O_B)} \frac{1}{[\mathcal O_L(I)^\times : \mathcal O_K^\times]} = 2^{1-5}\,|\zeta_K(-1)|\,(32 - 1) = \frac{1}{16}\cdot\frac{20}{33}\cdot 31 = \frac{155}{132},
$$
matching the mass $m(\mathcal O) = 155/132$ reported in BCDF Vol. I (`L3341`).

Starting from the Hurwitz maximal order $\mathcal O_3 = \mathcal O_K + \mathcal O_K i + \mathcal O_K j + \mathcal O_K \frac{1+i+j+k}{2}$ and passing to $\mathfrak q_{11}$-neighbors ($\pi_{11}^+ = 2 - \omega_1$), `verify_eleven_eleven_p_twist.py` constructs three explicit maximal orders $\mathcal O_1, \mathcal O_2, \mathcal O_3$ (each verified from scratch to be ring-closed, contain $1$, and have exact reduced-trace bilinear form determinant $|\det(\operatorname{Tr}_{K/\mathbb Q}(\operatorname{trd}(e_r e_s)))| = \operatorname{disc}(K)^4 N(\mathfrak q_2)^2 = 11^{16} \cdot 2^{10}$, certifying $\operatorname{discrd}(\mathcal O_i) = \mathfrak q_2$), with unit indices $w_i = [\mathcal O_i^\times : \mathcal O_K^\times]$ equal to
$$
w_1 = 1\ (\Gamma_1 = \{1\}), \qquad w_2 = 11\ (\Gamma_2 \cong C_{11}), \qquad w_3 = 12\ (\Gamma_3 \cong A_4).
$$
Because $w_1, w_2, w_3$ are distinct, $\mathcal O_1, \mathcal O_2, \mathcal O_3$ represent three distinct ideal classes, and
$$
\frac{1}{1} + \frac{1}{11} + \frac{1}{12} = \frac{155}{132} = \operatorname{mass}(\mathcal O_B)
$$
(`Beal.ElevenElevenPTwist.brandt_charpoly_eliminates_all_odd_primes`), proving that $\{\mathcal O_1, \mathcal O_2, \mathcal O_3\}$ is the **complete** set of ideal classes ($h(\mathcal O_B) = 3$).

### 5.2 Dimension $2$ and exact Brandt matrix $T_{\mathfrak q_{11}}(\chi_3)$

At $\mathfrak q_2$, the unique maximal order $\mathcal O_{B,\mathfrak q_2}$ has unique maximal two-sided ideal $\mathfrak P_B$ ($\mathfrak P_B^2 = 2\mathcal O_{B,\mathfrak q_2}$), with explicit residue ring homomorphism
$$
\mathcal O_{B,\mathfrak q_2} \longrightarrow \mathcal O_{B,\mathfrak q_2}/\mathfrak P_B \cong \mathbb F_{32}[w]/(w^2 + w + 1) = \mathbb F_{1024}, \qquad a + bi + cj + dw \longmapsto (a + b + c) + dw \pmod 2
$$
(where $w = \frac{1+i+j+k}{2}$). The quotient $B_{\mathfrak q_2}^\times / (K_{\mathfrak q_2}^\times (1 + \mathfrak P_B))$ is the dihedral group $D_{33} \cong \mathbb Z/33\mathbb Z \rtimes \mathbb Z/2\mathbb Z$. Under the local Jacquet–Langlands correspondence, the depth-zero supercuspidal representation $\pi_{\mathfrak q_2}(\chi_3)$ of $\mathrm{GL}_2(K_{\mathfrak q_2})$ transfers to the $2$-dimensional irreducible representation $\operatorname{Ind}_{\mathbb Z/33\mathbb Z}^{D_{33}}(\chi_3)$ of $B_{\mathfrak q_2}^\times$, whose restriction to $\mathcal O_{B,\mathfrak q_2}^\times$ is $\chi_3 \oplus \chi_3^{-1}$ (each with multiplicity $1$). Since $\chi_3$ is nontrivial on $\ker(\operatorname{nrd}) = \mathbb F_{1024}^1 \cong \mathbb Z/33\mathbb Z$, no $1$-dimensional automorphic representation contributes. Thus the space of Hilbert newforms $S_2^{\mathrm{new}}(\mathfrak q_2^2)^{\mathrm{sc}(\chi_3)}$ is Hecke-equivariantly isomorphic (for all $T_{\mathfrak q}$ with $\mathfrak q \ne \mathfrak q_2$) to
$$
M_2^B(\chi_3) := \bigl\{ f : B^\times \backslash \widehat B^\times / \widehat K^\times \to \mathbb C \;\big|\; f(x u) = \chi_3(u_{\mathfrak q_2}) f(x)\ \forall u \in \widehat{\mathcal O}_B^\times \bigr\}.
$$
An ideal class $[x_i]$ contributes $1$ dimension to $M_2^B(\chi_3)$ if and only if $\chi_3|_{\Gamma_i} = 1$, and $0$ otherwise. Explicit evaluation on all units (`verify_eleven_eleven_p_twist.py`) confirms that $\chi_3$ is trivial on $\Gamma_1$ ($w_1 = 1$) and $\Gamma_2$ ($w_2 = 11$, coprime to $3$), and takes all three values $\{1, \zeta_3, \zeta_3^2\}$ equally on $\Gamma_3$ ($w_3 = 12$). Hence
$$
\dim_{\mathbb C} S_2^{\mathrm{new}}(\mathfrak q_2^2)^{\mathrm{sc}(\chi_3)} = \dim_{\mathbb C} M_2^B(\chi_3) = 2,
$$
supported on $\{[\mathcal O_1], [\mathcal O_2]\}$.

Choosing idelic representatives $x_1, x_2$ equal to $1$ at $\mathfrak q_2$ (using the connecting $(\mathcal O_2, \mathcal O_1)$-ideal $J$ of norm $\mathfrak q_{11}$), the action of $T_{\mathfrak q}$ ($\mathfrak q = (\pi_{\mathfrak q}^+) \ne \mathfrak q_2$) sums $\chi_3(\gamma_{\mathfrak q_2})^{-1}$ over elements $\gamma$ of reduced norm $\pi_{\mathfrak q}^+$ (or $\pi_{\mathfrak q}^+\pi_{11}^+$) modulo left units. Exact enumeration in `verify_eleven_eleven_p_twist.py` yields:
- As a cross-check on the trivial character ($\dim 3$, level $\mathfrak q_2$), $T_{\mathfrak q_{11}}(\mathbf 1) = \begin{pmatrix} 10 & 1 & 1 \\ 11 & 1 & 0 \\ 12 & 0 & 0 \end{pmatrix}$ with characteristic polynomial $(X - 12)(X^2 + X - 1)$, recovering the unique level-$\mathfrak q_2$ Hecke constituent $\mathfrak f_1$ over $\mathbb Q(\sqrt{5})$ (`vol1.tex`, `L3334`).
- On the $2$-dimensional space $M_2^B(\chi_3)$ at $\mathfrak q_{11}$ ($N(\mathfrak q_{11}) = 11$) and at a split prime $\mathfrak q_{23} = (1 - 2\omega_1 + \omega_1^2 + \omega_1^3)$ ($N(\mathfrak q_{23}) = 23$):
  $$
  T_{\mathfrak q_{11}}(\chi_3) = \begin{pmatrix} -5 & 1 \\ 11 & 1 \end{pmatrix}, \qquad T_{\mathfrak q_{23}}(\chi_3) = \begin{pmatrix} 5 & -1 \\ -11 & -1 \end{pmatrix} = -T_{\mathfrak q_{11}}(\chi_3),
  $$
  which commute identically (`[T_{\mathfrak q_{11}}(\chi_3), T_{\mathfrak q_{23}}(\chi_3)] = 0`).

The characteristic polynomial of $T_{\mathfrak q_{11}}(\chi_3)$ is therefore
$$
P_{11}(X) = X^2 + 4X - 16,
$$
whose roots $-2 \pm 2\sqrt{5} \in \mathbb Q(\sqrt{5})$ satisfy the Ramanujan bound $|-2 - 2\sqrt{5}| \approx 6.472 < 2\sqrt{11} \approx 6.633$.

### 5.3 Contradiction for every odd prime $p \ge 5$, $p \ne 11$

Since both $E^{(\delta)}$ and $g$ have good reduction at $\mathfrak q_{11}$ and $\mathfrak q_{11} \nmid p$ (as $p \ne 11$), taking traces of $\operatorname{Frob}_{\mathfrak q_{11}}$ in $\bar\rho_{E^{(\delta)}, p} \simeq \bar\rho_{g, \mathfrak P}$ gives $a_{\mathfrak q_{11}}(g) \equiv a_{\mathfrak q_{11}}(E^{(\delta)}) = -4 \pmod{\mathfrak P}$, hence
$$
p \;\Big|\; P_{11}(-4) = (-4)^2 + 4(-4) - 16 = -16 = -2^4
$$
(`Beal.ElevenElevenPTwist.brandt_charpoly_eliminates_all_odd_primes`). Because $p \ge 5$ is odd, this is a contradiction. Therefore $2 \parallel ab$ is impossible, proving **$4 \mid ab$** for every integer $n \ge 2$. $\square$

---

## 6. Verification Summary and Remaining Gap

- `python3 -I -B verify_eleven_eleven_p_twist.py` (pure Python stdlib, zero external dependencies) verifies from scratch: $\operatorname{disc}(K) = 11^4$, $\epsilon_4 \epsilon_4^{-1} = 1$, $N(\omega_j - \omega_k) = \pm 11$, $A + B + C = 0$, Type-$\mathrm{IV}$ reduction at $\mathfrak q_2$ across all $16$ coprime classes mod $8$ with $2 \parallel ab$, exhaustive comparison across all $20$ Freitas curves $\times 64$ unit twists, good reduction and $a_{\mathfrak q_{11}} = -4$ across all $110$ pairs mod $11$ with $11 \nmid a+b$, exact $\zeta_K(-1) = -20/33$, full construction and maximality certification ($|\det \operatorname{Tr}(\operatorname{trd})| = 11^{16} \cdot 2^{10}$) of all three maximal orders $\mathcal O_1, \mathcal O_2, \mathcal O_3$ of $B = (-1, -1)_K$, exact mass saturation $1 + 1/11 + 1/12 = 155/132$, $T_{\mathfrak q_{11}}(\mathbf 1)$, $T_{\mathfrak q_{11}}(\chi_3) = \bigl(\begin{smallmatrix}-5&1\\11&1\end{smallmatrix}\bigr)$, $T_{\mathfrak q_{23}}(\chi_3) = -T_{\mathfrak q_{11}}(\chi_3)$, and $P_{11}(-4) = -16$.
- `lake env lean ElevenElevenPTwist.lean` certifies `eps4_is_unit`, `freitas_ABC_sum_zero`, `twisted_disc_identity`, `tate_2ab_type_IV` (universal for all $k, m \in \mathbb Z$), `good_reduction_trace_at_11`, and `brandt_charpoly_eliminates_all_odd_primes` with standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).

**Remaining gap for $(11, 11, n)$:** Every remaining nontrivial primitive solution satisfies $4 \mid ab$, $2 \nmid c$, and $11 \nmid c$. Exhaustive check of all $20$ Freitas elliptic curves over $K$ shows minimum local conductor $\mathfrak q_2^3$ (Type $\mathrm{III}$) for $4 \mid ab$ (where the trivial solution $(0,1,1)$ also sits), while Kraus's genus-$5$ Jacobian $J_{11}(a,b)$ lands at level $\mathfrak q_2^2 \mathfrak q_{11}^2$ (obstructed by the CM form $J_{11}(0,1)$ with CM by $\mathbb Q(\zeta_{11})$). Thus the $4 \mid ab$, $11 \nmid c$ branch remains open for general primes $p \ge 5$, $p \ne 11$.
