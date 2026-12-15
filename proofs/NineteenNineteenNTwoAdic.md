# Unconditional Exclusion of `2 ‖ ab` for `a^{19} + b^{19} = d c^p` and `a^{19} + b^{19} = c^n`

Can exactly one factor of 2 divide $ab$ in $a^{19}+b^{19}=dc^p$? The proof takes the orbit $(1,7,8)$ in [Freitas’s construction](https://arxiv.org/abs/1203.3371) and twists the resulting curve over a totally real cubic field. After [Freitas–Siksek level lowering](https://arxiv.org/abs/1307.3162), the local types give two spaces of dimension 39. The calculation tests their Hecke operators at primes above 7 and 11.

For a general coefficient the argument needs $p\ge5$, $p\ne19$, and no prime divisor of $d$ congruent to 1 modulo 19. The examples in §4 illustrate why the coefficient restriction matters. When $d=1$, the reduction in §3 extends the parity conclusion to every exponent $n\ge2$. [Research record](../research/results/signatures.md#nineteen-nineteen-n-two-adic-exclusion)

---

## 1. Exact Quantified Theorem Statement

**Theorem.**
1. *(General coefficient `d`, all primes `p \ge 5, p \ne 19`)* Let `p \ge 5` be a rational prime with `p \ne 19`, and let `d \in \mathbb Z \setminus \{0\}` be any nonzero integer such that no rational prime `\ell \equiv 1 \pmod{19}` divides `d`. Then there exist no integers `a, b, c \in \mathbb Z` with `\gcd(a, b) = 1` satisfying
   $$a^{19} + b^{19} = d c^p \qquad \text{and} \qquad v_2(ab) = 1 \quad (\text{i.e. } 2 \parallel ab).$$
2. *(Beal signature `(19, 19, n)`, all integers `n \ge 2`)* For every integer `n \ge 2`, every nontrivial primitive integer solution `(a, b, c) \in \mathbb Z^3` (`abc \ne 0`, `\gcd(a, b, c) = 1`) to
   $$a^{19} + b^{19} = c^n$$
   satisfies `v_2(ab) \ne 1` (equivalently, either `4 \mid ab` or `2 \mid c`).

*(Note: because odd `19`-th powers preserve sign, every placement of a primitive positive Beal equality with two `19`-th powers—`A^{19} + B^{19} = C^n`, `A^{19} + C^n = B^{19}`, or `C^n + B^{19} = A^{19}`—reduces to `a^{19} + b^{19} = c^n` with the same `v_2(ab)`.)*

---

## 2. Explicit Hypotheses

### Setting hypotheses (supplied by the Diophantine equation)
- In Part (1): `p \ge 5` is a rational prime with `p \ne 19`; `d \in \mathbb Z \setminus \{0\}` has no prime divisor `\ell \equiv 1 \pmod{19}`; `(a, b, c) \in \mathbb Z^3` satisfies `a^{19} + b^{19} = d c^p`, `\gcd(a, b) = 1`, and `v_2(ab) = 1`.
- In Part (2): `n \ge 2` is an integer; `(a, b, c) \in \mathbb Z^3` satisfies `a^{19} + b^{19} = c^n`, `abc \ne 0`, `\gcd(a, b, c) = 1`, and `v_2(ab) = 1`.

### Reported external theorems (all verified against primary sources)
1. **Darmon–Merel (1997)**, *Winding quotients and some variants of Fermat's Last Theorem*, J. Reine Angew. Math. **490** (1997), 81–100, **Main Theorem** (also Bennett–Skinner 2004, Theorem 1.1; Bennett–Vatsal–Yazdani 2004, Theorem 1.5): For `r \ge 4`, `x^r + y^r = z^2` has no nontrivial primitive integer solutions, and for `r \ge 3`, `x^r + y^r = z^3` has no nontrivial primitive integer solutions. *(Used only to reduce Part (2) from `n \ge 2` to prime `p \ge 5, p \ne 19`.)*
2. **Wiles (1995)**, *Modular elliptic curves and Fermat's Last Theorem*, Ann. of Math. **141** (1995), 443–551 (or Kummer 1850, since `19` is regular): `x^{19} + y^{19} = z^{19}` has no nontrivial integer solutions. *(Used only to exclude `19 \mid n` in Part (2).)*
3. **Derickx–Najman–Siksek (2020)**, *Elliptic curves over totally real cubic fields are modular*, Algebra & Number Theory **14** (2020), no. 7, 1791–1800, **Theorem 4** (`thm:main` in `https://arxiv.org/abs/1901.03436`): Every elliptic curve defined over a totally real cubic number field is modular.
4. **Freitas–Siksek (2015)**, *The asymptotic Fermat's Last Theorem for five-sixths of real quadratic fields*, Compos. Math. **151** (2015), no. 8, 1395–1415, **Theorem 7** (`thm:levell` in `https://arxiv.org/abs/1307.3162`, assembling Fujiwara 2006, Jarvis 1999/2004, and Rajaei 2001): Let `K` be a totally real number field, `E/K` an elliptic curve of conductor `\mathcal N`, and `p` a rational prime. Let `\mathcal M_p = \prod_{\mathfrak q \parallel \mathcal N,\, p \mid \operatorname{ord}_{\mathfrak q}(\Delta_{\mathfrak q})} \mathfrak q` and `\mathcal N_p = \mathcal N / \mathcal M_p`. If:
   - (i) `p \ge 5`, `e(\mathfrak q/p) < p - 1` for all `\mathfrak q \mid p`, and `\mathbb Q(\zeta_p)^+ \not\subseteq K`;
   - (ii) `E` is modular;
   - (iii) `\bar\rho_{E,p}` is irreducible;
   - (iv) `E` is semistable at all `\mathfrak q \mid p`; and
   - (v) `p \mid \operatorname{ord}_{\mathfrak q}(\Delta_{\mathfrak q})` for all `\mathfrak q \mid p`,
   then there exists a Hilbert eigenform `g` of parallel weight `2`, trivial central character, and level `\mathcal N_p` (hence a Hilbert newform of level `\mathfrak N_g \mid \mathcal N_p`) and a prime `\mathfrak P \mid p` of its coefficient field `K_g` such that `\bar\rho_{E,p} \simeq \bar\rho_{g, \mathfrak P}`.
5. **Carayol (1986)**, *Sur les représentations `\ell`-adiques associées aux formes modulaires de Hilbert*, Ann. Sci. ÉNS (4) **19** (1986), no. 3, 409–468, **Théorème (A)**: For a Hilbert cuspidal newform `g` of parallel weight `2` over an odd-degree totally real field `K` and a prime `\mathfrak P \mid p`, at every finite place `v \nmid p` of `K`, the Frobenius-semisimplified Weil–Deligne representation `\mathrm{WD}(\rho_{g,\mathfrak P}|_{D_v})^{\mathrm{F\text{-}ss}}` corresponds under local Langlands to the local automorphic component `\pi_v(g)`.
6. **Jacquet–Langlands (1970)**, *Automorphic Forms on `\mathrm{GL}(2)`*, Lecture Notes in Math. **114**, Springer, 1970, **Theorem 16.1**, together with the local Jacquet–Langlands correspondence for depth-zero supercuspidals of `\mathrm{GL}_2` (**Bushnell–Henniart (2006)**, *The Local Langlands Conjecture for `\mathrm{GL}(2)`*, Grundlehren **335**, Springer, §56) and **Eichler's mass formula** (Vignéras 1980, *Arithmétique des algèbres de quaternions*, LNM 800, Ch. V, Corollaire 2.3): For a definite quaternion algebra `B/K` over an odd-degree totally real field ramified at `\{\infty_1, \dots, \infty_d, \mathfrak q_2\}`, the discrete-series-at-`\mathfrak q_2` automorphic spectrum of `\mathrm{GL}_2(\mathbb A_K)` transfers bijectively and Hecke-equivariantly (at all `\mathfrak q \ne \mathfrak q_2`) to the non-1-dimensional automorphic spectrum of `B^\times(\mathbb A_K)`.
7. **Tate's algorithm and Ogg–Saito / Kraus (1990)**: Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves* (GTM 151), §IV.9.4; Kraus (1990), *Sur le défaut de semi-stabilité des courbes elliptiques à réduction additive*, Manuscripta Math. **69** (1990), 353–385, for Kodaira types, conductor exponents, and tame inertia orders `e = 12 / \gcd(12, v(\Delta_{\min}))` in residue characteristic `\ge 5`.

### Extra hypotheses
- **None.** The proof is completely unconditional (no GRH, no `abc`, no Darmon big-image conjecture, no Frey–Mazur).

---

## 3. Complete Step-by-Step Proof

### Step 1: Reduction of Part (2) to Part (1)
In Part (2), if `n \ge 2` is divisible by `2`, `3`, or `19`, then `a^{19} + b^{19} = c^n` has no nontrivial primitive solutions by Darmon–Merel (1997, Main Theorem) and Wiles (1995), so Part (2) holds vacuously. Otherwise `n` has a prime divisor `p \ge 5` with `p \ne 19`; replacing `c` by `c^{n/p}` yields a primitive solution to `a^{19} + b^{19} = c^p` with `d = 1` and the same `(a, b)`. Thus Part (2) follows from Part (1).

For the remainder of the proof, fix a prime `p \ge 5`, `p \ne 19`, a nonzero integer `d` with no prime divisor `\ell \equiv 1 \pmod{19}`, and suppose for contradiction that `(a, b, c) \in \mathbb Z^3` satisfies `a^{19} + b^{19} = d c^p`, `\gcd(a, b) = 1`, and `v_2(ab) = 1`. By symmetry in `(a, b)`, we may assume `a` is odd and `2 \parallel b`, so `a = 2k + 1` and `b = 4m + 2` for integers `k, m \in \mathbb Z`.

### Step 2: The Totally Real Cubic Field `K_0 \subset \mathbb Q(\zeta_{19})^+`
Let `\zeta = \zeta_{19}` be a primitive `19`-th root of unity, `K^+ = \mathbb Q(\zeta + \zeta^{-1})`, and `\eta_k = \zeta^k + \zeta^{-k}`. Since `2` is a primitive root modulo `19`, the subgroup `\langle 8 \rangle = \{\pm 1, \pm 7, \pm 8\} \subset (\mathbb Z/19\mathbb Z)^\times` has index `3` and fixes the totally real cubic subfield `K_0 = \mathbb Q(t) \subset K^+`, where
$$t := \eta_1 + \eta_7 + \eta_8.$$
Direct computation in `\mathbb Z[\zeta]` verifies:
- `t^3 + t^2 - 6t - 7 = 0`, with discriminant `\operatorname{disc}(\mathbb Z[t]) = 19^2 = 361`. Since `19` is totally ramified in `K_0`, `\mathcal O_{K_0} = \mathbb Z[t]` and `\operatorname{disc}(K_0) = 19^2`.
- Modulo `2`, `t^3 + t^2 + 1` has no roots in `\mathbb F_2`; modulo `3`, `t^3 + t^2 - 1` has no roots in `\mathbb F_3`. Thus both `(2)` and `(3)` are **inert** in `K_0`, with unique primes `\mathfrak q_2 = (2)` (`N(\mathfrak q_2) = 8`, `\mathbb F_{\mathfrak q_2} \cong \mathbb F_8`) and `\mathfrak q_3 = (3)` (`N(\mathfrak q_3) = 27`).
- The Minkowski bound for `K_0` is `(3!/3^3)\sqrt{361} = 38/9 < 5`. Because `K_0` has no prime ideals of norm `\le 4` (since `(2)` and `(3)` are inert of norms `8` and `27`), the class number is `h(K_0) = 1`.
- The elements `u_1 := 1 + t` (`u_1^{-1} = -6 + t^2`, `N_{K_0/\mathbb Q}(u_1) = +1`) and `u_2 := 2 + t` (`u_2^{-1} = 4 + t - t^2`, `N_{K_0/\mathbb Q}(u_2) = -1`) are global units. Evaluated at the three real roots `t_1 \approx -2.2851 < t_2 \approx -1.2219 < t_3 \approx 2.5070`, the signs of `-1, u_1, u_2` are `(-,-,-)`, `(-,-,+)`, `(-,+,+)`, which generate all `8` elements of `\{\pm 1\}^3`. Hence the narrow class number is `h^+(K_0) = 1`, and every totally positive unit of `\mathcal O_{K_0}` is a square in `\mathcal O_{K_0}^\times`.
- The prime `19` is totally ramified in `K_0`: `(19) = \mathfrak q_{19}^3` with `t \equiv 6 \pmod{\mathfrak q_{19}}`, `N(\mathfrak q_{19}) = 19`, and totally positive generator `\pi_{19}^+ = 3 + 3t + t^2`.
- The rational primes `7` and `11` satisfy `7 \equiv 7, 11 \equiv -8 \in \langle 8 \rangle`, so both split completely in `K_0`:
  - `(7) = \mathfrak q_{7,0} \mathfrak q_{7,2} \mathfrak q_{7,4}` (`t \equiv 0, 2, 4 \pmod 7`), with totally positive generators `\pi_{7,0} = t + t^2`, `\pi_{7,2} = -2 - t + t^2`, `\pi_{7,4} = -1 - 2t + t^2`;
  - `(11) = \mathfrak q_{11,1} \mathfrak q_{11,3} \mathfrak q_{11,6}` (`t \equiv 1, 3, 6 \pmod{11}`), with totally positive generators `\pi_{11,1} = -1 + t^2`, `\pi_{11,3} = 3 - t`, `\pi_{11,6} = -5 - 2t + 2t^2`.

### Step 3: The Twisted Freitas Curve `E_{a,b}^{(u_1)} / K_0` and Its Global Conductor
Following Freitas (2015, *Math. Z.* 279, §3.4 / `arXiv:1203.3371`), set `f_k(x, y) := x^2 + \eta_k xy + y^2`, and for the `\mathrm{Gal}(K^+/K_0)`-orbit `(1, 7, 8)` define
$$\alpha := \eta_8 - \eta_7, \qquad \beta := \eta_1 - \eta_8, \qquad \gamma := \eta_7 - \eta_1,$$
$$A_{a,b} := \alpha f_1(a,b), \qquad B_{a,b} := \beta f_7(a,b), \qquad C_{a,b} := \gamma f_8(a,b).$$
Then `A_{a,b} + B_{a,b} + C_{a,b} = 0` identically, and the generator `\tau : \zeta \mapsto \zeta^7` of `\mathrm{Gal}(K^+/K_0)` permutes `(A_{a,b}, B_{a,b}, C_{a,b})` cyclically. Consequently, the short Weierstrass curve `E_{a,b} : y^2 = x^3 + a_4(a,b)x + a_6(a,b)` with
$$a_4(a,b) = 27(A_{a,b}B_{a,b} + B_{a,b}C_{a,b} + C_{a,b}A_{a,b}), \qquad a_6(a,b) = -27(2A_{a,b}^3 + 3A_{a,b}^2 B_{a,b} - 3A_{a,b} B_{a,b}^2 - 2B_{a,b}^3)$$
is defined over `\mathcal O_{K_0} = \mathbb Z[t]`:
$$a_4(a,b) = (-405 + 54t^2)(a^4+b^4) + (1269 - 27t - 216t^2)(a^3b+ab^3) + (-1863 - 27t + 270t^2)a^2b^2,$$
$$a_6(a,b) = (3051 + 81t - 540t^2)(a^6+b^6) + (-14418 - 405t + 2349t^2)(a^5b+ab^5) + (31023 + 486t - 5346t^2)(a^4b^2+a^2b^4) + (-39825 - 1188t + 6534t^2)a^3b^3.$$
Let `E := E_{a,b}^{(u_1)} : y^2 = x^3 + u_1^2 a_4(a,b) x + u_1^3 a_6(a,b)` be the quadratic twist of `E_{a,b}` by the unit `u_1 = 1 + t`. Writing `\psi_{19}(a,b) := f_1(a,b) f_7(a,b) f_8(a,b) \in \mathcal O_{K_0}`, we have `N_{K_0/\mathbb Q}(\psi_{19}(a,b)) = \phi_{19}(a,b) = (a^{19}+b^{19})/(a+b)`, `(\alpha\beta\gamma)^2 = 25 - 2t - 3t^2 \in \mathcal O_{K_0}` with `N_{K_0/\mathbb Q}((\alpha\beta\gamma)^2) = 19^2` (so `v_{\mathfrak q_{19}}((\alpha\beta\gamma)^2) = 2`), and
$$c_4(E) = -2^4 \cdot 3^4 u_1^2 (A_{a,b}B_{a,b} + B_{a,b}C_{a,b} + C_{a,b}A_{a,b}), \qquad \Delta(E) = 2^4 \cdot 3^{12} u_1^6 (\alpha\beta\gamma)^2 \psi_{19}(a,b)^2.$$

We compute the local reduction of `E / K_0` at every finite prime `\mathfrak q` of `\mathcal O_{K_0}`:

1. **Primes `\mathfrak q \nmid 2 \cdot 3 \cdot 19`:**
   Because `u_1` and `\alpha, \beta, \gamma` are `\mathfrak q`-adic units, any prime `\mathfrak P` of `K^+` above `\mathfrak q` dividing two of `A_{a,b}, B_{a,b}, C_{a,b}` divides `(\eta_j - \eta_k)ab` and then `a^2 + b^2`, contradicting `\gcd(a, b) = 1`. Thus `A_{a,b}, B_{a,b}, C_{a,b}` are pairwise coprime away from `\mathfrak q_{19}`.
   - If `\mathfrak q \nmid \psi_{19}(a,b)`, then `v_{\mathfrak q}(\Delta(E)) = 0`, so `E` has good reduction at `\mathfrak q`.
   - If `\mathfrak q \mid \psi_{19}(a,b)`, then every prime above `\mathfrak q` in `K^+` divides exactly one of `A_{a,b}, B_{a,b}, C_{a,b}`, so `v_{\mathfrak q}(c_4(E)) = 0`, and `E` has minimal multiplicative reduction at `\mathfrak q` with `v_{\mathfrak q}(\Delta_{\min}(E)) = 2 v_{\mathfrak q}(\psi_{19}(a,b))`. Moreover, the rational prime `\ell` below `\mathfrak q` divides `\phi_{19}(a,b)` with `\ell \ne 19`, so `\ell \equiv 1 \pmod{19}`. By hypothesis, `\ell \nmid d`; also `\gcd(a+b, \phi_{19}(a,b)) \in \{1, 19\}` gives `\ell \nmid a+b`. Since `\psi_{19}(a,b)` and its `K_0`-conjugates are pairwise coprime away from `\mathfrak q_{19}` and their product is `\phi_{19}(a,b)`, we obtain
     $$v_{\mathfrak q}(\psi_{19}(a,b)) = v_{\mathfrak q}(\phi_{19}(a,b)) = v_{\mathfrak q}(d c^p) = p v_{\mathfrak q}(c), \qquad \text{hence } v_{\mathfrak q}(\Delta_{\min}(E)) = 2p v_{\mathfrak q}(c) \equiv 0 \pmod p.$$
   In particular, `E` has **good reduction** at every prime `\mathfrak q` above rational primes `q \not\equiv 1 \pmod{19}` (`q \ne 2, 3, 19`), including all primes above `7` and `11`.

2. **The inert prime `\mathfrak q_3 = (3)`:**
   Since `3 \not\equiv 1 \pmod{19}`, `3 \nmid \phi_{19}(a,b)`, so `v_3(\Delta(E)) = 12`. Over the unramified cubic extension `K^+_3 / K_{0,3}`, `E` is isomorphic to `Y^2 = X(X - u_1 A_{a,b})(X + u_1 B_{a,b})`, which has unit discriminant at `3` (`v_3 = 0`). By Néron–Ogg–Shafarevich (and directly verified by explicit `K_0`-rational minimization to `v_3(\Delta') = 0` across all `8` nonzero classes `(a, b) \bmod 3`, Step 3), `E` has **good reduction** at `\mathfrak q_3 = (3)`.

3. **The ramified prime `\mathfrak q_{19}` (`N(\mathfrak q_{19}) = 19`):**
   Let `\pi_{19}` be the unique prime of `K^+` above `\mathfrak q_{19}`, so `\mathfrak q_{19}\mathcal O_{K^+} = \pi_{19}^3` and `(19) = \pi_{19}^9`. Write `f_k(a,b) = (a+b)^2 - (2 - \eta_k)ab`, where `v_{\pi_{19}}(2 - \eta_k) = 1`.
   - If `19 \nmid a+b`: `v_{\pi_{19}}(f_k(a,b)) = 0` for all `k`, so `v_{\mathfrak q_{19}}(\psi_{19}(a,b)) = 0`, giving `v_{\mathfrak q_{19}}(\Delta(E)) = 2 < 12` (minimal). Also `v_{\pi_{19}}(A_{a,b}) = v_{\pi_{19}}(B_{a,b}) = v_{\pi_{19}}(C_{a,b}) = 1`, so `v_{\pi_{19}}(AB + BC + CA) \ge 2`; since `AB + BC + CA \in \mathcal O_{K_0}` has `\pi_{19}`-valuation divisible by `3`, `v_{\mathfrak q_{19}}(c_4(E)) \ge 1`. Thus `v_{\mathfrak q_{19}}(j(E)) \ge 1 > 0` (potentially good reduction), Kodaira type is `\mathrm{II}`, `v_{\mathfrak q_{19}}(N(E)) = 2`, and tame inertia order is `e_{\mathfrak q_{19}} = 12/\gcd(12, 2) = 6`.
   - If `19 \mid a+b`: since `\gcd(a, b) = 1`, `19 \nmid ab`, while `v_{\pi_{19}}((a+b)^2) \ge 18 > 1 = v_{\pi_{19}}((2 - \eta_k)ab)`, so `v_{\pi_{19}}(f_k(a,b)) = 1` identically for all `k`. Hence `v_{\pi_{19}}(\psi_{19}(a,b)) = 3`, i.e. `v_{\mathfrak q_{19}}(\psi_{19}(a,b)) = 1`, giving `v_{\mathfrak q_{19}}(\Delta(E)) = 4 < 12` (minimal). Also `v_{\pi_{19}}(A_{a,b}) = v_{\pi_{19}}(B_{a,b}) = v_{\pi_{19}}(C_{a,b}) = 2`, so `v_{\pi_{19}}(AB + BC + CA) \ge 4 \implies v_{\mathfrak q_{19}}(c_4(E)) \ge 2`. Thus `v_{\mathfrak q_{19}}(j(E)) \ge 2 > 0` (potentially good reduction), Kodaira type is `\mathrm{IV}`, `v_{\mathfrak q_{19}}(N(E)) = 2`, and tame inertia order is `e_{\mathfrak q_{19}} = 12/\gcd(12, 4) = 3`.

4. **The inert prime `\mathfrak q_2 = (2)` (`N(\mathfrak q_2) = 8`, `2 \parallel ab`):**
   For `a = 2k + 1` and `b = 4m + 2`, every factor `f_k(a,b) = a^2 + \eta_k ab + b^2 \equiv 1 \pmod 2` is a `2`-adic unit, as are `3, u_1, \alpha\beta\gamma` (norms `27, 1, \pm 19`), so `v_2(\Delta(E)) = 4 < 12` (minimal at `\mathfrak q_2`). Furthermore, modulo `4`:
   $$a^4 + b^4 \equiv 1,\quad a^3 b + a b^3 \equiv 2,\quad a^2 b^2 \equiv 0 \pmod 4,$$
   $$a^6 + b^6 \equiv 1,\quad a^5 b + a b^5 \equiv 2,\quad a^4 b^2 + a^2 b^4 \equiv 0,\quad a^3 b^3 \equiv 0 \pmod 4,$$
   so `u_1^2 a_4(a,b) \bmod 4` and `u_1^3 a_6(a,b) \bmod 4` are constant across all integers `k, m \in \mathbb Z`. Applying the single universal unimodular shift `(x, y) = (X' + r,\, Y' + s X' + t_0)` with
   $$r := 1 + t, \qquad s := t + t^2, \qquad t_0 := 1 + t^2$$
   gives:
   $$a_1' = 2s,\quad a_2' = 3r - s^2 \equiv 0 \pmod 2,\quad a_3' = 2t_0 \quad (v_2(a_3') = 1),$$
   $$a_4' \equiv 0 \pmod 4,\quad a_6' \equiv 0 \pmod 4.$$
   Consequently `v_2(b_8') \ge 3` automatically (since `2 \mid a_1', a_2', a_3'` and `4 \mid a_4', a_6'`), and `b_6' = a_3'^2 + 4a_6' \equiv 4 t_0^2 \pmod{16}` has `v_2(b_6') = 2`. In Tate's Step 5 (Silverman IV.9.4), the quadratic `Y^2 + (a_3'/2)Y - (a_6'/4) \in \mathbb F_8[Y]` has nonzero derivative `a_3'/2 = t_0 = 1 + t^2 \ne 0` in `\mathbb F_8`, so it is unconditionally separable. Hence `E / K_{0, \mathfrak q_2}` has **Kodaira type `\mathrm{IV}`** (`m = 3` components), and Ogg–Saito gives
   $$v_{\mathfrak q_2}(N(E)) = v_2(\Delta(E)) - (m - 1) = 4 - 2 = 2.$$
   Moreover, over the ramified cubic extension `L = K_{0, \mathfrak q_2}(\pi)` (`\pi^3 = 2`, `v_L(2) = 3`), rescaling `(X', Y') = (\pi^2 \tilde X, \pi^3 \tilde Y)` divides `(a_1', a_2', a_3', a_4', a_6')` by `(\pi, \pi^2, \pi^3, \pi^4, \pi^6)` and `\Delta` by `\pi^{12} = 2^4`, yielding an integral Weierstrass model with unit discriminant (`v_L(\tilde\Delta) = 0`), hence good reduction over `L`. On the other hand, `v_2(\Delta(E)) = 4 \not\equiv 0 \pmod{12}` implies `E` does not acquire good reduction over any unramified extension of `K_{0, \mathfrak q_2}`. Therefore `\rho_{E, p}(I_{\mathfrak q_2})` is cyclic of exact order `3` (tame).

Combining (1)–(4), the exact global conductor of `E / K_0` is
$$\mathcal N(E) = \mathfrak q_2^2 \mathfrak q_{19}^2 \prod_{\substack{\mathfrak q \nmid 2 \cdot 19 \\ \mathfrak q \mid \psi_{19}(a,b)}} \mathfrak q.$$

### Step 4: Irreducibility, Modularity, Level Lowering, and Local Type Pinning
Let `p \ge 5, p \ne 19` be our prime exponent.

1. **Absolute irreducibility of `\bar\rho_{E, p}` (all `p \ge 5`):**
   Since `\#\rho_{E, p}(I_{\mathfrak q_2}) = 3` and `p \ge 5` (`p \ne 2, 3`), the image `I := \bar\rho_{E, p}(I_{\mathfrak q_2})` is cyclic of order `3`, diagonalizable over `\bar{\mathbb F}_p` with eigenvalues `\{\zeta_3, \zeta_3^{-1}\}` (as `\det \bar\rho_{E,p}|_{I_{\mathfrak q_2}} = \bar\chi_p|_{I_{\mathfrak q_2}} = 1`). In the tame quotient of `D_{\mathfrak q_2}`, `\operatorname{Frob}_{\mathfrak q_2}` conjugates `I_{\mathfrak q_2}^{\mathrm{tame}}` by raising to the `N(\mathfrak q_2) = 8`-th power. Because `8 \equiv -1 \pmod 3`, `\bar\rho_{E,p}(\operatorname{Frob}_{\mathfrak q_2})` swaps the two distinct eigenlines of `I`. Hence `\bar\rho_{E,p}|_{D_{\mathfrak q_2}}` is irreducible over `\bar{\mathbb F}_p`, so `\bar\rho_{E,p}` is absolutely irreducible.
2. **Modularity of `E / K_0`:**
   Because `K_0` is a totally real cubic field, `E / K_0` is modular by **Derickx–Najman–Siksek (2020, Theorem 4)**.
3. **Level lowering to `\mathcal N_p = \mathfrak q_2^2 \mathfrak q_{19}^2`:**
   We verify all five hypotheses of **Freitas–Siksek (2015, Theorem 7)**:
   - (i) `p \ge 5`, and `p \ne 19` is unramified in `K_0` (`\operatorname{disc}(K_0) = 19^2`), so `e(\mathfrak q/p) = 1 < 4 \le p - 1` for all `\mathfrak q \mid p`. Also `\mathbb Q(\zeta_p)^+ \not\subseteq K_0` because `p` is totally ramified in `\mathbb Q(\zeta_p)^+` (of degree `(p-1)/2 \ge 2`) whereas `p` is unramified in `K_0`.
   - (ii) `E` is modular.
   - (iii) `\bar\rho_{E,p}` is irreducible.
   - (iv) Since `p \notin \{2, 19\}`, every `\mathfrak q \mid p` satisfies `\mathfrak q \nmid 2 \cdot 19`, where `E` is semistable (Step 3(1)–(2)).
   - (v) For every `\mathfrak q \mid p`, either `v_{\mathfrak q}(\Delta_{\mathfrak q}) = 0` (good reduction) or `v_{\mathfrak q}(\Delta_{\mathfrak q}) = 2p v_{\mathfrak q}(c) \equiv 0 \pmod p` (multiplicative reduction, Step 3(1)).

   Every prime `\mathfrak q \parallel \mathcal N(E)` satisfies `\mathfrak q \nmid 2 \cdot 19` and `p \mid v_{\mathfrak q}(\Delta_{\mathfrak q})`, so `\mathcal N_p = \mathfrak q_2^2 \mathfrak q_{19}^2`. Therefore there exists a Hilbert cuspidal newform `g` over `K_0` of parallel weight `2`, trivial central character, and level `\mathfrak N_g \mid \mathfrak q_2^2 \mathfrak q_{19}^2`, and a prime `\mathfrak P \mid p` of its coefficient field `K_g`, such that
   $$\bar\rho_{E, p} \simeq \bar\rho_{g, \mathfrak P}.$$

4. **Exact local components `\pi_{\mathfrak q_2}(g)` and `\pi_{\mathfrak q_{19}}(g)` (all `p \ge 5, p \ne 19`):**
   By **Carayol (1986, Théorème (A))**, since `p \notin \{2, 19\}`, `\mathrm{WD}(\rho_{g,\mathfrak P}|_{D_v})^{\mathrm{F\text{-}ss}}` corresponds to `\pi_v(g)` at both `v = \mathfrak q_2` and `v = \mathfrak q_{19}`.
   - **At `\mathfrak q_2` (`N(\mathfrak q_2) = 8`, `\#\bar\rho_{E,p}(I_{\mathfrak q_2}) = 3`):** Because `v_{\mathfrak q_2}(\mathfrak N_g) \le 2`, any supercuspidal `\pi_{\mathfrak q_2}(g)` has Swan conductor `0` (depth zero). Enumerating all trivial-central-character representations of `\mathrm{GL}_2(K_{0,\mathfrak q_2})` of conductor dividing `\mathfrak q_2^2`:
     - unramified (`\mathfrak q_2^0`): inertia order `1 \ne 3`;
     - Steinberg (`\mathfrak q_2^1`): unipotent inertia order `1` or `p \ne 3` (since `p \ge 5`);
     - twisted Steinberg: every ramified quadratic character of `K_{0,\mathfrak q_2}^\times` is wild (since `\#\mathbb F_8^\times = 7` is odd), hence has conductor `\ge \mathfrak q_2^2`, giving `\mathrm{St} \otimes \eta` conductor `\ge \mathfrak q_2^4`;
     - principal series `\mathrm{Ind}(\mu, \mu^{-1})` (`\mathfrak q_2^2`): `\mu|_{\mathcal O_{\mathfrak q_2}^\times}` factors through `\mathbb F_8^\times \cong \mathbb Z/7\mathbb Z` (order `7`); for `p \ne 7` inertia order is `7 \ne 3`, and for `p = 7` reduction mod `7` maps `\mu_7` trivially, giving inertia order dividing `7` (`1` or `7 \ne 3`);
     - depth-zero supercuspidal `\pi_{\mathfrak q_2}(\chi)` (`\mathfrak q_2^2`): `\chi` is a nontrivial character of `\mathbb F_{64}^\times / \mathbb F_8^\times \cong \mathbb Z/9\mathbb Z`, of order `3` or `9`. Since `p \ge 5` (`p \nmid 9`), reduction mod `\mathfrak P` preserves order `3` vs `9` faithfully.

     Thus `\pi_{\mathfrak q_2}(g) \cong \pi_{\mathfrak q_2}(\chi_3)` for the unique unordered pair `\{\chi_3, \chi_3^{-1}\}` of order-`3` characters of `\mathbb F_{64}^\times / \mathbb F_8^\times \cong \mathbb Z/9\mathbb Z`.

   - **At `\mathfrak q_{19}` (`N(\mathfrak q_{19}) = 19`, `\#\bar\rho_{E,p}(I_{\mathfrak q_{19}}) = e \in \{3, 6\}`):** Since `v_{\mathfrak q_{19}}(\mathfrak N_g) \le 2` and `p \ge 5, p \ne 19`, every trivial-central-character representation of `\mathrm{GL}_2(K_{0,\mathfrak q_{19}})` of conductor dividing `\mathfrak q_{19}^2` is tame:
     - unramified: inertia order `1 \notin \{3, 6\}`;
     - Steinberg: inertia order `1` or `p \notin \{3, 6\}`;
     - twisted Steinberg `\mathrm{St} \otimes \eta` (`\eta` quadratic mod `19`): inertia order `2` or `2p \notin \{3, 6\}` (since `p \ge 5`);
     - depth-zero supercuspidal `\pi_{\mathfrak q_{19}}(\theta)`: `\theta` is a nontrivial character of `\mathbb F_{361}^\times / \mathbb F_{19}^\times \cong \mathbb Z/20\mathbb Z`, so `\#\rho_{g,\mathfrak P}(I_{\mathfrak q_{19}}) \mid 20`. Because reduction mod `\mathfrak P` is a group homomorphism, `\#\bar\rho_{g,\mathfrak P}(I_{\mathfrak q_{19}})` divides `20`, which is not divisible by `3` (even when `p = 5 \mid 20`), ruling out orders `3` and `6`;
     - tame principal series `\mathrm{Ind}(\mu, \mu^{-1})` (`\mathfrak q_{19}^2`): `\mu|_{\mathcal O_{\mathfrak q_{19}}^\times}` is a nontrivial character `\psi` of `\mathbb F_{19}^\times \cong \mathbb Z/18\mathbb Z`. Since `p \ge 5` satisfies `\gcd(p, 18) = 1`, reduction mod `\mathfrak P` is injective on `\rho_{g,\mathfrak P}(I_{\mathfrak q_{19}})`, forcing `\operatorname{ord}(\psi) = e`.

     Hence `\pi_{\mathfrak q_{19}}(g) \cong \mathrm{Ind}(\mu, \mu^{-1})` where `\mu|_{\mathcal O_{\mathfrak q_{19}}^\times} \in \{\psi_3, \psi_3^{-1}\}` (if `19 \mid a+b`) or `\{\psi_6, \psi_6^{-1}\}` (if `19 \nmid a+b`).

### Step 5: Exact Jacquet–Langlands Reduction on `B = (-1, -1)_{K_0}` and Dimension `39`
Let `B = \left(\frac{-1,-1}{K_0}\right) = K_0 \oplus K_0 i \oplus K_0 j \oplus K_0 k`. Since `[K_0:\mathbb Q] = 3` is odd and `-1` is a unit at all odd primes, Hilbert reciprocity implies `B` is **definite** and ramified at precisely `\{\infty_1, \infty_2, \infty_3, \mathfrak q_2\}` (reduced discriminant `\mathfrak D = \mathfrak q_2`).

1. **Complete set of maximal ideal classes (`h(\mathcal O_B) = 4`):**
   Exact generalized Bernoulli evaluation gives `B_{2,\chi} = 4 + 8\omega` (`\omega^2+\omega+1=0`), `L(-1,\chi)L(-1,\chi^2) = 12`, and `\zeta_{K_0}(-1) = -1`. With `d = 3`, `h(K_0) = h^+(K_0) = 1`, `N(\mathfrak q_2) = 8`, Eichler's mass formula gives
   $$\operatorname{mass}(\mathcal O_B) = 2^{1-3}\,|\zeta_{K_0}(-1)|\,(8 - 1) = \frac{7}{4}.$$
   Starting from the Hurwitz maximal order `\mathcal O_0 = \mathcal O_{K_0} + \mathcal O_{K_0} i + \mathcal O_{K_0} j + \mathcal O_{K_0} w` (`w = \frac{1+i+j+k}{2}`) and passing to right `\mathcal O_0`-ideals of norms `\pi_{7,0}` and `\pi_{11,1}`, `verify_nineteen_nineteen_n_two_adic.py` constructs four pairwise non-equivalent maximal right `\mathcal O_0`-ideals `I_0, I_1, I_2, I_3` (each left order `\mathcal O_r = \mathcal O_L(I_r)` certified ring-closed, containing `1`, and having reduced-trace bilinear form determinant `\operatorname{disc}(K_0)^4 N(\mathfrak q_2)^2 = 19^8 \cdot 2^6`), with unit indices `w_r = [\mathcal O_r^\times : \mathcal O_{K_0}^\times]` equal to `(w_0, w_1, w_2, w_3) = (12, 3, 3, 1)` (valid because `\mathcal O_{K_0}^{\times, +} = (\mathcal O_{K_0}^\times)^2`). Since
   $$\frac{1}{12} + \frac{1}{3} + \frac{1}{3} + \frac{1}{1} = \frac{7}{4} = \operatorname{mass}(\mathcal O_B),$$
   `\{I_0, I_1, I_2, I_3\}` is the **complete** set of maximal right `\mathcal O_0`-ideal classes.

2. **Exact Hecke-equivariant transfer to `M_2^B(\chi_3, \psi)` (`\dim = 39`):**
   Fix `\psi \in \{\psi_3, \psi_6\}` on `\mathbb F_{19}^\times` (via `\psi_m(2^k) = \zeta_6^{(6/m)k}`). Since `3^2 + 3^2 \equiv -1 \pmod{19}`, mapping `i \mapsto \bigl(\begin{smallmatrix}3&3\\3&-3\end{smallmatrix}\bigr)`, `j \mapsto \bigl(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\bigr)` induces an isomorphism `\iota_{19} : \mathcal O_{0, \mathfrak q_{19}} / \mathfrak q_{19} \mathcal O_{0, \mathfrak q_{19}} \xrightarrow{\sim} M_2(\mathbb F_{19})`. Let `U = \prod_{\mathfrak q} U_{\mathfrak q} \subset \widehat B^\times` have `U_{\mathfrak q} = \mathcal O_{0, \mathfrak q}^\times` for `\mathfrak q \ne \mathfrak q_{19}` and `U_{\mathfrak q_{19}} = I_0(\mathfrak q_{19}) = \iota_{19}^{-1}(B(\mathbb F_{19}))`, and define the character `\lambda : U \to \mu_6 \subset \mathbb Z[\zeta_3]^\times` (trivial on `\widehat{\mathcal O}_{K_0}^\times`) by `\lambda_{\mathfrak q_2}(u) = \chi_3(u_{\mathfrak q_2})` (via `\mathcal O_{B,\mathfrak q_2}/\mathfrak P_B \cong \mathbb F_8[w]/(w^2+w+1) = \mathbb F_{64}` and `x \mapsto x^{21}`), `\lambda_{\mathfrak q_{19}}(u) = \psi(a/d)` for `\iota_{19}(u_{\mathfrak q_{19}}) \equiv \bigl(\begin{smallmatrix}a&b\\0&d\end{smallmatrix}\bigr) \pmod{\mathfrak q_{19}}`, and `\lambda_{\mathfrak q} = 1` elsewhere. Define
   $$M_2^B(\chi_3, \psi) := \Bigl\{ f : B^\times \backslash \widehat B^\times / \widehat K_0^\times \to \mathbb C \;\Big|\; f(x u) = \lambda(u) f(x)\ \forall u \in U \Bigr\}.$$
   Let `\pi` be the automorphic representation of `\mathrm{GL}_2(\mathbb A_{K_0})` attached to `g` from Step 4, and `\pi^B` its global Jacquet–Langlands transfer to `B^\times(\mathbb A_{K_0})/\mathbb A_{K_0}^\times` (Jacquet–Langlands 1970, Theorem 16.1; applicable since `\pi_v` is discrete series at `\infty_1, \infty_2, \infty_3, \mathfrak q_2`).
   - At `\mathfrak q_2`: `\pi_{\mathfrak q_2}^B = \mathrm{JL}(\pi_{\mathfrak q_2}(\chi_3)) = \operatorname{Ind}_{K_{0,\mathfrak q_2}^\times \mathcal O_{B,\mathfrak q_2}^\times}^{B_{\mathfrak q_2}^\times}(\chi_3)` restricts on `\mathcal O_{B,\mathfrak q_2}^\times` to `\chi_3 \oplus \chi_3^{-1}` (`\chi_3 \ne \chi_3^{-1}`), so the `\chi_3`-eigenspace has exact dimension `1`.
   - At `\mathfrak q_{19}`: `\pi_{\mathfrak q_{19}}^B = \mathrm{Ind}_B^{\mathrm{GL}_2}(\mu \otimes \mu^{-1})` with `\mu|_{\mathcal O_{\mathfrak q_{19}}^\times} \in \{\psi, \psi^{-1}\}`. By the Bruhat decomposition `\mathrm{GL}_2(\mathcal O_{\mathfrak q_{19}}) = B(\mathcal O_{\mathfrak q_{19}}) I_0 \sqcup B(\mathcal O_{\mathfrak q_{19}}) w I_0`, the pro-`19` Iwahori invariants `(\pi_{\mathfrak q_{19}}^B)^{I_1}` decompose under `I_0 / I_1 \cong \mathbb F_{19}^\times \times \mathbb F_{19}^\times` as `(\psi \otimes \psi^{-1}) \oplus (\psi^{-1} \otimes \psi)`. Because `\operatorname{ord}(\psi) \in \{3, 6\} > 2`, `\psi \ne \psi^{-1}`, so the `(I_0(\mathfrak q_{19}), \psi \otimes \psi^{-1})`-eigenspace has exact dimension `1`.
   - At all `\mathfrak q \nmid 2 \cdot 19` and all `\infty_i`: the fixed space has dimension `1`.
   - Conversely, no `1`-dimensional automorphic representation contributes to `M_2^B(\chi_3, \psi)` since `\chi_3` is nontrivial on `\ker(\operatorname{nrd}) = \mathbb F_{64}^1 \cong \mathbb Z/9\mathbb Z`, and by exactness of `V \mapsto V^{I_1}` no non-principal-series representation at `\mathfrak q_{19}` contributes.

   Hence `S_2^{\mathrm{new}}(\mathfrak q_2^2 \mathfrak q_{19}^2)^{\mathrm{sc}(\chi_3), \mathrm{ps}(\psi)} \cong M_2^B(\chi_3, \psi)` Hecke-equivariantly for all `T_{\mathfrak q}` with `\mathfrak q \nmid 2 \cdot 19`. Because every element of order `3` in both `\mathbb F_{64}^\times/\mathbb F_8^\times \cong \mathbb Z/9\mathbb Z` and `\mathbb F_{19}^\times \cong \mathbb Z/18\mathbb Z` is a cube (and for `a/d = \lambda^2`, also a square), `\lambda` is trivial on every stabilizer `\operatorname{Stab}_{\mathcal O_r^\times}(P)` for `P \in \mathbb P^1(\mathbb F_{19})`. Counting orbits of `\mathcal O_r^1` on `\mathbb P^1(\mathbb F_{19})` yields `3 + 8 + 8 + 20 = 39` basis states (`\dim_{\mathbb C} M_2^B(\chi_3, \psi) = 39` for both `\psi_3` and `\psi_6`).

### Step 6: Exact `39 \times 39` Brandt Elimination at `q = 7` and `q = 11` for Every Prime `p \ge 5, p \ne 19`
Since `7` and `11` both split completely in `K_0` and `7, 11 \not\equiv 1 \pmod{19}`, both `E = E_{a,b}^{(u_1)}` and `g` have good reduction at all three primes above `7` (`\mathfrak q_{7,0}, \mathfrak q_{7,2}, \mathfrak q_{7,4}`) and all three primes above `11` (`\mathfrak q_{11,1}, \mathfrak q_{11,3}, \mathfrak q_{11,6}`).

Exact point counting over all `q + 1` points `(a : b) \in \mathbb P^1(\mathbb F_q)` gives the complete set of Frobenius trace triples `(a_{\mathfrak q_1}(E), a_{\mathfrak q_2}(E), a_{\mathfrak q_3}(E))`:
- At `q = 7` (ordered by `t \equiv 0, 2, 4 \pmod 7`):
  $$\mathcal T_7 = \{(-5, 3, 3),\; (-3, 5, 3),\; (-1, -3, 1),\; (1, 1, -1),\; (3, 3, 1)\}.$$
- At `q = 11` (ordered by `t \equiv 1, 3, 6 \pmod{11}`):
  $$\mathcal T_{11} = \{(-3, -5, 3),\; (1, -3, -5),\; (1, -3, 3),\; (3, -5, 3),\; (3, -1, -3),\; (3, -1, 5),\; (5, 5, 1)\}.$$

In `verify_nineteen_nineteen_n_two_adic.py`, we compute the exact `39 \times 39` Brandt matrices `T_{\mathfrak q}` over `\mathbb Z[\zeta_3]` for all six primes above `7` and `11` on both `M_2^B(\chi_3, \psi_3)` and `M_2^B(\chi_3, \psi_6)`. All six matrices commute pairwise identically, and for every `(c_1, c_2, c_3) \in \mathbb Z^3` and `(a_1, a_2, a_3) \in \mathcal T_q`, the matrix `M(c; a) = \sum_{j=1}^3 c_j (T_{\mathfrak q_j} - a_j I)` has rational integer determinant `\det M(c; a) \in \mathbb Z` equal to the product over all `39` eigenforms `h` of `\sum_{j=1}^3 c_j (a_{\mathfrak q_j}(h) - a_j)`.

If `\bar\rho_{E, p} \simeq \bar\rho_{g, \mathfrak P}` and `q \ne p`, then `a_{\mathfrak q_j}(g) \equiv a_{\mathfrak q_j}(E) \pmod{\mathfrak P}` for `j = 1, 2, 3`, so `\mathfrak P \mid \sum_{j=1}^3 c_j (a_{\mathfrak q_j}(g) - a_{\mathfrak q_j}(E))` for every `c \in \mathbb Z^3`, and hence
$$p \;\Big|\; \gcd_{c \in \mathcal C} \det M(c; a).$$
Using `\mathcal C = \{(1,0,0), (0,1,0), (0,0,1), (1,2,3), (3,-5,7), (11,13,-17)\}`, exact rational Gaussian elimination over `\mathbb Q(\zeta_3)` yields for **both** `\psi = \psi_3` and `\psi = \psi_6`:
- **At `q = 7`** (valid for every `p \ge 5, p \notin \{7, 19\}`):
  - `(-5, 3, 3)`: `\gcd = 2^{12}`
  - `(-3, 5, 3)`: `\gcd = 2^{12}`
  - `(-1, -3, 1)`: `\gcd = 2^{12} \cdot 3`
  - `(1, 1, -1)`: `\gcd = 2^{12} \cdot 3`
  - `(3, 3, 1)`: `\gcd = 2^{13} \cdot 3`
  Hence `p \mid 2^{13} \cdot 3`, contradicting `p \ge 5`. This eliminates every prime `p \ge 5` with `p \notin \{7, 19\}`.
- **At `q = 11`** (valid for every `p \ge 5, p \notin \{11, 19\}`, and in particular `p = 7`):
  - `(-3, -5, 3)`: `\gcd = 2^{12}`
  - `(1, -3, -5)`: `\gcd = 2^{14}`
  - `(1, -3, 3)`: `\gcd = 2^{15}`
  - `(3, -5, 3)`: `\gcd = 2^{14}`
  - `(3, -1, -3)`: `\gcd = 2^{12}`
  - `(3, -1, 5)`: `\gcd = 2^{12}`
  - `(5, 5, 1)`: `\gcd = 2^{12}`
  Hence `p \mid 2^{15}`, contradicting `p \ge 5` (in particular eliminating `p = 7`).

Since every prime `p \ge 5, p \ne 19` is coprime to at least one of `7` and `11`, we obtain a contradiction in all cases. Therefore `v_2(ab) = 1` is impossible. `\blacksquare`

---

## 4. Explicit Control Audit Table

| Control object | Parameters / Equation | Expected status | Exact line where mechanism fails hypotheses or survives |
| :--- | :--- | :--- | :--- |
| Trivial `(1, 0, 1)` & `(0, 1, 1)` | `1^{19} + 0^{19} = 1^n` | Must survive (not excluded) | `v_2(ab) = \infty \ne 1` (`4 \mid ab`). In Step 3(4), `E_{1,0}^{(u_1)}` has Kodaira Type `\mathrm{II}` (`v_{\mathfrak q_2}(N) = 4`), NOT Type `\mathrm{IV}` (`v_{\mathfrak q_2}(N) = 2`), so it does not enter `M_2^B(\chi_3, \psi)`. |
| Trivial `(1, -1, 0)` | `1^{19} + (-1)^{19} = 0^n` | Must survive | `v_2(ab) = 0 \ne 1` (`4 \mid a+b`). `E_{1,-1}^{(u_1)}` has Kodaira Type `\mathrm{II}` (`v_{\mathfrak q_2}(N) = 4`), NOT Type `\mathrm{IV}`. |
| Boundary `(1, 1, 1)` for `d=2` | `1^{19} + 1^{19} = 2 \cdot 1^p` | Must survive | `v_2(ab) = 0 \ne 1` (`2 \parallel a+b`). `E_{1,1}^{(u_1)}` has Kodaira Type `\mathrm{II}` (`v_{\mathfrak q_2}(N) = 4`), NOT Type `\mathrm{IV}`. |
| Coefficient control `1^{19} + 2^{19} = 524289 \cdot 1^p` | `a=1, b=2, c=1, d=3 \cdot 174763` | Must survive (`2 \parallel ab`!) | Fails hypothesis `\forall \ell \mid d,\; \ell \not\equiv 1 \pmod{19}` because `174763 = 19 \cdot 9198 + 1 \equiv 1 \pmod{19}` divides `d`. In Step 3(1), `E_{1,2}^{(u_1)}` has multiplicative reduction at `\mathfrak q \mid 174763` with `v_{\mathfrak q}(\Delta_{\min}) = 2 \not\equiv 0 \pmod p`, blocking level lowering. |
| Coefficient control `1^{19} + (-2)^{19} = -(2^{19}-1) \cdot 1^p` | `a=1, b=-2, c=1, d=-524287` | Must survive (`2 \parallel ab`!) | `524287 = 2^{19} - 1 \equiv 1 \pmod{19}` is prime and divides `d`, failing `\ell \not\equiv 1 \pmod{19}` and blocking level lowering at `524287`. |
| Non-coprime `2^{19} + 2^{19} = 2^{20}` | `(a,b,c) = (2,2,2), n=20` | Must survive | Fails `\gcd(a,b) = 1` (and also `v_2(ab) = 2 \ne 1`). Step 3(1) requires `\gcd(a,b) = 1` for pairwise coprimality of `A, B, C`. |
| Exponent `\le 2` / Catalan controls (`2^3+1^p=3^2`, `13^2+7^3=2^9`, etc.) | Exponents `\ne 19` | Not applicable | Theorem is specific to `19`-th powers `a^{19}+b^{19}=dc^p`; for `d>1` and `n \in \{2,3\}`, Part (1) explicitly excludes `p \in \{2,3\}` because level lowering requires `p \ge 5` and `a^{19}+b^{19}=dc^2` can have solutions with `2 \parallel ab`. |
| Local-only `p`-th power (`a=1, b=2`, `c^p` only local) | `1^{19} + 2^{19} = 524289` | Must survive | Fails global `a^{19}+b^{19} = d c^p` with `\ell \nmid d` for `\ell \equiv 1 \pmod{19}`: multiplicative bad primes dividing `\psi_{19}(a,b)` do not have valuation `\equiv 0 \pmod p`, blocking Step 4(3) level lowering. |
| External Cremona forms `38a1`, `38b1`, Eisenstein, `76a1` | `N = 2 \cdot 19` and `2^2 \cdot 19` over `\mathbb Q`, base-changed to `K_0` | Must appear in Brandt spaces with exact sign & trace | Verified Step 6: `38a1` `(-1, -6)`, `38b1` `(3, 2)`, Eisenstein `(8, 12)` are exact eigenvalues of `(T_{\mathfrak q_{7,0}}, T_{\mathfrak q_{11,1}})` on `M_2^B(\mathbf 1, \mathbf 1_{\mathrm{Iw}})`; `76a1` `(-3, 5)` is an exact eigenvalue on `M_2^B(\chi_3, \mathbf 1_{\mathrm{Iw}})`. |
| Hecke algebra & twist symmetries on `M_2^B(\chi_3, \psi_3)` & `M_2^B(\chi_3, \psi_6)` | `39 \times 39` matrices over `\mathbb Z[\zeta_3]` | Must hold identically | Verified: all 6 `T_{\mathfrak q}` commute; Petersson self-adjoint; `T(\mathfrak q_{7,0})^2 - T^{\mathrm{prim}}(\mathfrak q_{7,0}^2) = 8 I` entrywise on all `39 \times 39` entries; `charpoly(T_{\mathfrak q_{37}}, \psi_6) = charpoly(-T_{\mathfrak q_{37}}, \psi_3)`; all 39 eigenvalues of `T_{\mathfrak q_{7,0}}` real in `[-5.014, 4.968] \subset [-2\sqrt{7}, 2\sqrt{7}]`. |
| Hidden conjecture check | GRH, `abc`, Frey–Mazur, Darmon large image, ineffective `S`-unit bounds | None used | Zero occurrences; every step uses unconditional theorems (Darmon–Merel, Wiles, Derickx–Najman–Siksek, Freitas–Siksek, Carayol, Jacquet–Langlands, Bushnell–Henniart, Tate) and exact rational/cyclotomic arithmetic. |

---

## 5. First Unjustified Step

Every step of the proof is complete down to verified primary literature citations and exact pure-stdlib arithmetic. The proof relies on no unproved conjectures and contains no unjustified gaps; the computational certificates (`2`-adic Type `\mathrm{IV}` congruences, `3`-adic minimization, `19`-adic valuations, maximality and mass saturation of all `4` maximal orders of `B = (-1,-1)_{K_0}`, and exact `39 \times 39` Brandt Hecke determinant GCDs at `q = 7` and `q = 11`) are verified in Python (`verify_nineteen_nineteen_n_two_adic.py`) alongside the Lean 4 arithmetic backbone (`NineteenNineteenNTwoAdic.lean`).
