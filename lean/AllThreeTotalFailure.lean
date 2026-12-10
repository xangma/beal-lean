import Mathlib.Tactic

namespace Beal.AllThreeTotalFailure

/-- Failure of the retained-prime test on all odd primes other than `p`. -/
def Misses (p n : ℕ) : Prop :=
  ∀ t : ℕ, t.Prime → t ≠ 2 → t ≠ p → p ∣ n.factorization t

private theorem power_of_depths {p n : ℕ} (hn : n ≠ 0)
    (depths : ∀ t ∈ n.primeFactors, p ∣ n.factorization t) : ∃ x, n = x ^ p := by
  refine ⟨n.factorization.prod (fun t v => t ^ (v / p)), ?_⟩
  rw [← powMonoidHom_apply, map_finsuppProd]
  nth_rw 1 [← Nat.prod_factorization_pow_eq_self hn]
  refine Finsupp.prod_congr (fun t ht => ?_)
  rw [powMonoidHom_apply, ← pow_mul, Nat.div_mul_cancel (depths t ht)]

private theorem misses_on_factor {p a b : ℕ} (ha : a ≠ 0) (hb : b ≠ 0)
    (cop : a.Coprime b) (h : Misses p (a * b)) : Misses p a := by
  intro t ht htwo hchar
  by_cases hta : t ∣ a
  · have htb : ¬ t ∣ b := by
      intro hd
      have hg := Nat.dvd_gcd hta hd
      rw [cop.gcd_eq_one] at hg
      exact ht.ne_one (Nat.dvd_one.mp hg)
    simpa [Nat.factorization_mul ha hb, Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd htb] using h t ht htwo hchar
  · simp [Nat.factorization_eq_zero_of_not_dvd hta]

/-- Under total witness failure at a prime label `r` on the even term, at least one
of the two coprime odd terms must be prime to `r` and hence be a whole `r`-th power. -/
theorem even_label_forces_shared_odd {r U₁ U₂ : ℕ} (hr : r.Prime)
    (hU₁ : U₁ ≠ 0) (hU₂ : U₂ ≠ 0) (hodd₁ : ¬ 2 ∣ U₁) (hodd₂ : ¬ 2 ∣ U₂)
    (hcop : U₁.Coprime U₂) (h : Misses r (U₁ * U₂)) :
    (∃ x, U₁ = x ^ r) ∨ (∃ y, U₂ = y ^ r) := by
  have factor_pow : ∀ {U : ℕ}, U ≠ 0 → ¬ 2 ∣ U → ¬ r ∣ U → Misses r U → ∃ x, U = x ^ r := by
    intro U hU hodd habs hmiss
    apply power_of_depths hU
    intro t ht
    have htp : t.Prime := Nat.prime_of_mem_primeFactors ht
    have ht_dvd : t ∣ U := Nat.dvd_of_mem_primeFactors ht
    exact hmiss t htp (fun he => hodd (he ▸ ht_dvd)) (fun he => habs (he ▸ ht_dvd))
  by_cases hr₁ : r ∣ U₁
  · have hr₂ : ¬ r ∣ U₂ := by
      intro hd
      have hg := Nat.dvd_gcd hr₁ hd
      rw [hcop.gcd_eq_one] at hg
      exact hr.ne_one (Nat.dvd_one.mp hg)
    right
    exact factor_pow hU₂ hodd₂ hr₂
      (misses_on_factor hU₂ hU₁ hcop.symm (by simpa [mul_comm] using h))
  · left
    exact factor_pow hU₁ hodd₁ hr₁ (misses_on_factor hU₁ hU₂ hcop h)

private theorem prime_dvd_totient_le {p m : ℕ} (hm : m ≠ 0) (hp : p.Prime)
    (hdiv : p ∣ m.totient) : ∃ ℓ : ℕ, ℓ.Prime ∧ ℓ ∣ m ∧ p ≤ ℓ := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    rcases eq_or_ne m 1 with rfl | hm1
    · simp at hdiv
      exact absurd hdiv hp.ne_one
    · obtain ⟨ℓ, hℓ, hℓm⟩ := Nat.exists_prime_and_dvd hm1
      set k := m.factorization ℓ
      have hk_pos : 0 < k := Nat.Prime.factorization_pos_of_dvd hℓ hm hℓm
      have hsplit : ∃ r, m = ℓ ^ k * r ∧ ¬ ℓ ∣ r := by
        refine ⟨m / ℓ ^ k, ?_, ?_⟩
        · exact (Nat.mul_div_cancel' (Nat.ordProj_dvd m ℓ)).symm
        · exact Nat.not_dvd_ordCompl hℓ hm
      obtain ⟨r, hmr, hℓr⟩ := hsplit
      have hr0 : r ≠ 0 := by
        intro hr
        rw [hr, mul_zero] at hmr
        exact hm hmr
      have hcop : (ℓ ^ k).Coprime r := (hℓ.coprime_iff_not_dvd.mpr hℓr).pow_left k
      rw [hmr, Nat.totient_mul hcop] at hdiv
      rcases hp.dvd_mul.mp hdiv with hpow | hr_div
      · rw [Nat.totient_prime_pow hℓ hk_pos] at hpow
        rcases hp.dvd_mul.mp hpow with hp_pow | hp_pred
        · have hpℓ : p = ℓ := (Nat.prime_dvd_prime_iff_eq hp hℓ).mp (hp.dvd_of_dvd_pow hp_pow)
          exact ⟨ℓ, hℓ, hℓm, hpℓ.le⟩
        · have hp_le : p ≤ ℓ - 1 := Nat.le_of_dvd (Nat.sub_pos_of_lt hℓ.one_lt) hp_pred
          exact ⟨ℓ, hℓ, hℓm, hp_le.trans (Nat.sub_le ℓ 1)⟩
      · have hr_lt : r < m := by
          have h1 : 1 < ℓ ^ k := one_lt_pow₀ hℓ.one_lt hk_pos.ne'
          calc r = 1 * r := (one_mul r).symm
            _ < ℓ ^ k * r := Nat.mul_lt_mul_of_pos_right h1 (Nat.pos_of_ne_zero hr0)
            _ = m := hmr.symm
        obtain ⟨q, hq, hqr, hpq⟩ := ih r hr_lt hr0 hr_div
        exact ⟨q, hq, hqr.trans (hmr ▸ dvd_mul_left r (ℓ ^ k)), hpq⟩

/-- When `p > 2` exceeds every prime divisor of an odd positive integer `d`,
`p` does not divide `φ(32 * d ^ 2)` (giving trivial character at level dividing `32 d^2`). -/
theorem not_dvd_totient_32_level {p d : ℕ} (hp : p.Prime) (hp2 : 2 < p)
    (hd0 : d ≠ 0) (hd_odd : ¬ 2 ∣ d) (hlt : ∀ ℓ : ℕ, ℓ.Prime → ℓ ∣ d → ℓ < p) :
    ¬ p ∣ (32 * d ^ 2).totient := by
  have hcop : Nat.Coprime 32 (d ^ 2) := by
    have h2d : Nat.Coprime 2 d := Nat.prime_two.coprime_iff_not_dvd.mpr hd_odd
    simpa [show (32 : ℕ) = 2 ^ 5 by norm_num] using (h2d.pow_left 5).pow_right 2
  rw [Nat.totient_mul hcop]
  intro hdiv
  rcases hp.dvd_mul.mp hdiv with h32 | hd2
  · have hval : (32 : ℕ).totient = 16 := by
      rw [show (32 : ℕ) = 2 ^ 5 by norm_num, Nat.totient_prime_pow Nat.prime_two (by norm_num)]
      norm_num
    rw [hval] at h32
    have hp2' : p ∣ 2 ^ 4 := by simpa [show (16 : ℕ) = 2 ^ 4 by norm_num] using h32
    have : p = 2 := (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow hp2')
    omega
  · obtain ⟨q, hq, hqd2, hpq⟩ := prime_dvd_totient_le (pow_ne_zero 2 hd0) hp hd2
    have hqd : q ∣ d := hq.dvd_of_dvd_pow hqd2
    exact absurd (hlt q hq hqd) (not_lt.mpr hpq)

/-- For `d ≥ 3` and `Q ≥ 4`, the shared-case genus `h_D = dim S_2(Γ_0(256 d^2))` is at
most the square of the disjoint-case genus `g = dim S_2(Γ_0(32 d^2))`, and `g ≥ 33`. -/
theorem shared_genus_le_disjoint_genus_sq {d Q : ℕ} (hd : 3 ≤ d) (hQ : 4 ≤ Q) :
    1 + 4 * (8 * d - 3) * Q ≤ (1 + 4 * (d - 1) * Q) ^ 2 ∧ 33 ≤ 1 + 4 * (d - 1) * Q := by
  rcases Nat.exists_eq_add_of_le hd with ⟨k, rfl⟩
  rcases Nat.exists_eq_add_of_le hQ with ⟨q', rfl⟩
  have hk1 : 3 + k - 1 = 2 + k := by omega
  have hk8 : 8 * (3 + k) - 3 = 21 + 8 * k := by omega
  rw [hk1, hk8]
  constructor
  · have h1 : 4 * (21 + 8 * k) ≤ 64 * (2 + k) ^ 2 := by nlinarith
    have hq4 : 4 ≤ 4 + q' := by omega
    have h2 : 64 * (2 + k) ^ 2 * (4 + q') ≤ 16 * (2 + k) ^ 2 * (4 + q') ^ 2 := by
      calc 64 * (2 + k) ^ 2 * (4 + q') = 16 * (2 + k) ^ 2 * (4 * (4 + q')) := by ring
        _ ≤ 16 * (2 + k) ^ 2 * ((4 + q') * (4 + q')) := by gcongr
        _ = 16 * (2 + k) ^ 2 * (4 + q') ^ 2 := by ring
    have h3 : 1 + 16 * (2 + k) ^ 2 * (4 + q') ^ 2 ≤ (1 + 4 * (2 + k) * (4 + q')) ^ 2 := by nlinarith
    linarith [Nat.mul_le_mul_right (4 + q') h1]
  · nlinarith

/-- The two-cube trace bound `(1 + √3)^2 ≤ 12` and `12^g ≤ max 163 ((4P)^g)` for `P ≥ 3`. -/
theorem two_cube_trace_bound_le_M {P g : ℕ} (hP : 3 ≤ P) :
    (1 + Real.sqrt 3) ^ 2 ≤ 12 ∧ (12 : ℕ) ^ g ≤ max 163 ((4 * P) ^ g) := by
  constructor
  · have hs : Real.sqrt 3 < 2 := by
      rw [Real.sqrt_lt' (by norm_num)]
      norm_num
    nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)]
  · exact (Nat.pow_le_pow_left (by omega) g).trans (le_max_right _ _)

/-- For `d ≥ 3`, `Q ≥ 4`, `P ≥ 3`, the three-term bound `(4 M(D))^g` dominates `B(D)`,
`max 4 ((P - 1)/2)`, `12^g`, and every removed-prime bound `(4p)^g` for `p ≤ M(D)`. -/
theorem unified_bound_le_three_term_bound {d Q P : ℕ} (hd : 3 ≤ d) (hQ : 4 ≤ Q) (hP : 3 ≤ P) :
    let g := 1 + 4 * (d - 1) * Q
    let h := 1 + 4 * (8 * d - 3) * Q
    let M := max 163 ((4 * P) ^ g)
    let B := max 163 ((4 * P) ^ h)
    12 ^ g ≤ M ∧
      B ≤ (4 * M) ^ g ∧
      max 4 ((P - 1) / 2) ≤ B ∧
      (∀ p : ℕ, p ≤ M → (4 * p) ^ g ≤ (4 * M) ^ g) := by
  intro g h M B
  obtain ⟨hh_le, hg33⟩ := shared_genus_le_disjoint_genus_sq hd hQ
  have h12 : 12 ^ g ≤ M := (two_cube_trace_bound_le_M hP).2
  have h4P_pos : 1 ≤ 4 * P := by omega
  have hpow_g2 : (4 * P) ^ h ≤ (4 * P) ^ (g ^ 2) := Nat.pow_le_pow_right h4P_pos hh_le
  have hMg : (4 * P) ^ (g ^ 2) ≤ M ^ g := by
    calc (4 * P) ^ (g ^ 2) = ((4 * P) ^ g) ^ g := by rw [sq, pow_mul]
      _ ≤ M ^ g := Nat.pow_le_pow_left (le_max_right _ _) g
  have hM_le_4M : M ^ g ≤ (4 * M) ^ g := Nat.pow_le_pow_left (by omega) g
  have h163 : 163 ≤ (4 * M) ^ g := by
    have hM163 : 163 ≤ M := le_max_left _ _
    have hg1 : 1 ≤ g := by omega
    calc 163 ≤ M := hM163
      _ ≤ 4 * M := by omega
      _ = (4 * M) ^ 1 := (pow_one _).symm
      _ ≤ (4 * M) ^ g := Nat.pow_le_pow_right (by omega) hg1
  have hB_le : B ≤ (4 * M) ^ g := max_le h163 (hpow_g2.trans (hMg.trans hM_le_4M))
  have h4_le_B : 4 ≤ B := le_trans (by decide : 4 ≤ 163) (le_max_left _ _)
  have hP_le_B : (P - 1) / 2 ≤ B := by
    have hh1 : 1 ≤ h := by omega
    have hP1 : P ≤ 4 * P := by omega
    have hP2 : 4 * P ≤ (4 * P) ^ h := by
      simpa using Nat.pow_le_pow_right h4P_pos hh1
    exact ((Nat.div_le_self (P - 1) 2).trans (Nat.sub_le P 1)).trans
      (hP1.trans (hP2.trans (le_max_right _ _)))
  refine ⟨h12, hB_le, max_le h4_le_B hP_le_B, ?_⟩
  intro p hp
  exact Nat.pow_le_pow_left (by omega) g

#print axioms even_label_forces_shared_odd
#print axioms not_dvd_totient_32_level
#print axioms shared_genus_le_disjoint_genus_sq
#print axioms two_cube_trace_bound_le_M
#print axioms unified_bound_le_three_term_bound

end Beal.AllThreeTotalFailure
